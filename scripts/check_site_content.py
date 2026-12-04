#!/usr/bin/env python3
"""Validate public content ownership after zola build."""
from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
import tomllib
from html import unescape as html_unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

CONTENT = Path("content")
PUBLIC = Path("public")
LEGACY_PROJECTS = (
    "llmgauge.md",
    "wumbos.md",
    "monolith.md",
    "wumbojetsii.md",
    "wumbo-core.md",
)


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("+++"):
        raise ValueError(f"{path}: missing TOML frontmatter")
    _, raw, _ = text.split("+++", 2)
    return tomllib.loads(raw)


class EvaluationMarkup(HTMLParser):
    """Check rendered imports for active markup and unsafe URL contexts."""
    def __init__(self, path: Path, failures: list[str]):
        super().__init__()
        self.path = path
        self.failures = failures

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "script":
            if urlsplit(attrs.get("src", "")).path not in ("/js/evaluation-fragments.js", "/js/citations.js"):
                self.reject("unexpected script")
        if tag in {"base", "embed", "foreignobject", "form", "iframe", "object", "style", "video"}:
            self.reject(f"unexpected <{tag}>")
        for name, value in attributes:
            if name.startswith("on") or name in {"srcdoc", "srcset", "autoplay"}:
                self.reject(f"unexpected {name} attribute")
            if name == "style" and not re.fullmatch(
                r"(?:--plot-[a-z]+:[0-9.]+%(?:;--plot-[a-z]+:[0-9.]+%)?|"
                r"flex-grow:\s*[0-9]+;?|text-align:\s*(?:left|right|center);?)", value or ""
            ):
                self.reject("unexpected inline styling")
            if name in {"href", "src", "poster", "xlink:href"}:
                target = value or ""
                if target.startswith(("//", "\\")) or re.search(r"[\x00-\x20\\]", target):
                    self.reject(f"ambiguous {name} URL")
                parts = urlsplit(target)
                if (parts.scheme and parts.scheme != "https") or (
                    name != "href" and not target.startswith("/")
                ):
                    self.reject(f"unexpected {name} URL")

    def reject(self, message):
        self.failures.append(f"{self.path}:{self.getpos()[0]}: {message}")


def check_discovery(home, failures):
    origin = "https://wumbolabs.dev"
    reports = {f"{origin}/records/{p.stem}/": frontmatter(p)
               for p in (CONTENT / "records").glob("*.md") if p.name != "_index.md"}
    atom = "{http://www.w3.org/2005/Atom}"
    feed = ET.parse(PUBLIC / "atom.xml")
    entries = {node.findtext(atom + "id"): node for node in feed.findall(atom + "entry")}
    if entries.keys() != reports.keys():
        failures.append("Atom feed entries must match the public research archive")
    for url, entry in entries.items():
        if url in reports and (entry.findtext(atom + "title") != reports[url]["title"]
                or not entry.findtext(atom + "published", "").startswith(str(reports[url]["date"]))):
            failures.append(f"Atom entry has incorrect publication identity: {url}")

    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    sitemap = {node.text for node in ET.parse(PUBLIC / "sitemap.xml").iter(ns + "loc")}
    if not reports.keys() <= sitemap or any(
        url.startswith((origin + "/labs/", origin + "/projects/")) for url in sitemap
    ):
        failures.append("Sitemap must include research reports and exclude compatibility URLs")

    events = json.loads(Path("data/generated/labs-events.json").read_text())["events"]
    published = {event["model_url"] + "#" + event["event_id"]: event["event_date"]
                 for event in events if event["publication_state"] == event["evidence_state"] == "published"}
    recent = re.search(r'<section class="operator-pane recent-evidence".*?</section>', home, re.S)
    shown = re.findall(r'<time datetime="([^"]+)">[^<]+</time></p>\s*<a href="([^"]+)">', recent[0]) if recent else []
    expected_dates = sorted(published.values(), reverse=True)[:3]
    actual_dates = [date for date, url in shown if published.get(url) == date]
    if actual_dates != expected_dates or len(shown) != len(expected_dates) + 1 or shown[-1] != max(
        (str(report["date"]), url) for url, report in reports.items()
    ):
        failures.append("Recent evidence must use the newest published event dates and the latest report")
    if 'rel="alternate" type="application/atom+xml"' not in home:
        failures.append("Homepage is missing Atom feed discovery")


def main() -> int:
    failures: list[str] = []
    project_files = sorted(path for path in (CONTENT / "projects").glob("*.md") if path.name != "_index.md")
    public_projects: dict[str, str] = {}
    seen = set()
    for path in project_files:
        data = frontmatter(path)
        extra = data.get("extra", {})
        seen.add(path.name)
        if "public_project" not in extra:
            failures.append(f"{path}: explicit extra.public_project is required")
            continue
        if extra["public_project"]:
            public_projects[path.name] = data["title"]
        if data.get("in_search", True):
            failures.append(f"{path}: compatibility project pages must set in_search = false")
    if seen != set(LEGACY_PROJECTS):
        failures.append(f"project compatibility pages must be exactly {LEGACY_PROJECTS}; found {sorted(seen)}")
    if public_projects:
        failures.append(f"no project page may be a public directory entry; found {public_projects}")

    projects_index = (CONTENT / "projects" / "_index.md").read_text(encoding="utf-8").lower()
    if "technical notes" in projects_index:
        failures.append("Projects index still contains Technical Notes")

    records_index = frontmatter(CONTENT / "records" / "_index.md")
    if records_index.get("title") != "Research" or records_index.get("template") != "records_index.html":
        failures.append("Research index is not the canonical /records/ surface")


    baseline = (CONTENT / "records" / "local-llm-baseline.md").read_text(encoding="utf-8")
    if "historical baseline predates the current welp" not in baseline.lower():
        failures.append("Local LLM Baseline lacks historical/WELP boundary")

    if PUBLIC.is_dir():
        projects_html = PUBLIC / "projects" / "index.html"
        if not projects_html.is_file():
            failures.append("built project compatibility index is missing")
        else:
            body = html_unescape(projects_html.read_text(encoding="utf-8"))
            if ">Projects<" in body:
                failures.append("built /projects/ still uses the Projects navigation label")
            for slug in ("llmgauge", "wumbos", "monolith", "wumbojetsii", "wumbo-core"):
                if f'/projects/{slug}/' in body:
                    failures.append(f"compatibility index lists /projects/{slug}/")
                leaf = PUBLIC / "projects" / slug / "index.html"
                if not leaf.is_file():
                    failures.append(f"compatibility page missing: /projects/{slug}/")
        home = html_unescape((PUBLIC / "index.html").read_text(encoding="utf-8"))
        for banned in ("LLMGauge", "wumbOS", "flagship", "/projects/"):
            if banned in home:
                failures.append(f"homepage still promotes {banned}")
        evaluations = html_unescape((PUBLIC / "evaluations" / "index.html").read_text(encoding="utf-8"))
        if "Historical evaluation notice" not in evaluations:
            failures.append("evaluations catalog missing historical notice")
        if "results from WELP and other testing methods" not in evaluations:
            failures.append("evaluations notice implies every result was WELP")
        check_discovery(home, failures)
        for path in (PUBLIC / "evaluations").glob("*/index.html"):
            EvaluationMarkup(path, failures).feed(path.read_text(encoding="utf-8"))
        for name in (".agents", "tmp", "data"):
            if (PUBLIC / name).exists():
                failures.append(f"Private source directory unexpectedly present in public output: {name}")

    if failures:
        print("FAIL")
        print("\n".join(f"- {failure}" for failure in failures))
        return 1
    print("PASS: research-site content ownership contract")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""sync_labs.py — deterministic WumboLabs publication sync (v3, central source).

Materializes the pinned central registry into data/labs-registry.json, with
stable model_id / profile_id / event_id identity, then consumes each generated
event's canonical website-publication export (schema wumbolabs-labs-publication/1),
validates identity, and renders:

  - exactly ONE canonical Evaluation model page per model_id
    (content/evaluations/<model_id>.md, aggregating all of the model's profiles
    and events, current state first);
  - compatibility redirect stubs for superseded event-style Labs URLs
    (served at /labs/<old-slug>/ via a page path override, meta-refreshing to
    /evaluations/<model_id>/#<event_id>);
  - the Cloudflare Pages _redirects file (static/_redirects) covering retired
    /labs/ URLs and every old model-page URL;
  - a machine-readable route migration map
    (data/generated/route-migration.json);
  - machine-readable generated data (data/generated/labs-models.json,
    labs-events.json for event chronology, and labs-freshness.json
    provenance).

Contract (documented in docs/labs-publication-workflow.md):
    one model_id        = one canonical Evaluation page
    one profile_id      = one materially distinct tested scientific surface
    one event_id        = one dated evidence event on the model page
    one profile may contain many events; one model may contain many profiles

The website is a DERIVATIVE of canonical public evidence. This script never
invents canonical URLs: an export whose canonical_evidence state is
PENDING_HUMAN_GATE renders with an explicit evidence-pending state.

Usage (from the repository root):
    python scripts/sync_labs.py
    python scripts/sync_labs.py --check   (verify only, no writes)
    python scripts/sync_labs.py selftest

Exit codes: 0 ok; 1 structural/data error; 2 usage error.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path
from typing import Any

import labs_findings_render  # findings-first Evaluation page renderer

REGISTRY_PATH = Path("data/labs-registry.json")
EVENT_BODIES = Path("data")  # hand-authored event bodies resolve under data/
GENERATED_MODELS = Path("data/generated/labs-models.json")
GENERATED_EVENTS = Path("data/generated/labs-events.json")
GENERATED_FRESHNESS = Path("data/generated/labs-freshness.json")
GENERATED_ROUTE_MIGRATION = Path("data/generated/route-migration.json")
EVALUATIONS_PAGES = Path("content/evaluations")
RECORDS_PAGES = Path("content/records")  # hand-maintained technical records
REDIRECTS_FILE = Path("static/_redirects")
BASE = Path(".")  # repository root; all repo-relative paths resolve against this

# Hand-maintained pre-Evaluations redirect lines, preserved verbatim so the
# generated _redirects file stays the single complete source of route
# compatibility (sync rewrites the whole file deterministically).
HISTORICAL_REDIRECT_LINES = [
    "/lab-notes/ /records/ 301",
    "/benchmarks/ /records/ 301",
    "/lab-notes/wumbolabs-first-build/ /records/wumbolabs-first-build/ 301",
    "/benchmarks/local-llm-baseline/ /records/local-llm-baseline/ 301",
    "/benchmarks/mellum2-agent-backend-test/ /records/mellum2-agent-backend-test/ 301",
    "/lab-notes/gemma-12b-practical-use/ /records/gemma-12b-practical-use/ 301",
    "/benchmarks/gemma-12b-practical-use-v1/ /records/gemma-12b-practical-use/ 301",
]

EXPORT_SCHEMA = "wumbolabs-labs-publication/1"
DISPOSITIONS = {"WEBSITE_READY", "WEBSITE_BLOCKED", "NOT_FOR_PUBLICATION", "WEBSITE_PUBLISHED"}
EVIDENCE_STATES = {"PUBLISHED", "PENDING_HUMAN_GATE"}
REGISTRY_PUBLICATION_STATES = {"published", "evidence-pending-human-gate"}
PROFILE_STATUSES = {"current", "current-alternate", "historical", "superseded", "specialized"}
EVENT_TYPES = {
    "initial-evaluation", "welp-recharacterization", "profile-canonical-promotion",
    "context-envelope-completion", "follow-up", "specialized-test",
    "practical-use-comparison", "benchmark-only", "profile-optimization", "integration-test",
    "welp-agentic-methodology-validation",
}
# Evidence maturity labels (census vocabulary). Required on every registry entry
# since the 2026-09-12 full-evidence census; displayed verbatim on model pages.
MATURITIES = {
    "CURRENT_WELP", "FULL_EVALUATION", "HISTORICAL_EVALUATION", "PARTIAL_EVALUATION",
    "SPECIALIZED_TEST", "BENCHMARK_ONLY", "PRACTICAL_USE", "PROFILE_OPTIMIZATION",
    "CONTEXT_COMPLETION", "RELIABILITY_TEST", "PROTOCOL_BLOCKED", "EARLY_STOP",
    "INTEGRATION_TEST", "UNRESOLVED_HISTORICAL",
}
REQUIRED_EXPORT_KEYS = [
    "schema", "campaign", "disposition", "model", "artifact", "runtime",
    "hardware", "welp", "context", "quality", "localmaxxing",
    "canonical_evidence", "public_summary",
]
DATE_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
ID_RE = re.compile(r"^[a-z0-9][a-z0-9.-]*$")
EVENT_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
PUBLIC_ARTIFACT_PATH_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*(/[A-Za-z0-9][A-Za-z0-9._-]*)*")

# Evidence surfaces understood by the current-state precedence rule. A later
# event only supersedes the surfaces its evidence_scope declares (context-only
# completions never replace classification/reliability/capabilities).
SURFACES = {
    "model-classification", "reliability", "capabilities", "context",
    "performance", "serving-profile", "localmaxxing", "protocol-development",
    # census additions: bounded testing surfaces that never supersede the
    # canonical WELP surfaces above
    "specialized", "practical-use", "agent-backend", "agentic",
}


def fail(message: str) -> "NoReturn":  # type: ignore[valid-type]
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def safe_rel_path(value: Any, field: str, slug: str) -> Path:
    if not isinstance(value, str) or not value:
        fail(f"registry entry {slug!r}: {field} must be a non-empty relative path")
    path = Path(value)
    if path.is_absolute() or ".." in path.parts:
        fail(f"registry entry {slug!r}: {field} must not be absolute or contain '..': {value!r}")
    return path


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_registry() -> dict[str, Any]:
    registry_path = BASE / REGISTRY_PATH
    if not registry_path.is_file():
        fail(f"registry not found: {registry_path}")
    try:
        registry = json.loads(registry_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"registry is invalid JSON: {exc}")
    if registry.get("version") not in (2, 3):
        fail(f"unsupported registry version: {registry.get('version')!r}")
    models = registry.get("models")
    if not isinstance(models, list) or not models:
        fail("registry must contain a non-empty models list")
    if not isinstance(registry.get("records"), list) or not registry["records"]:
        fail("registry must contain a non-empty records list")
    return registry


def validate_registry(registry: dict[str, Any]) -> None:
    model_ids: set[str] = set()
    for model in registry["models"]:
        mid = model.get("model_id")
        if not isinstance(mid, str) or not ID_RE.fullmatch(mid):
            fail(f"registry model has invalid model_id {mid!r}")
        if mid in model_ids:
            fail(f"duplicate registry model_id: {mid!r}")
        if not isinstance(model.get("display_name"), str) or not model["display_name"].strip():
            fail(f"registry model {mid!r}: display_name is required")
        model_ids.add(mid)

    slugs: set[str] = set()
    event_ids: set[str] = set()
    legacy_urls: dict[str, str] = {}
    profile_models: dict[str, str] = {}
    declared_profiles = {p["profile_id"]: p for p in registry.get("profiles", [])}
    for entry in registry["records"]:
        slug = entry.get("slug")
        if not slug or not isinstance(slug, str):
            fail("registry entry missing slug")
        if slug in slugs:
            fail(f"duplicate registry slug: {slug!r}")
        slugs.add(slug)

        eid = entry.get("event_id")
        if not isinstance(eid, str) or not EVENT_ID_RE.fullmatch(eid):
            fail(f"registry entry {slug!r}: invalid event_id {eid!r}")
        if eid in event_ids:
            fail(f"duplicate registry event_id: {eid!r} (slug {slug!r})")
        event_ids.add(eid)

        mid = entry.get("model_id")
        if mid not in model_ids:
            fail(f"registry entry {slug!r}: model_id {mid!r} is not declared in registry models "
                 "(model events must aggregate into a declared model; technical records stay "
                 "out of this registry entirely)")
        pid = entry.get("profile_id")
        if not isinstance(pid, str) or not ID_RE.fullmatch(pid):
            fail(f"registry entry {slug!r}: invalid profile_id {pid!r}")
        if entry.get("event_type") not in EVENT_TYPES:
            fail(f"registry entry {slug!r}: invalid event_type {entry.get('event_type')!r}; "
                 f"expected one of {sorted(EVENT_TYPES)}")
        for field in ("event_date", "record_date"):
            if not isinstance(entry.get(field), str) or not DATE_RE.fullmatch(entry[field]):
                fail(f"registry entry {slug!r}: {field} must be YYYY-MM-DD")
        if entry.get("publication_state") not in REGISTRY_PUBLICATION_STATES:
            fail(f"registry entry {slug!r}: invalid publication_state {entry.get('publication_state')!r}")
        if entry.get("profile_status") is not None and entry["profile_status"] not in PROFILE_STATUSES:
            fail(f"registry entry {slug!r}: invalid profile_status {entry['profile_status']!r}")
        scope = entry.get("evidence_scope")
        if not isinstance(scope, list) or not scope or not all(s in SURFACES for s in scope):
            fail(f"registry entry {slug!r}: evidence_scope must be a non-empty list of {sorted(SURFACES)}")
        maturity = entry.get("evidence_maturity")
        if maturity not in MATURITIES:
            fail(f"registry entry {slug!r}: evidence_maturity must be one of {sorted(MATURITIES)}")

        related_models = entry.get("related_model_ids") or []
        shared_notes = entry.get("shared_model_notes") or {}
        if not isinstance(related_models, list) or \
                any(mid not in model_ids for mid in related_models):
            fail(f"registry entry {slug!r}: related_model_ids must all be declared registry models")
        if set(shared_notes) - set(related_models):
            fail(f"registry entry {slug!r}: shared_model_notes keys must be listed in related_model_ids")
        if related_models and not entry.get("shared_event_id"):
            fail(f"registry entry {slug!r}: related_model_ids entries require a shared_event_id")
        related_profiles = entry.get("related_profile_ids") or []
        if not isinstance(related_profiles, list):
            fail(f"registry entry {slug!r}: related_profile_ids must be a list")

        # Scientific identity is independent of repository topology.
        if profile_models.setdefault(pid, mid) != mid:
            fail(f"profile_id {pid!r} belongs to conflicting models")
        if registry["version"] == 3:
            if pid not in declared_profiles or declared_profiles[pid]["model_id"] != mid:
                fail(f"registry entry {slug!r}: unknown or cross-model profile")
            evidence = entry.get("canonical_evidence") or {}
            if evidence.get("repo") != "WumboLabs/evaluations" or not re.fullmatch(
                    r"[0-9a-f]{40}", str(evidence.get("commit", ""))):
                fail(f"registry entry {slug!r}: canonical evidence requires central repo and full commit")
            path = evidence.get("path")
            if not isinstance(path, str) or not PUBLIC_ARTIFACT_PATH_RE.fullmatch(path):
                fail(f"registry entry {slug!r}: invalid canonical evidence path")
            expected_url = f"https://github.com/WumboLabs/evaluations/blob/{evidence['commit']}/{path}"
            if evidence.get("url") != expected_url:
                fail(f"registry entry {slug!r}: canonical evidence URL must match its immutable pin")

        authoring = entry.get("authoring")
        if authoring == "hand-authored":
            body_rel = safe_rel_path(entry.get("event_body"), "event_body", slug)
            if not (BASE / EVENT_BODIES / body_rel).is_file():
                fail(f"hand-authored event body missing for {slug!r}: data/{body_rel}")
        elif authoring == "generated":
            if not isinstance(entry.get("source"), dict):
                fail(f"registry entry {slug!r}: generated entries require a source pin")
        else:
            fail(f"registry entry {slug!r}: authoring must be hand-authored or generated")

        for url in entry.get("legacy_urls") or []:
            if url in legacy_urls:
                fail(f"legacy URL {url!r} declared twice ({legacy_urls[url]!r} and {slug!r})")
            seg_match = re.fullmatch(r"/labs/([^/]+)/", url)
            if seg_match and (seg_match.group(1) in model_ids
                              or seg_match.group(1) in {url_slug(m) for m in model_ids}):
                fail(f"legacy URL {url!r} collides with a canonical model page URL")
            legacy_urls[url] = slug


def validate_export(raw: bytes, origin: str) -> dict[str, Any]:
    try:
        export = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        fail(f"{origin}: export is not valid UTF-8 JSON: {exc}")
    if not isinstance(export, dict):
        fail(f"{origin}: export must be a JSON object")
    if export.get("schema") != EXPORT_SCHEMA:
        fail(f"{origin}: unsupported schema {export.get('schema')!r}; expected {EXPORT_SCHEMA!r}")
    missing = [k for k in REQUIRED_EXPORT_KEYS if k not in export]
    if missing:
        fail(f"{origin}: export missing required keys: {', '.join(missing)}")
    disposition = export.get("disposition")
    if disposition not in DISPOSITIONS:
        fail(f"{origin}: invalid disposition {disposition!r}; expected one of {sorted(DISPOSITIONS)}")
    if disposition in ("WEBSITE_BLOCKED", "NOT_FOR_PUBLICATION") and not export.get("reason"):
        fail(f"{origin}: {disposition} requires a reason")
    if ('welp_sections' in export
            and disposition not in ('WEBSITE_READY', 'WEBSITE_PUBLISHED')):
        fail(f"{origin}: WELP section export is not approved for public visibility")
    if 'welp_sections' in export:
        acceptance = export.get('scientific_acceptance') or {}
        manifests = {s['section']: s['manifest_sha256'] for s in export['welp_sections']}
        if (acceptance.get('schema') != 'welp-scientific-acceptance/1'
                or acceptance.get('decision') != 'HUMAN_ACCEPTED'
                or acceptance.get('campaign_id') != export['campaign']
                or acceptance.get('section_manifests') != manifests
                or not re.fullmatch(r'[0-9a-f]{64}', acceptance.get('review_source_sha256', ''))):
            fail(f"{origin}: WELP scientific acceptance must bind the exact finalized event")
        heli = next((s for s in export['welp_sections'] if s['section'] == 'helicopterbench'), None)
        media = export.get('gameplay_media')
        if heli and not media and not export.get('gameplay_unavailable_reason'):
            fail(f"{origin}: HelicopterBench needs verified event footage or an explicit unavailable reason")
        if media:
            identity = export.get('identity') or {}
            event = identity.get('event_id', '')
            if (not heli or not ID_RE.fullmatch(event)
                    or media.get('event_id') != event
                    or media.get('profile_id') != heli['profile_id']
                    or media.get('methodology') != heli['methodology']
                    or media.get('model_artifact_sha256') != export['artifact']['sha256']
                    or media.get('url') != f'/media/evaluations/{event}/gameplay.mp4'
                    or not re.fullmatch(r'[0-9a-f]{64}', media.get('game_sha256', ''))
                    or not re.fullmatch(r'[0-9a-f]{64}', media.get('sha256', ''))):
                fail(f"{origin}: gameplay attribution must match this event, profile and artifact")
            asset = BASE / 'static' / media['url'].lstrip('/')
            if not asset.is_file() or hashlib.sha256(asset.read_bytes()).hexdigest() != media['sha256']:
                fail(f"{origin}: gameplay asset missing or checksum mismatch")
    display_name = (export.get("model") or {}).get("display_name")
    if not isinstance(display_name, str) or not display_name.strip():
        fail(f"{origin}: model.display_name is required")
    evidence = export.get("canonical_evidence")
    if not isinstance(evidence, dict) or evidence.get("state") not in EVIDENCE_STATES:
        fail(f"{origin}: canonical_evidence.state must be one of {sorted(EVIDENCE_STATES)}")
    current = evidence.get("repo") == "WumboLabs/evaluations" or "path" in evidence
    if current and evidence["state"] == "PUBLISHED":
        if evidence.get("repo") != "WumboLabs/evaluations" or not re.fullmatch(r"[0-9a-f]{40}", evidence.get("commit", "")):
            fail(f"{origin}: current evidence requires central repo and full commit SHA")
        path = evidence.get("path", "")
        if not isinstance(path, str) or not PUBLIC_ARTIFACT_PATH_RE.fullmatch(path):
            fail(f"{origin}: current evidence requires a safe relative path")
        url = f"https://github.com/WumboLabs/evaluations/blob/{evidence['commit']}/{path}"
        if evidence.get("url") not in (None, url):
            fail(f"{origin}: current evidence URL disagrees with its immutable citation")
        evidence["url"] = url
    elif evidence["state"] == "PUBLISHED" and not evidence.get("url"):
        fail(f"{origin}: legacy PUBLISHED evidence requires url")
    if evidence["state"] == "PENDING_HUMAN_GATE" and (evidence.get("url") or "commit" in evidence or "path" in evidence):
        fail(f"{origin}: PENDING_HUMAN_GATE must not claim a published citation")
    if current:
        identity = export.get("identity")
        if not isinstance(identity, dict) or any(not identity.get(k) for k in ("model_id", "profile_id", "event_id", "event_type")):
            fail(f"{origin}: current publication requires model/profile/event identity")
    lmx = export.get("localmaxxing")
    if not isinstance(lmx, dict) or not lmx.get("status"):
        fail(f"{origin}: localmaxxing.status is required")
    if not isinstance(export.get("public_summary"), str) or not export["public_summary"].strip():
        fail(f"{origin}: public_summary must be a non-empty string")
    return export


def resolve_source(entry: dict[str, Any], local_exports: Path | None) -> tuple[bytes, dict[str, Any]]:
    """Return (raw export bytes, provenance) for a generated record entry."""
    source = entry.get("source") or {}
    kind = source.get("kind")
    provenance: dict[str, Any] = {"kind": kind}
    if kind in ("local-export", "repository-cache"):
        source_root = BASE if kind == "repository-cache" else local_exports
        if source_root is None:
            fail(f"registry entry {entry.get('slug')!r} needs --local-exports DIR to resolve source.file")
        rel = safe_rel_path(source.get("file"), "source.file", entry["slug"])
        path = source_root / rel
        if not path.is_file():
            fail(f"local export not found for {entry.get('slug')!r}: {path}")
        raw = path.read_bytes()
        expected = source.get("sha256")
        if not expected:
            fail(
                f"registry entry {entry.get('slug')!r}: local-export source requires a "
                "sha256 pin pinning the exact export bytes consumed"
            )
        actual = sha256_bytes(raw)
        if expected != actual:
            fail(
                f"local export hash mismatch for {entry.get('slug')!r}: "
                f"registry pins {expected}, file is {actual} ({path}). "
                "Update the registry pin deliberately, never silently."
            )
        provenance.update({"file": rel.as_posix(), "sha256": actual})
        if kind == "repository-cache":
            if source.get("repo") != "WumboLabs/evaluations" or not re.fullmatch(
                    r"[0-9a-f]{40}", str(source.get("ref", ""))):
                fail(f"registry entry {entry['slug']!r}: invalid central cache pin")
            public_path = source.get("path")
            if not isinstance(public_path, str) or not PUBLIC_ARTIFACT_PATH_RE.fullmatch(public_path):
                fail(f"registry entry {entry['slug']!r}: invalid central export path")
            provenance.update({k: source[k] for k in ("repo", "ref", "path")})
            provenance["resolved_commit"] = source["ref"]
            provenance["url"] = f"https://raw.githubusercontent.com/{source['repo']}/{source['ref']}/{source['path']}"
        return raw, provenance
    if kind == "github-raw":
        import urllib.error
        import urllib.request

        repo, ref = source.get("repo"), source.get("ref", "main")
        path = source.get("path")
        if not (repo and path):
            fail(f"registry entry {entry.get('slug')!r}: github-raw source needs repo and path")
        url = f"https://raw.githubusercontent.com/{repo}/{ref}/{path}"
        try:
            with urllib.request.urlopen(url, timeout=20) as response:
                if response.status != 200:
                    fail(f"fetch failed for {url} with HTTP status {response.status}")
                raw = response.read()
        except urllib.error.URLError as exc:
            fail(f"fetch failed for {url}: {exc}")
        if source.get("sha256") and sha256_bytes(raw) != source["sha256"]:
            fail(f"github source hash mismatch for {entry['slug']!r}")
        provenance.update({"repo": repo, "ref": ref, "path": path, "url": url,
                           "sha256": sha256_bytes(raw)})
        if re.fullmatch(r"[0-9a-f]{40}", str(ref)):
            # the pin already is the exact commit; no resolution (or API call) needed
            provenance["resolved_commit"] = ref
            return raw, provenance
        api_url = f"https://api.github.com/repos/{repo}/commits/{ref}"
        try:
            req = urllib.request.Request(api_url, headers={"Accept": "application/vnd.github+json"})
            with urllib.request.urlopen(req, timeout=20) as response:
                commit = json.loads(response.read().decode("utf-8"))
            provenance["resolved_commit"] = commit.get("sha")
        except (urllib.error.URLError, json.JSONDecodeError) as exc:
            fail(f"could not resolve commit SHA for {repo}@{ref}: {exc}")
        return raw, provenance
    fail(f"registry entry {entry.get('slug')!r}: unsupported source kind {kind!r}")


def fmt(value: Any, default: str = "not recorded") -> str:
    if value is None or value == "":
        return default
    if isinstance(value, bool):
        return "YES" if value else "NO"
    return str(value)


def url_slug(model_id: str) -> str:
    """Public URL slug for a model page.

    Zola's default path slugification rewrites '.' to '-', so the published
    route of a model page is /labs/<slug(model_id)>/. Verified against the
    live site: /labs/lfm2.5-1.2b/ -> /labs/lfm2-5-1-2b/.
    """
    return model_id.replace(".", "-")


def hand_authored_event_body(entry: dict[str, Any]) -> str:
    rel = safe_rel_path(entry.get("event_body"), "event_body", entry["slug"])
    path = BASE / EVENT_BODIES / rel
    return path.read_text(encoding="utf-8").rstrip() + "\n"


def event_body(entry: dict[str, Any], exports: dict[str, dict[str, Any]]) -> str:
    """Event body for narrative (hand-authored) records. Generated records
    render entirely from their exports in labs_findings_render."""
    return hand_authored_event_body(entry)


def current_event(entries: list[dict[str, Any]], surface: str,
                  state: dict[str, Any] | None = None) -> dict[str, Any] | None:
    """Latest event whose evidence_scope covers `surface`.

    Deterministic precedence: greatest event_date wins; ties break on the
    lexicographically greatest slug. A later event can only supersede the
    surfaces it declares.
    """
    if state is not None and surface in state:
        event_id = state[surface]
        if event_id is None:
            return None
        selected = next((e for e in entries if e['event_id'] == event_id), None)
        if selected is None:
            fail(f"central current-state {surface!r} references missing event {event_id!r}")
        return selected
    cands = [e for e in entries if surface in (e.get("evidence_scope") or [])]
    if not cands:
        return None
    return max(cands, key=lambda e: (e["event_date"], e["slug"]))


def recommended_profile(entries: list[dict[str, Any]],
                        state: dict[str, Any] | None = None) -> dict[str, Any] | None:
    """Profile of the latest serving-profile event; fallback: latest practical-use
    event; final fallback: latest event overall. Benchmark-only or specialized
    events must not masquerade as the recommended practical surface."""
    if state is not None and 'recommended_profile_id' in state:
        profile_id = state['recommended_profile_id']
        if profile_id is None:
            return None
        selected = current_event(entries, 'serving-profile', state)
        if selected and selected['profile_id'] == profile_id:
            return selected
        candidates = [e for e in entries if e['profile_id'] == profile_id]
        if not candidates:
            fail(f"central recommended profile {profile_id!r} has no event")
        return max(candidates, key=lambda e: (e['event_date'], e['slug']))
    e = current_event(entries, "serving-profile") or \
        current_event(entries, "practical-use") or \
        max(entries, key=lambda e: (e["event_date"], e["slug"]))
    return e


def anchor_link(entry: dict[str, Any]) -> str:
    title = entry.get("event_title") or entry.get("event_id")
    return f'[{title} ({entry["event_date"]})](/evaluations/{url_slug(entry["model_id"])}#{entry["event_id"]})'


def latest_evidence_date(entries: list[dict[str, Any]]) -> str | None:
    """Newest authoritative event date for one model's evidence."""
    return max((e["event_date"] for e in entries), default=None)


def editorial_presentation(markdown: str) -> str:
    """Copyedit known display text; leave unrecognized source wording intact."""
    replacements = {
        "The early-stop behavior is a feature of WELP transparency: the model failed the gate, so the evaluation stopped. "
        "This is not a protocol failure — it is the protocol working as designed.":
            "The evaluation stopped at the required gate because the model failed it.",
        "persists and worsens — BF16": "persists and worsens: BF16",
        "explanations — 0/12": "explanations: 0/12",
        "saturated — 5/5": "saturated: 5/5",
        "stands — the campaign": "stands; the campaign",
        "It complements — and must not be\ncompared numerically with — the canonical":
            "It complements the canonical",
        "RTX 5070 WELP campaign on this model.\n":
            "RTX 5070 WELP campaign on this model. The two hardware lanes must not be compared numerically.\n",
        "at 8k — Grug-12B": "at 8k: Grug-12B",
        "same suite — that model": "same suite; that model",
        "14/20 — all six": "14/20; all six",
        "verifiedRun null — the service": "verifiedRun null; the service",
        "32K default — not the 131K fp8 boundary)": "32K default, not the 131K fp8 boundary)",
        "bounded — not autonomous-agent qualification)": "bounded, not autonomous-agent qualification)",
        "weaker — the historical": "weaker; the historical",
        "Q4_0 + official mmproj — the only": "Q4_0 + official mmproj; the only",
        "Q4_K_M.gguf — the only": "Q4_K_M.gguf; the only",
        "6/7 constrained checks — one": "6/7 constrained checks; one",
        "VALIDATED — capacity": "VALIDATED: capacity",
        "FIT_LIMIT — measured:": "FIT_LIMIT (measured):",
        " — frozen gate G6": "; frozen gate G6",
        " — screening-level only.": "; screening-level only.",
        "reasoning starvation entirely — 0/40": "reasoning starvation entirely: 0/40",
        "Engine speed is invariant vs the sibling (pp512 4,351 / tg128 67.9) — the profile difference is token economics, not tok/s.":
            "Both profiles had the same throughput (pp512 4,351 / tg128 67.9) but differed in token use.",
        "Engine-native speed unchanged vs Reasoning On — deployment gains are token economics.":
            "Native throughput matched Reasoning On; the deployment used fewer tokens.",
        "The predecessor stopped on a frozen-methodology defect — an execution-valid":
            "The predecessor stopped because the frozen methodology could not classify the outcome. An execution-valid",
        "and emitted no visible answer, which the frozen vocabulary could not represent.":
            "and emitted no visible answer.",
        "at every tested rung — 8,192 / 32,768 / 131,072 / 262,144 — including":
            "at every tested rung (8,192, 32,768, 131,072 and 262,144 tokens), including",
        "Strict aggregate gate FAILED at every rung; divergence is explicit — content retrieval is perfect everywhere":
            "The strict aggregate gate failed at every rung. Content retrieval passed at every rung",
        "Hallucination resistance absent at 1.2B scale — every quant":
            "Hallucination resistance was absent at 1.2B scale: every quant",
        "FIT_LIMIT — arithmetic lower bound:": "FIT_LIMIT (arithmetic lower bound):",
        "FIT_LIMIT — measured admission failure": "FIT_LIMIT (measured admission failure)",
        "FIT_LIMIT — exceeds total VRAM": "FIT_LIMIT: exceeds total VRAM",
        "scored Agentic M3 — ": "scored Agentic M3: ",
        "1 recorded identities": "1 recorded identity",
        "not recorded tokens": "not recorded",
        "asserted 25 prime": "asserted that 25 is prime",
        "Scientific evaluation incomplete.":
            "Scientific evaluation was incomplete when this benchmark was published.",
        "Scientific evaluation incomplete and not accepted.":
            "When this benchmark was published, scientific evaluation was incomplete and had not been accepted.",
    }
    # Protect code, quotations, URLs, and HTML attributes before editing prose.
    protected = re.compile(
        r"(?ms:^```.*?^```[^\n]*$|^~~~.*?^~~~[^\n]*$)|"
        r"(?m:^>[^\n]*$|^(?: {4}|\t)[^\n]*$)|"
        r"`+[^`\n]*`+|“[^”\n]*”|(?<=\]\()[^)\n]+(?=\))|https?://[^\s)<>]+|</?[A-Za-z][^>\n]*>")
    tokens: list[str] = []

    def preserve(match: re.Match[str]) -> str:
        tokens.append(match.group())
        return f"\x00{len(tokens) - 1}\x00"

    text = protected.sub(preserve, markdown)
    for old, new in replacements.items():
        text = text.replace(old, new)
    # A colon introduces the qualifier in structured titles and report labels.
    label = re.compile(
        r"^(?:#{1,6} |Configuration:|Related tested profile:|Shared comparison:|"
        r"- (?:Profile:|\*\*(?:Outcome|Classification):\*\*)|"
        r"\*\*(?:Benchmark Only|Context Envelope|H1 Canonical Promotion|Initial Evaluation|"
        r"Practical Use|Profile Optimization|Specialized Test|WELP[^—\n]*) — )")
    text = "".join(
        re.sub(r"(?<=\|) — (?=\|)", " Not recorded ", row) if row.lstrip().startswith("|")
        else row.replace(" — ", ": ") if label.match(row)
        else row
        for row in text.splitlines(keepends=True)
    )
    return re.sub(r"\x00(\d+)\x00", lambda m: tokens[int(m[1])], text)


def render_model_page(model: dict[str, Any], entries: list[dict[str, Any]],
                      exports: dict[str, dict[str, Any]], catalog_weight: int,
                      shared_for_model: list[dict[str, Any]] | None = None,
                      profiles: dict[str, dict[str, Any]] | None = None) -> str:
    mid = model["model_id"]
    display = model["display_name"]
    entries_sorted = sorted(entries, key=lambda e: (e["event_date"], e["slug"]), reverse=True)
    state = model.get('current_state')
    cls_event = current_event(entries, "model-classification", state)
    ctx_event = current_event(entries, "context", state)
    rec_event = recommended_profile(entries, state)
    latest = entries_sorted[0]
    profile_events: dict[str, list[dict[str, Any]]] = {}
    for e in entries:
        profile_events.setdefault(e["profile_id"], []).append(e)
        # a shared single event can test several profiles of one model (e.g. a
        # fit test covering an Instruct variant and its Thinking sibling); the
        # related profiles appear as tested surfaces with the same event.
        for rpid in e.get("related_profile_ids") or []:
            profile_events.setdefault(rpid, []).append(e)

    # ordered profiles: current first, then by most recent event
    def profile_sort_key(pid: str) -> tuple[int, str]:
        status = next(e.get("profile_status") or "current" for e in profile_events[pid])
        latest_date = max(e["event_date"] for e in profile_events[pid])
        return (0 if status == "current" else 1, latest_date)

    profile_ids = sorted(profile_events, key=profile_sort_key, reverse=False)
    profile_ids.sort(key=lambda pid: profile_sort_key(pid))
    # stable: profile_sort_key sorts by (status-current, latest_date); reverse=False keeps
    # current first. Do not double-sort (kept explicit for clarity).

    # Findings-first presentation for every model page (website presentation
    # only; same inputs, one shared design). Reuses the precedence logic above.
    return labs_findings_render.render_findings_first_page(
        model=model, entries=entries, entries_sorted=entries_sorted,
        profile_ids=profile_ids, profile_events=profile_events,
        cls_event=cls_event, ctx_event=ctx_event, rec_event=rec_event,
        latest=latest, exports=exports, catalog_weight=catalog_weight,
        shared_for_model=shared_for_model, profiles=profiles,
        fmt=fmt, anchor_link=anchor_link, event_body=event_body,
        editorial_presentation=editorial_presentation)



def render_stub(entry: dict[str, Any], old_slug: str) -> str:
    """Compatibility page served at the legacy /labs/<old-slug>/ URL.

    Cloudflare Pages _redirects cannot target fragments, so event-style legacy
    URLs keep real HTML pages (path override) that meta-refresh to the event
    anchor on the canonical Evaluation page.
    """
    target = f"/evaluations/{url_slug(entry['model_id'])}/#{entry['event_id']}"
    display = entry.get("event_title") or entry.get("event_id")
    lines = [
        "+++",
        f'title = "{display} (moved)"',
        'description = "Compatibility page. This evidence event now lives on the canonical '
        'Evaluation page for its model."',
        'template = "redirect.html"',
        f'path = "/labs/{old_slug}/"',
        "",
        "weight = 1000",
        "[extra]",
        "redirect_page = true",
        f'redirect_to = "{target}"',
        "+++",
        "",
        f"This record moved to the canonical Evaluation page: [{display}]({target}).",
        "",
    ]
    return "\n".join(lines)


def write_if_changed(path: Path, content: str) -> bool:
    if path.is_file() and path.read_text(encoding="utf-8") == content:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def build_models_data(models: list[dict[str, Any]],
                      page_meta: dict[str, dict[str, Any]]) -> dict[str, Any]:
    return {
        "version": 1,
        "generated_by": "scripts/sync_labs.py (model-centric) from data/labs-registry.json",
        "models": [
            {
                "model_id": m["model_id"],
                "display_name": m["display_name"],
                "page": f"/evaluations/{url_slug(m['model_id'])}/",
                **page_meta.get(m["model_id"], {}),
            }
            for m in models
        ],
    }


CATALOG_SECTIONS = {
    "baseline": "Model/Core",
    "coding": "Coding",
    "advanced-reasoning": "Reasoning",
    "advanced-long-context": "Long Context",
    "advanced-tool-use": "Tool Use",
    "agentic": "Agentic",
    "agentic-readiness": "Agentic readiness",
    "helicopterbench": "HelicopterBench",
    "runtime-performance": "Runtime Performance",
}
CATALOG_GPU_RE = re.compile(r"\b(RTX 5070|RTX 2060 SUPER|AI PRO R9700)\b")


def catalog_evidence(entry: dict[str, Any], export: dict[str, Any]) -> tuple[str, list[str]]:
    if entry["publication_state"] != "published":
        return "", []
    sections = export.get("welp_sections") or []
    section_labels = sorted({CATALOG_SECTIONS[s["section"]] for s in sections
                             if s["section"] in CATALOG_SECTIONS})
    # Only use explicitly named hardware and do not assign one accelerator to
    # multiple deployments or a section whose profile differs from the event's.
    hardware = (export.get("hardware") or {}).get("gpu") or entry.get("hardware")
    gpus = set(CATALOG_GPU_RE.findall(str(hardware)))
    if len(gpus) == 1 and all(s.get("profile_id") == entry["profile_id"] for s in sections):
        return gpus.pop(), section_labels
    return "", section_labels

EVENT_TYPE_LABELS = {
    "benchmark-only": "Benchmark or measurement only",
    "context-envelope-completion": "Context measurements",
    "follow-up": "Follow-up evaluation",
    "initial-evaluation": "Initial evaluation",
    "practical-use-comparison": "Practical-use comparison",
    "profile-canonical-promotion": "Configuration update",
    "profile-optimization": "Profile optimization",
    "specialized-test": "Specialized evaluation",
    "welp-agentic-methodology-validation": "Agentic methodology validation",
    "welp-recharacterization": "WELP evaluation",
}
_ARTIFACT_LINK = re.compile(
    r"\[([^\]\n]+)\]\((https://huggingface\.co/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+"
    r"(?:/(?:tree|blob|resolve)/[A-Za-z0-9_./%+-]+)?)\)")
_LOCALMAXXING_RUN = re.compile(
    r"https://(?:www\.)?localmaxxing\.com/en/models/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+"
    r"\?run=[A-Za-z0-9]+(?=[)\s]|$)")


def _event_resources(entry, export, body, is_localmaxxing):
    source = entry.get("source") or {}
    structured = (f"https://github.com/{source['repo']}/blob/{source['ref']}/{source['path']}"
                  if source.get("kind") == "repository-cache" else "")
    report = entry.get("report_page") or ""
    if report.endswith(".md"):
        report = f"/{report[:-3]}/"
    artifacts = dict((url, label) for label, url in _ARTIFACT_LINK.findall(body))
    submission = export.get("localmaxxing") or {}
    ref = submission.get("submission_ref") or ""
    run = _LOCALMAXXING_RUN.match(ref) if submission.get("verified_run") is True else None
    if is_localmaxxing and re.search(r"(?:status|decision):\s*\*\*approved\*\*.*verified run:\s*\*\*yes\*\*",
                                     body, flags=re.I):
        run = _LOCALMAXXING_RUN.search(body)
    workload = re.search(r"LocalMaxxing canonical `([a-zA-Z0-9._-]+)`", body)
    return {
        "structured_url": structured,
        "long_report_url": report,
        "artifacts": [{"url": url, "label": label} for url, label in artifacts.items()],
        "result_url": run.group() if run else "",
        "workload": workload[1] if workload and is_localmaxxing else "",
    }


def _recent_events(events):
    """Select up to three event anchors, with distinct models in the independent lane."""
    independent_types = {
        "initial-evaluation", "welp-recharacterization", "follow-up", "specialized-test",
        "practical-use-comparison", "context-envelope-completion",
    }
    selected = []
    seen = set()
    for event in events:
        if (not event["public_evidence"] or event["event_type"] not in independent_types
                or event["model_id"] in seen):
            continue
        selected.append(event["event_id"])
        seen.add(event["model_id"])
        if len(selected) == 3:
            break
    return selected



def _model_resources(events):
    """Group published URLs by purpose. Keep one scoped listing per distinct URL."""
    kinds = (
        ("reports", "Original report", "Original reports"),
        ("artifacts", "Model artifact", "Model artifacts"),
        ("data", "Source data", "Source data"),
        ("localmaxxing", "LocalMaxxing", "LocalMaxxing runs"),
        ("research", "Related research", "Related research"),
        ("citations", "Citation", "Citations"),
    )
    by_model = {}
    for event in events:
        if not event["public_evidence"]:
            continue
        groups = by_model.setdefault(event["model_id"], {})
        title = "LocalMaxxing speed benchmark" if event["is_localmaxxing"] else event["event_title"]
        scoped = {
            "event": title, "date": event["event_date"], "gpu_labels": event["gpu_labels"],
            "configuration": event["profile_name"],
        }
        candidates = [
            ("reports", event["evidence_url"], "Original report"),
            ("data", event["structured_url"], "Structured evidence (JSON)"),
            ("localmaxxing", event["result_url"], "Verified run"),
            ("research", event["long_report_url"], "Read the research"),
            ("citations", f'#{event["event_id"]}-citation', "Cite this event"),
            *(("artifacts", asset["url"], asset["label"]) for asset in event["artifacts"]),
        ]
        for kind, url, label in candidates:
            if url:
                groups.setdefault(kind, {}).setdefault(url, {"url": url, "label": label, **scoped})
    return {
        mid: [
            {"key": kind, "label": single if len(groups[kind]) == 1 else plural,
             "links": list(groups[kind].values())}
            for kind, single, plural in kinds if kind in groups
        ]
        for mid, groups in by_model.items()
    }


def build_events_data(registry: dict[str, Any], exports: dict[str, dict[str, Any]]) -> dict[str, Any]:
    models = {m["model_id"]: m for m in registry["models"]}
    events = []
    for entry in registry["records"]:
        export = exports.get(entry["slug"])
        evidence = entry.get("canonical_evidence") or {}
        hardware = entry.get("hardware")
        headline = entry.get("headline")
        if export:
            hw = export["hardware"]
            gpu = fmt(hw.get("gpu"))
            machine = hw.get("machine")
            hardware = f"{machine} ({gpu})" if machine else gpu
            headline = export.get("record_description") or export["public_summary"]
        catalog_gpu, catalog_sections = catalog_evidence(entry, export or {})
        public = entry["publication_state"] == "published"
        public_evidence = public and str(evidence.get("state")).casefold() == "published"
        localmaxxing = entry["event_type"] == "benchmark-only" and "localmaxxing" in (
            entry.get("evidence_scope") or ())
        body = hand_authored_event_body(entry) if public_evidence and entry.get("event_body") else ""
        events.append({
            "event_id": entry["event_id"],
            "slug": entry["slug"],
            "model_id": entry["model_id"],
            "model": models[entry["model_id"]]["display_name"],
            "event_type": entry.get("event_type"),
            "event_type_label": EVENT_TYPE_LABELS.get(entry["event_type"], entry["event_type"].replace("-", " ").capitalize()),
            "event_kicker": entry.get("event_kicker"),
            "event_title": entry.get("event_title"),
            "profile_id": entry.get("profile_id"),
            "profile_name": entry.get("profile_name"),
            "date": entry.get("record_date"),
            "publication_state": entry["publication_state"],
            "catalog_gpu": catalog_gpu,
            "catalog_sections": catalog_sections,
            "event_date": entry.get("event_date"),
            "status": entry.get("welp_status"),
            "evidence_maturity": entry.get("evidence_maturity"),
            "shared_event_id": entry.get("shared_event_id"),
            "related_model_ids": entry.get("related_model_ids"),
            "hardware": hardware,
            "headline": headline,
            "evidence_url": evidence.get("url"),
            "evidence_state": evidence.get("state"),
            "model_url": f"/evaluations/{url_slug(entry['model_id'])}/",
            "report_page": entry.get("report_page"),
            "public_evidence": public_evidence,
            "is_localmaxxing": localmaxxing,
            "gpu_labels": labs_findings_render.event_gpu_labels(entry, export or {}) if public else [],
            "published_date": (entry.get("publication_provenance") or {}).get("published_date"),
            **(_event_resources(entry, export or {}, body, localmaxxing) if public_evidence else {}),
        })
    ordered = sorted(events, key=lambda e: (e["event_date"], e["event_id"]), reverse=True)
    model_hardware: dict[str, dict[str, str]] = {mid: {} for mid in models}
    for event in ordered:
        if event["publication_state"] != "published":
            continue
        for gpu in event["gpu_labels"]:
            model_hardware[event["model_id"]].setdefault(gpu, event["event_id"])
    return {
        "version": 1,
        "generated_by": "scripts/sync_labs.py (model-centric) from data/labs-registry.json",
        "catalog_gpus": sorted({e["catalog_gpu"] for e in events if e["catalog_gpu"]}),
        "catalog_sections": sorted({s for e in events for s in e["catalog_sections"]}),
        "event_types": {kind: label for kind, label in EVENT_TYPE_LABELS.items()
                        if any(e["public_evidence"] and e["event_type"] == kind for e in events)},
        "model_hardware": model_hardware,
        "model_resources": _model_resources(ordered),
        "recent_evaluations": _recent_events(ordered),
        "events": events,
    }


def build_redirects(models: list[dict[str, Any]], registry: dict[str, Any]) -> str:
    """Deterministic Cloudflare Pages _redirects content.

    The retired /labs/ section root and every old canonical model-page URL are
    permanent redirects here. Event-style legacy URLs are NOT listed: they keep
    real HTML stub pages so the fragment in their compatibility target
    (/evaluations/<model>/#<event>) survives — _redirects cannot express fragments.
    """
    lines = [
        "# Generated by scripts/sync_labs.py — legacy route compatibility.",
        "# Do not edit by hand; changes belong in the sync script/registry.",
        "# Historical (pre-2026-09) address changes:",
        *HISTORICAL_REDIRECT_LINES,
        "# 2026-09-12 Evaluations consolidation (/labs/ -> /evaluations/):",
        "/labs/ /evaluations/ 301",
    ]
    for model in sorted(models, key=lambda m: (m.get("weight") or 0, m["model_id"])):
        slug = url_slug(model["model_id"])
        lines.append(f"/labs/{slug}/ /evaluations/{slug}/ 301")
    return "\n".join(lines) + "\n"


def technical_record_slugs() -> list[str]:
    """Hand-maintained technical record pages (URLs preserved, no redirects)."""
    if not (BASE / RECORDS_PAGES).is_dir():
        return []
    return sorted(p.stem for p in (BASE / RECORDS_PAGES).glob("*.md") if p.name != "_index.md")


def build_route_migration(models: list[dict[str, Any]],
                          registry: dict[str, Any]) -> dict[str, Any]:
    """Machine-readable old-URL -> new-URL map (see handoff contract §15)."""
    mappings: list[dict[str, Any]] = [
        {"old_url": "/labs/", "content_type": "section-index", "model_id": None,
         "event_id": None, "new_url": "/evaluations/",
         "mechanism": "cloudflare-redirects", "http_status": 301},
    ]
    for model in sorted(models, key=lambda m: (m.get("weight") or 0, m["model_id"])):
        slug = url_slug(model["model_id"])
        mappings.append({
            "old_url": f"/labs/{slug}/", "content_type": "model-page",
            "model_id": model["model_id"], "event_id": None,
            "new_url": f"/evaluations/{slug}/",
            "mechanism": "cloudflare-redirects", "http_status": 301,
        })
    for entry in registry["records"]:
        for url in entry.get("legacy_urls") or []:
            mappings.append({
                "old_url": url, "content_type": "event-url",
                "model_id": entry["model_id"], "event_id": entry["event_id"],
                "new_url": (f"/evaluations/{url_slug(entry['model_id'])}/"
                            f"#{entry['event_id']}"),
                "mechanism": "html-stub-meta-refresh", "http_status": 200,
            })
    # /records/ is the canonical Reports index and remains a normal Zola route.
    for slug in technical_record_slugs():
        mappings.append({
            "old_url": f"/records/{slug}/", "content_type": "technical-record",
            "model_id": None, "event_id": None, "new_url": f"/records/{slug}/",
            "mechanism": "url-preserved", "http_status": 200,
        })
    return {
        "version": 1,
        "generated_by": "scripts/sync_labs.py (model-centric) from data/labs-registry.json",
        "mappings": mappings,
    }


def run(local_exports: Path | None, check_only: bool) -> int:
    registry = load_registry()
    validate_registry(registry)

    exports: dict[str, dict[str, Any]] = {}
    provenance: dict[str, dict[str, Any]] = {}
    blocked: list[str] = []
    for entry in registry["records"]:
        if entry.get("authoring") != "generated" and not entry.get("source"):
            continue
        raw, prov = resolve_source(entry, local_exports)
        export = validate_export(raw, f"record {entry['slug']!r}")
        export_slug = export.get("website_record_slug")
        if export_slug != entry["slug"]:
            fail(
                f"record {entry['slug']!r}: export website_record_slug {export_slug!r} "
                "does not match the registry slug (invalid evidence relationship)"
            )
        ident = export.get("identity")
        if isinstance(ident, dict):
            for key, reg_key in (("model_id", "model_id"), ("profile_id", "profile_id"),
                                 ("event_id", "event_id")):
                if ident.get(key) and ident[key] != entry.get(reg_key):
                    fail(
                        f"record {entry['slug']!r}: export identity {key}={ident.get(key)!r} "
                        f"does not match the registry ({entry.get(reg_key)!r})"
                    )
        if registry["version"] == 3:
            # Legacy export bytes remain immutable. Only the rendered citation topology changes.
            export["canonical_evidence"] = dict(entry["canonical_evidence"], state="PUBLISHED")
        exports[entry["slug"]] = export
        provenance[entry["slug"]] = prov
        if export["canonical_evidence"]["state"] == "PENDING_HUMAN_GATE":
            blocked.append(entry["slug"])

    models_by_id = {m["model_id"]: m for m in registry["models"]}
    entries_by_model: dict[str, list[dict[str, Any]]] = {}
    for entry in registry["records"]:
        entries_by_model.setdefault(entry["model_id"], []).append(entry)
    shared_by_model: dict[str, list[dict[str, Any]]] = {}
    for entry in registry["records"]:
        for mid in entry.get("related_model_ids") or []:
            shared_by_model.setdefault(mid, []).append({
                "entry": entry,
                "note": (entry.get("shared_model_notes") or {}).get(mid),
            })

    changed: list[str] = []
    unchanged: list[str] = []
    outputs: list[Path] = []

    def record_output(path: Path, content: str) -> None:
        if check_only:
            is_changed = not path.is_file() or path.read_text(encoding="utf-8") != content
        else:
            is_changed = write_if_changed(path, content)
            outputs.append(path)
        (changed if is_changed else unchanged).append(str(path))

    page_meta: dict[str, dict[str, Any]] = {}
    profile_map = {p["profile_id"]: p for p in registry.get("profiles", [])}
    for model in registry["models"]:
        mid = model["model_id"]
        entries = entries_by_model.get(mid) or []
        related_pids = {rp for e in entries for rp in (e.get("related_profile_ids") or [])}
        page_meta[mid] = {
            "classification": (current_event(entries, "model-classification",
                                             model.get("current_state")) or {}).get("welp_status"),
            "profile_count": len({e["profile_id"] for e in entries} | related_pids),
            "event_count": len(entries),
            "latest_evidence_date": latest_evidence_date(entries),
        }

    dated_models = [
        model for model in registry["models"]
        if page_meta[model["model_id"]]["latest_evidence_date"] is not None
    ]
    dated_models.sort(key=lambda model: model["display_name"].casefold())
    dated_models.sort(
        key=lambda model: page_meta[model["model_id"]]["latest_evidence_date"],
        reverse=True,
    )
    undated_models = sorted(
        (model for model in registry["models"]
         if page_meta[model["model_id"]]["latest_evidence_date"] is None),
        key=lambda model: model["display_name"].casefold(),
    )
    catalog_models = dated_models + undated_models

    for catalog_weight, model in enumerate(catalog_models, start=1):
        mid = model["model_id"]
        entries = entries_by_model.get(mid) or []
        record_output(BASE / EVALUATIONS_PAGES / f"{url_slug(mid)}.md",
                      render_model_page(model, entries, exports, catalog_weight,
                                        shared_by_model.get(mid), profile_map))

    for entry in registry["records"]:
        for url in entry.get("legacy_urls") or []:
            old_slug = url.rstrip("/").rsplit("/", 1)[-1]
            record_output(BASE / EVALUATIONS_PAGES / f"{old_slug}.md", render_stub(entry, old_slug))

    redirects_content = build_redirects(registry["models"], registry)
    migration_data = build_route_migration(registry["models"], registry)

    models_data = build_models_data(catalog_models, page_meta)
    events_data = build_events_data(registry, exports)
    freshness = {
        "version": 2,
        "generated_by": "scripts/sync_labs.py (model-centric)",
        "source_identities": {
            slug: {k: v for k, v in prov.items() if k != "kind"} | {"kind": prov.get("kind")}
            for slug, prov in provenance.items()
        },
        "latest_represented_campaigns": [
            {"slug": slug, "campaign": exports[slug].get("campaign")}
            for slug in sorted(exports)
        ],
        "pending_public_evidence": list(blocked),
        "models": len(registry["models"]),
        "model_events": len(registry["records"]),
    }

    outputs_list = (
        (GENERATED_MODELS, json.dumps(models_data, indent=2, ensure_ascii=False) + "\n"),
        (GENERATED_EVENTS, json.dumps(events_data, indent=2, ensure_ascii=False) + "\n"),
        (GENERATED_FRESHNESS, json.dumps(freshness, indent=2, ensure_ascii=False) + "\n"),
        (GENERATED_ROUTE_MIGRATION, json.dumps(migration_data, indent=2, ensure_ascii=False) + "\n"),
        (REDIRECTS_FILE, redirects_content),
    )
    for path, serial in outputs_list:
        record_output(BASE / path, serial)

    print("Labs publication sync (model-centric) %s" % ("CHECK" if check_only else "complete"))
    print(f"models:                {len(registry['models'])}")
    print(f"model events:          {len(registry['records'])} "
          f"({sum(1 for e in registry['records'] if e.get('authoring') == 'hand-authored')} hand-authored, "
          f"{len(exports)} generated)")
    print(f"outputs changed:       {len(changed)}" + (f" {sorted(changed)}" if changed else ""))
    print(f"outputs unchanged:     {len(unchanged)}")
    print(f"records blocked:       {len(blocked)} (evidence pending) {sorted(blocked)}")
    if outputs:
        print("outputs:")
        for path in outputs:
            print(f"  {path}")
    return 1 if check_only and changed else 0


def registry_entry_publication_state(registry: dict[str, Any], slug: str) -> str | None:
    for entry in registry["records"]:
        if entry.get("slug") == slug:
            return entry.get("publication_state")
    return None


def selftest() -> int:
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        failures: list[str] = []
        # Display punctuation must not mutate scientific evidence or link identity.
        display_source = (
            "- **Outcome:** PASS — RECORDED\n\n"
            "[scored Agentic M3 — detail](/event—id#anchor—id)\n\n"
            "Scientific evaluation incomplete.\n\n"
            "Scientific evaluation incomplete and not accepted.\n\n"
            "`a—b`\n\n> Original — quotation\n\n"
            "Quoted response: “not recorded tokens — verbatim”.\n\n"
            "```json\n{\"original\": \"A—B\"}\n```\n\n"
            '<a id="anchor—id"></a>\n')
        display_expected = (
            "- **Outcome:** PASS: RECORDED\n\n"
            "[scored Agentic M3: detail](/event—id#anchor—id)\n\n"
            "Scientific evaluation was incomplete when this benchmark was published.\n\n"
            "When this benchmark was published, scientific evaluation was incomplete and had not been accepted.\n\n"
            "`a—b`\n\n> Original — quotation\n\n"
            "Quoted response: “not recorded tokens — verbatim”.\n\n"
            "```json\n{\"original\": \"A—B\"}\n```\n\n"
            '<a id="anchor—id"></a>\n')
        if editorial_presentation(display_source) != display_expected:
            failures.append("editorial presentation changed protected evidence or misrepresented the event date")


        def mk_export(slug: str, campaign: str, *, engine: str, artifact: str, precision: str,
                      classification: str, default: int, guarded: int, disposition: str,
                      summary: str) -> dict[str, Any]:
            return {
                "schema": EXPORT_SCHEMA,
                "campaign": campaign,
                "publication_date": "2026-01-02",
                "disposition": "WEBSITE_READY",
                "model": {"display_name": slug, "producer": "Tester"},
                "artifact": {"tested": artifact, "precision": precision},
                "runtime": {"engine": engine, "version": "v1"},
                "hardware": {"machine": "TestBench", "gpu": "Test GPU 12GB"},
                "welp": {"outcome": "PASS — SELFTEST", "classification": classification},
                "context": {"practical_default_tokens": default, "guarded_tokens": guarded,
                            "native_maximum_tokens": 262144, "envelope_complete": disposition,
                            "native_maximum_disposition": "test"},
                "quality": {"constrained_result": "7/7", "capability_highlights": ["cap"],
                            "key_guardrails": ["guard"], "reliability_summary": "20/20"},
                "localmaxxing": {"status": "NOT_ELIGIBLE", "reason": "selftest"},
                "canonical_evidence": {"state": "PUBLISHED", "url": f"https://example.com/{slug}"},
                "website_record_slug": slug,
                "record_description": summary,
                "public_summary": summary,
            }

        def write_export(exports_dir: Path, slug: str, export: dict[str, Any]) -> dict[str, Any]:
            (exports_dir / slug).mkdir(parents=True, exist_ok=True)
            data = json.dumps(export, indent=2) + "\n"
            (exports_dir / slug / "website-publication.json").write_text(data)
            return {"kind": "local-export", "file": f"{slug}/website-publication.json",
                    "sha256": sha256_bytes(data.encode())}

        exports_dir = root / "exports"

        # model-a: TWO profiles (qwen38-like). hand-authored profile-a1 event;
        # generated full-characterization (p2) + later context-only completion (p2).
        hand_body = "### Hand-authored identity\n\nBounded hand-authored evidence body.\n"
        (root / "data" / "labs-events").mkdir(parents=True)
        (root / "data" / "labs-events" / "initial-evaluation.md").write_text(hand_body)

        base_a2 = mk_export("a2-baseline", "a2-baseline-campaign", engine="llama.cpp",
                            artifact="a2.gguf", precision="Q8",
                            classification="READY_WITH_GUARDRAILS", default=32768, guarded=65536,
                            disposition=False, summary="A2 baseline characterization.")
        ctx_a2 = mk_export("a2-context", "a2-context-campaign", engine="llama.cpp",
                           artifact="a2.gguf", precision="Q8",
                           classification="MODEL-CARD CONTEXT ENVELOPE COMPLETE",
                           default=32768, guarded=98304, disposition=True,
                           summary="A2 context envelope completion.")
        src_a2_base = write_export(exports_dir, "a2-baseline", base_a2)
        src_a2_ctx = write_export(exports_dir, "a2-context", ctx_a2)

        # model-b: single profile, two generated events, record_date preserved (qwen35-like)
        base_b = mk_export("b1-baseline", "b1-baseline-campaign", engine="llama.cpp",
                           artifact="b1.gguf", precision="BF16",
                           classification="READY_WITH_GUARDRAILS", default=32768, guarded=65536,
                           disposition=False, summary="B1 baseline characterization.")
        ctx_b = mk_export("b1-context", "b1-context-campaign", engine="llama.cpp",
                          artifact="b1.gguf", precision="BF16",
                          classification="MODEL-CARD CONTEXT ENVELOPE COMPLETE",
                          default=32768, guarded=98304, disposition=True,
                          summary="B1 context envelope completion.")
        src_b_base = write_export(exports_dir, "b1-baseline", base_b)
        # the qwen35-style public record was updated in place: the record keeps
        # its original slug while consuming the completion export
        ctx_b["website_record_slug"] = "b1"
        src_b_ctx = write_export(exports_dir, "b1-context", ctx_b)

        registry = {
            "version": 2,
            "models": [
                {"model_id": "model-a", "display_name": "Model A", "vendor": "V", "weight": 1},
                {"model_id": "model-b", "display_name": "Model B", "vendor": "V", "weight": 2},
            ],
            "records": [
                {"slug": "a1", "event_id": "initial-evaluation-2026-01-01", "event_type": "initial-evaluation",
                 "event_date": "2026-01-01", "record_date": "2026-01-01", "model_id": "model-a",
                 "profile_id": "model-a-p1", "profile_name": "P1 legacy", "profile_status": "historical",
                 "profile_repo": "WumboLabs/eval-model-a-p1", "event_kicker": "Initial Evaluation",
                 "event_title": "Initial evaluation", "welp_status": "COMPLETED_DEEP_EVALUATION",
                 "evidence_maturity": "FULL_EVALUATION",
                 "evidence_scope": ["model-classification", "reliability", "capabilities", "context", "performance"],
                 "authoring": "hand-authored", "event_body": "labs-events/initial-evaluation.md",
                 "publication_state": "published",
                 "canonical_evidence": {"state": "published", "url": "https://example.com/a1"}},
                {"slug": "a2-baseline", "event_id": "profile-canonical-promotion-2026-01-02",
                 "event_type": "profile-canonical-promotion", "event_date": "2026-01-02",
                 "record_date": "2026-01-02", "model_id": "model-a", "profile_id": "model-a-p2",
                 "profile_name": "P2 current", "profile_status": "current",
                 "profile_repo": "WumboLabs/eval-model-a-p2", "event_kicker": "Profile promotion",
                 "event_title": "Profile promotion", "welp_status": "CURRENT_CANONICAL_PROFILE",
                 "evidence_maturity": "CURRENT_WELP",
                 "evidence_scope": ["serving-profile", "performance", "localmaxxing"],
                 "authoring": "generated", "source": src_a2_base, "publication_state": "published",
                 "canonical_evidence": {"state": "published", "url": "https://example.com/a2-baseline"}},
                {"slug": "a2-context", "event_id": "context-envelope-completion-2026-01-03",
                 "event_type": "context-envelope-completion", "event_date": "2026-01-03",
                 "record_date": "2026-01-03", "model_id": "model-a", "profile_id": "model-a-p2",
                 "profile_name": "P2 current", "profile_status": "current",
                 "profile_repo": "WumboLabs/eval-model-a-p2", "event_kicker": "Context Envelope",
                 "event_title": "Context envelope completion", "welp_status": "GUARDED",
                 "evidence_maturity": "CONTEXT_COMPLETION",
                 "evidence_scope": ["context"],
                 "authoring": "generated", "source": src_a2_ctx, "publication_state": "published",
                 "canonical_evidence": {"state": "published", "url": "https://example.com/a2-context"},
                 "legacy_urls": ["/labs/a2-context/"]},
                {"slug": "b1", "event_id": "context-envelope-completion-2026-01-02-b1",
                 "event_type": "context-envelope-completion", "event_date": "2026-01-02",
                 "record_date": "2026-01-01", "model_id": "model-b", "profile_id": "model-b-p1",
                 "profile_name": "B profile", "profile_status": "current",
                 "profile_repo": "WumboLabs/eval-model-b", "event_kicker": "Context Envelope",
                 "event_title": "Context envelope completion", "welp_status": "READY_WITH_GUARDRAILS",
                 "evidence_maturity": "CONTEXT_COMPLETION",
                 "evidence_scope": ["context"],
                 "authoring": "generated", "source": src_b_ctx, "publication_state": "published",
                 "canonical_evidence": {"state": "published", "url": "https://example.com/b1"}},
            ],
        }

        # technical-record exclusion fixture: an entry without a declared model must be rejected
        def run_and_expect_failure(label: str, mutate) -> None:
            bad = json.loads(json.dumps(registry))
            mutate(bad)
            REGISTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
            REGISTRY_PATH.write_text(json.dumps(bad, indent=2) + "\n")
            try:
                run(root / "exports", check_only=False)
                failures.append(f"selftest: {label} not rejected")
            except SystemExit as exc:
                if exc.code != 1:
                    failures.append(f"selftest: {label} exit {exc.code}")
            REGISTRY_PATH.write_text(json.dumps(registry, indent=2) + "\n")

        global REGISTRY_PATH, GENERATED_MODELS, GENERATED_EVENTS, GENERATED_FRESHNESS, EVALUATIONS_PAGES, BASE
        global GENERATED_ROUTE_MIGRATION, REDIRECTS_FILE
        orig = (REGISTRY_PATH, GENERATED_MODELS, GENERATED_EVENTS, GENERATED_FRESHNESS,
                EVALUATIONS_PAGES, GENERATED_ROUTE_MIGRATION, REDIRECTS_FILE, BASE)
        BASE = root
        REGISTRY_PATH = root / "data" / "labs-registry.json"
        GENERATED_MODELS = root / "data" / "generated" / "labs-models.json"
        GENERATED_EVENTS = root / "data" / "generated" / "labs-events.json"
        GENERATED_FRESHNESS = root / "data" / "generated" / "labs-freshness.json"
        GENERATED_ROUTE_MIGRATION = root / "data" / "generated" / "route-migration.json"
        EVALUATIONS_PAGES = root / "content" / "evaluations"
        REDIRECTS_FILE = root / "static" / "_redirects"
        (root / "content" / "evaluations").mkdir(parents=True)
        (root / "content" / "records").mkdir(parents=True)
        (root / "static").mkdir(parents=True)
        REGISTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
        REGISTRY_PATH.write_text(json.dumps(registry, indent=2) + "\n")

        # 1. valid sync: one Evaluation page per model, profiles grouped, events inlined
        run(root / "exports", check_only=False)
        page_a = root / "content" / "evaluations" / "model-a.md"
        page_b = root / "content" / "evaluations" / "model-b.md"
        generated_pages = sorted(p.name for p in (root / "content" / "evaluations").glob("*.md"))
        if not page_a.is_file() or not page_b.is_file():
            failures.append("selftest: model pages missing")
        if generated_pages != ["a2-context.md", "model-a.md", "model-b.md"]:
            failures.append(f"selftest: unexpected evaluations outputs {generated_pages} "
                            "(must be exactly one page per model + legacy stubs)")
        a_text = page_a.read_text() if page_a.is_file() else ""
        a_front = a_text.split("+++")[1] if a_text.startswith("+++") else ""
        if "model-a-p1" not in a_text or "model-a-p2" not in a_text:
            failures.append("selftest: multi-profile grouping missing on model page")
        for anchor in ("initial-evaluation-2026-01-01", "profile-canonical-promotion-2026-01-02",
                       "context-envelope-completion-2026-01-03"):
            if f'<article class="evaluation-event" id="{anchor}">' not in a_text:
                failures.append(f"selftest: event anchor {anchor} missing on model page")
        if "/labs/" in a_text:
            failures.append("selftest: canonical model page must not link legacy /labs/ URLs")
        if "\npath = " in a_front:
            failures.append("selftest: canonical model page must live at its /evaluations/ route")

        # Published names stay in a single raw HTML block; unmeasured samples
        # must not become points (including an unavailable latest observation).
        chart_source = 'Fixture <template data-review="quoted"> & notes\n\n[not a link](https://example.invalid)'
        timing_fixture = {"performance_observations": [
            {"unit_id": chart_source, "timings": {"ttft_seconds": .125}},
            {"unit_id": chart_source, "timings": {"ttft_seconds": None}},
            {"unit_id": chart_source, "timings": {"ttft_seconds": float("inf")}},
            {"unit_id": "perf-short", "timings": {}},
        ]}
        chart, unavailable = labs_findings_render.observed_performance(timing_fixture)
        chart_html = "\n".join(chart).strip()
        missing_html = "\n".join(unavailable)
        if ('<template ' in chart_html or "\n\n" in chart_html
                or '&lt;template data-review=&quot;quoted&quot;&gt; &amp; notes' not in chart_html
                or chart_html.count('style="--plot-x:') != 1 or "0.125 s" not in chart_html
                or 'Short workload: no chartable timing for 1 recorded observation.' not in missing_html
                or 'no chartable timing for 2 recorded observations.' not in missing_html
                or '<a ' in chart_html + missing_html or '<template ' in missing_html):
            failures.append("selftest: chart text was not inert or missing measurements became observations")

        # 2. current-state precedence: classification from the full-characterization
        #    hand-authored event; context from the later context-only completion.
        if "- **Model classification: COMPLETED_DEEP_EVALUATION**" not in a_text:
            failures.append("selftest: classification must come from the classification-scope event")
        if "98,304 default" in a_text or "32,768 default / 98,304 guarded" not in a_text:
            failures.append("selftest: practical context must come from the context-scope event")

        # Explicit central attribution beats recency, including legacy events
        # whose scope omitted serving-profile and a newer benchmark-only profile.
        prior = {"event_id": "accepted-serving", "profile_id": "qualified-profile",
                 "event_date": "2026-01-01", "slug": "accepted-serving",
                 "evidence_scope": ["context", "model-classification"]}
        benchmark = {"event_id": "broken-game", "profile_id": "game-only-profile",
                     "event_date": "2026-01-02", "slug": "broken-game",
                     "evidence_scope": ["specialized", "context"]}
        state = {"serving-profile": "accepted-serving", "context": "accepted-serving",
                 "recommended_profile_id": "qualified-profile"}
        if recommended_profile([prior, benchmark], state) != prior:
            failures.append("selftest: a benchmark-only profile replaced the central recommendation")
        if current_event([prior, benchmark], "context", state) != prior:
            failures.append("selftest: recency replaced the explicit central context attribution")
        if recommended_profile([prior, benchmark], dict(state, recommended_profile_id=None)) is not None:
            failures.append("selftest: missing central recommendation invented a fallback")

        # Render the catalog fields and tested configurations together.
        def configurations(page):
            return page.split("## Tested configurations", 1)[1].split("## Technical evidence", 1)[0]
        old, latest_profile = registry["records"][:2]
        old_pid, latest_pid = old["profile_id"], latest_profile["profile_id"]
        pending = dict(old, slug="pending", event_id="pending-event",
                       profile_id="pending-profile", event_date="2026-01-04",
                       publication_state="evidence-pending-human-gate")
        profile_exports = {
            old["slug"]: {"artifact": {"format": "safetensors", "precision": "FP8 (E4M3)"}},
            latest_profile["slug"]: base_a2,
            pending["slug"]: {"artifact": {"precision": "must-not-publish"}},
        }
        model = registry["models"][0]
        def catalog_page(events, explicit_id=None, exports=profile_exports):
            return render_model_page(dict(model, current_state={"recommended_profile_id": explicit_id}),
                                     events, exports, catalog_weight=1)

        many = [old, pending, latest_profile]
        tested_page = catalog_page(many)
        recommended_page = catalog_page(many, explicit_id=old_pid)
        only_page = catalog_page([latest_profile])
        registry_label_page = render_model_page(
            dict(model, current_state={"recommended_profile_id": None}), [old], {}, 1,
            profiles={old_pid: {"artifact": "publisher/legacy-artifact QAD Q4_0"}})
        unknown_page = catalog_page([latest_profile], exports={
            latest_profile["slug"]: {"artifact": {"tested": "model-a", "format": "UNKNOWN",
                                                 "precision": "Not recorded"}},
        })
        tested_front = tested_page.split("+++")[1]
        recommended_front = recommended_page.split("+++")[1]
        if (f'catalog_profile_id = "{latest_pid}"' not in tested_front
                or 'catalog_artifact = "Q8"' not in tested_front
                or "catalog_profile_recommended" in tested_front
                or "must-not-publish" in tested_front
                or 'catalog_artifact = "Q8"' not in only_page.split("+++")[1]):
            failures.append("selftest: use the latest published tested artifact without inventing a recommendation")
        if (f'catalog_profile_id = "{old_pid}"' not in recommended_front
                or 'catalog_artifact = "safetensors · FP8 (E4M3)"' not in recommended_front
                or "catalog_profile_recommended = true" not in recommended_front
                or "safetensors · FP8 (E4M3)" not in configurations(recommended_page)
                or "<small>Q8 ·" not in configurations(recommended_page)):
            failures.append("selftest: explicit recommendation must use its own artifact and keep the alternate visible")
        if ('catalog_artifact = "publisher/legacy-artifact QAD Q4_0"' not in registry_label_page
                or "catalog_artifact" in unknown_page.split("+++")[1]
                or "<small>Artifact not recorded ·" not in configurations(unknown_page)):
            failures.append("selftest: legacy artifact labels and genuine missing-data fallback")

        # 3. redirect stub content: served at the legacy /labs/ URL, targets the
        #    /evaluations/ model page + event anchor
        stub = root / "content" / "evaluations" / "a2-context.md"
        if stub.is_file():
            s = stub.read_text()
            if 'redirect_to = "/evaluations/model-a/#context-envelope-completion-2026-01-03"' not in s:
                failures.append("selftest: legacy URL stub does not target Evaluation page + anchor")
            if 'path = "/labs/a2-context/"' not in s:
                failures.append("selftest: legacy stub must keep serving at its /labs/ URL")
        else:
            failures.append("selftest: legacy URL stub missing")

        # 4. events dataset: chronology + model context + report merge field
        events = json.loads(GENERATED_EVENTS.read_text())["events"]
        if len(events) != 4:
            failures.append("selftest: events dataset must contain every model event exactly once")
        if [e["date"] for e in sorted(events, key=lambda x: x["date"])] != \
           ["2026-01-01", "2026-01-01", "2026-01-02", "2026-01-03"]:
            failures.append("selftest: record_date chronology not preserved")
        b_events = [e for e in events if e["model_id"] == "model-b"]
        if len(b_events) != 1 or b_events[0]["headline"] != "B1 context envelope completion.":
            failures.append("selftest: qwen35-style in-place record must stay one event row")
        if any(not e["model_url"].startswith("/evaluations/") for e in events):
            failures.append("selftest: events dataset model_url must be the /evaluations/ page")

        # 5. generated _redirects: Labs section root + model pages 301; event-style
        # URLs stay HTML stubs (not listed)
        redirects = (root / "static" / "_redirects").read_text()
        for required in ("/labs/ /evaluations/ 301",
                         "/labs/model-a/ /evaluations/model-a/ 301",
                         "/labs/model-b/ /evaluations/model-b/ 301"):
            if required not in redirects:
                failures.append(f"selftest: _redirects missing {required!r}")
        if any(line.startswith("/records/ ") for line in redirects.splitlines()):
            failures.append("selftest: /records/ must remain the Reports index")
        if "/labs/a2-context/ " in redirects:
            failures.append("selftest: event-style legacy URL must stay an HTML stub, not _redirects")

        # 6. route migration map covers migrated and preserved routes
        migration = json.loads((root / "data" / "generated" / "route-migration.json").read_text())
        by_old = {m["old_url"]: m for m in migration["mappings"]}
        if by_old.get("/labs/model-a/", {}).get("new_url") != "/evaluations/model-a/":
            failures.append("selftest: route map missing model-page migration")
        event_map = by_old.get("/labs/a2-context/", {})
        if event_map.get("event_id") != "context-envelope-completion-2026-01-03" or \
           event_map.get("new_url") != "/evaluations/model-a/#context-envelope-completion-2026-01-03":
            failures.append("selftest: route map missing event-URL mapping")
        if "/records/" in by_old:
            failures.append("selftest: /records/ must not be a migration source")

        # 7. idempotence: second run is a no-op
        before = {p: p.read_text() for p in (root / "content" / "evaluations").glob("*.md")}
        before_data = {p: p.read_text() for p in (root / "data" / "generated").glob("*.json")}
        before_data[root / "static" / "_redirects"] = \
            (root / "static" / "_redirects").read_text()
        run(root / "exports", check_only=False)
        after = {p: p.read_text() for p in (root / "content" / "evaluations").glob("*.md")}
        after_data = {p: p.read_text() for p in (root / "data" / "generated").glob("*.json")}
        after_data[root / "static" / "_redirects"] = (root / "static" / "_redirects").read_text()
        if before != after or before_data != after_data:
            failures.append("selftest: second sync is not a no-op")

        # 8. --check passes on a synced tree
        if run(root / "exports", check_only=True) != 0:
            failures.append("selftest: --check failed on a synced tree")

        # 9. duplicate event_id rejected
        run_and_expect_failure("duplicate event_id", lambda r: r["records"].append(
            dict(r["records"][3], slug="b1-dup", event_id="initial-evaluation-2026-01-01")))
        # 10. duplicate model_id rejected
        run_and_expect_failure("duplicate model_id", lambda r: r["models"].append(dict(r["models"][0])))
        # 11. a scientific profile cannot silently move between models
        run_and_expect_failure("profile/model collision", lambda r: r["records"][3].update(
            profile_id="model-a-p1"))
        # 12. entry without declared model (technical record) rejected
        run_and_expect_failure("technical record without model", lambda r: r["records"].append(
            {"slug": "tech-note", "event_id": "tech-event-2026-01-01", "event_type": "initial-evaluation",
             "event_date": "2026-01-01", "record_date": "2026-01-01", "model_id": None,
             "profile_id": "tech-p", "profile_repo": "WumboLabs/eval-tech", "authoring": "hand-authored",
             "event_body": "labs-events/initial-evaluation.md", "publication_state": "published",
             "evidence_maturity": "BENCHMARK_ONLY", "evidence_scope": ["performance"]}))
        # 13. unknown model_id rejected
        run_and_expect_failure("unknown model_id", lambda r: r["records"][0].update(model_id="model-z"))
        # 14. duplicate legacy URL rejected
        run_and_expect_failure("duplicate legacy URL", lambda r: r["records"][0].update(
            legacy_urls=["/labs/a2-context/"]))
        # 15. legacy URL colliding with a model page rejected
        run_and_expect_failure("legacy/model URL collision", lambda r: r["records"][0].update(
            legacy_urls=["/labs/model-b/"]))
        # 16. export-bytes mutation without updating the pin rejected
        def export_mutation_case(label: str, mutate_export) -> None:
            mutated = json.loads(json.dumps(ctx_a2))
            mutate_export(mutated)
            data = json.dumps(mutated, indent=2) + "\n"
            (exports_dir / "a2-context" / "website-publication.json").write_text(data)
            bad = json.loads(json.dumps(registry))
            bad["records"][2]["source"]["sha256"] = sha256_bytes(data.encode())
            REGISTRY_PATH.write_text(json.dumps(bad, indent=2) + "\n")
            try:
                run(root / "exports", check_only=False)
                failures.append(f"selftest: {label} not rejected")
            except SystemExit as exc:
                if exc.code != 1:
                    failures.append(f"selftest: {label} exit {exc.code}")
            REGISTRY_PATH.write_text(json.dumps(registry, indent=2) + "\n")
            (exports_dir / "a2-context" / "website-publication.json").write_text(
                json.dumps(ctx_a2, indent=2) + "\n")

        bad = json.loads(json.dumps(registry))
        bad["records"][2]["source"]["sha256"] = "0" * 64
        REGISTRY_PATH.write_text(json.dumps(bad, indent=2) + "\n")
        try:
            run(root / "exports", check_only=False)
            failures.append("selftest: hash mismatch not rejected")
        except SystemExit as exc:
            if exc.code != 1:
                failures.append(f"selftest: hash mismatch exit {exc.code}")
        REGISTRY_PATH.write_text(json.dumps(registry, indent=2) + "\n")
        # 17. export slug mismatch rejected
        export_mutation_case("slug mismatch", lambda e: e.update(website_record_slug="other"))
        # 18. pending export claiming a URL rejected
        export_mutation_case(
            "pending-with-URL",
            lambda e: e.update(canonical_evidence={"state": "PENDING_HUMAN_GATE",
                                                   "url": "https://example.com/x"}))
        # 19. export identity conflicting with the registry rejected
        export_mutation_case(
            "conflicting export identity",
            lambda e: e.update(identity={"model_id": "model-zzz", "profile_id": "model-a-p2",
                                         "event_id": "context-envelope-completion-2026-01-03",
                                         "event_type": "context-envelope-completion"}))
        # 20. hand-authored body must stay present; matching export identity accepted
        (root / "data" / "labs-events" / "initial-evaluation.md").write_text(hand_body)
        ok_export = json.loads(json.dumps(ctx_a2))
        ok_export["identity"] = {"model_id": "model-a", "profile_id": "model-a-p2",
                                 "event_id": "context-envelope-completion-2026-01-03",
                                 "event_type": "context-envelope-completion"}
        ok_data = json.dumps(ok_export, indent=2) + "\n"
        (exports_dir / "a2-context" / "website-publication.json").write_text(ok_data)
        ok_registry = json.loads(json.dumps(registry))
        ok_registry["records"][2]["source"]["sha256"] = sha256_bytes(ok_data.encode())
        REGISTRY_PATH.write_text(json.dumps(ok_registry, indent=2) + "\n")
        if run(root / "exports", check_only=False) != 0:
            failures.append("selftest: matching export identity not accepted")
        REGISTRY_PATH.write_text(json.dumps(registry, indent=2) + "\n")
        (exports_dir / "a2-context" / "website-publication.json").write_text(
            json.dumps(ctx_a2, indent=2) + "\n")

        # Narrative presentation must not bypass attached structured evidence.
        hybrid_export = json.loads(json.dumps(ctx_a2))
        hybrid_export["runtime"]["engine"] = "hybrid-runtime"
        hybrid_export["welp_sections"] = [
            {"section": "baseline", "manifest_sha256": "a" * 64}]
        hybrid_export["scientific_acceptance"] = {
            "schema": "welp-scientific-acceptance/1", "decision": "HUMAN_ACCEPTED",
            "campaign_id": hybrid_export["campaign"],
            "section_manifests": {"baseline": "a" * 64},
            "review_source_sha256": "b" * 64}
        hybrid_registry = json.loads(json.dumps(registry))
        hybrid_entry = hybrid_registry["records"][2]
        hybrid_entry["authoring"] = "hand-authored"
        hybrid_entry["event_body"] = "labs-events/initial-evaluation.md"
        hybrid_entry["source"] = write_export(exports_dir, "a2-context", hybrid_export)
        REGISTRY_PATH.write_text(json.dumps(hybrid_registry, indent=2) + "\n")
        if run(root / "exports", check_only=False) != 0:
            failures.append("selftest: narrative attached export not accepted")
        if "- Runtime (as recorded): hybrid-runtime v1." not in (EVALUATIONS_PAGES / "model-a.md").read_text():
            failures.append("selftest: narrative attached deployment identity missing")
        hybrid_export["scientific_acceptance"]["decision"] = "PENDING_HUMAN_REVIEW"
        hybrid_entry["source"] = write_export(exports_dir, "a2-context", hybrid_export)
        REGISTRY_PATH.write_text(json.dumps(hybrid_registry, indent=2) + "\n")
        try:
            run(root / "exports", check_only=False)
            failures.append("selftest: narrative export bypassed human acceptance")
        except SystemExit as exc:
            if exc.code != 1:
                failures.append(f"selftest: narrative acceptance exit {exc.code}")
        REGISTRY_PATH.write_text(json.dumps(registry, indent=2) + "\n")
        (exports_dir / "a2-context" / "website-publication.json").write_text(
            json.dumps(ctx_a2, indent=2) + "\n")

        # Exercise the current v3 pipeline: a new pinned event plus a narrative
        # predecessor on the same model. No live registry or evaluation is used.
        from evaluations_source import project

        event = "fixture-measured-2026-01-04"
        profile = "model-a-measured"
        evidence_commit, registry_commit = "c" * 40, "d" * 40
        event_path = f"models/model-a/events/{event}"
        export_path = f"{event_path}/website-publication.json"
        old_id = registry["records"][0]["event_id"]
        old_report = f"models/model-a/events/{old_id}/REPORT.md"

        def citation(path):
            return {"state": "published", "repo": "WumboLabs/evaluations",
                    "commit": evidence_commit, "path": path}

        measured = mk_export(event, event, engine="fixture-runtime", artifact="fixture.gguf",
                             precision="Q4_K_M", classification="NOT_ASSIGNED", default=None,
                             guarded=None, disposition=False, summary="Fixture measured event.")
        measured["identity"] = {"model_id": "model-a", "profile_id": profile, "event_id": event}
        measured["runtime"]["version"] = "b1234"
        measured["runtime"]["backend"] = "Vulkan"
        measured["profile_conditions"] = [
            {"profile_id": profile, "context_capacity": 4096, "reasoning": {"arm": "OFF"}},
        ]
        measured["welp_sections"] = [{
            "section": "baseline", "methodology": "model-baseline/2",
            "profile_id": profile, "manifest_sha256": "a" * 64,
            "units": [{"unit_id": "code-check", "outcome": "PASS", "scoring": "SCORED_PASS"},
                      {"unit_id": "reasoning-check", "outcome": "FAIL", "scoring": "SCORED_FAIL"},
                      {"unit_id": "perf-short", "outcome": "PASS", "scoring": "SCORED_PASS"}],
            "coverage": {"categories": {
                "coding": {"pass": 1, "fail": 0, "scored": 1, "measured": 1},
                "reasoning": {"pass": 0, "fail": 1, "scored": 1, "measured": 1},
                "performance": {"pass": 0, "fail": 0, "scored": 0, "measured": 1},
            }},
            "performance_observations": [{"unit_id": "perf-short", "timings": {
                "usage": {"prompt_tokens": 512}, "cache_state": {"cache_n": 0},
                "streaming": True, "ttft_seconds": 0.4375,
                "tokens_per_second": {"generation": 42.25},
                "native_timings": {"predicted_per_second": 42.25, "prompt_n": 512, "prompt_per_second": 800},
            }}],
        }]
        measured["scientific_acceptance"] = dict(hybrid_export["scientific_acceptance"],
                                                 campaign_id=event, decision="HUMAN_ACCEPTED")
        raw = json.dumps(measured).encode()
        supplement = ("# Fixture report\n\n## Model/Core — capability outcomes\n\n"
                      "Two capability identities.\n\n"
                      "## Practical Context — measured prompt geometry\n\n"
                      "| Unit | Rendered tokens |\n|---|---:|\n| probe | 512 |\n\n"
                      "## Advanced Long Context — outcomes\n\n"
                      "- `advanced-lc-retrieval-01`: PASS (9,216 rendered prompt tokens).\n\n"
                      "- `advanced-lc-retention-01`: TECHNICAL_INFEASIBLE / NOT_RUN (17,881 required tokens).\n\n"
                      "## Deployment-specific limitations\n\n"
                      "The client deadline does not bound native processing.\n")
        old = dict(registry["records"][0], canonical_evidence=citation(old_report),
                   body_source={"commit": evidence_commit, "path": old_report,
                                "sha256": sha256_bytes(hand_body.encode())})
        new = dict(registry["records"][1], slug=event, event_id=event,
                   event_type="welp-recharacterization", event_date="2026-01-04", record_date="2026-01-04",
                   event_title="Fixture measured event", profile_id=profile, profile_name="Fixture measured profile",
                   evidence_scope=["capabilities", "performance"], canonical_evidence=citation(f"{event_path}/REPORT.md"),
                   source={"commit": evidence_commit, "path": export_path, "sha256": sha256_bytes(raw)},
                   body_source={"commit": evidence_commit, "path": f"{event_path}/REPORT.md",
                                "sha256": sha256_bytes(supplement.encode())})
        central = {
            "schema": "wumbolabs-evaluations/1",
            "models": [dict(registry["models"][0], current_state={"capabilities": event, "recommended_profile_id": None})],
            "profiles": [{"profile_id": pid, "model_id": "model-a",
                          "profile_path": f"models/model-a/profiles/{pid}"} for pid in (old["profile_id"], profile)],
            "records": [old, new], "shared_events": [], "legacy_sources": [],
            "website_event_order": [old_id, event],
        }
        outputs = project(central, {"repo": "WumboLabs/evaluations", "commit": registry_commit},
                          {(evidence_commit, export_path): raw, (evidence_commit, old_report): hand_body.encode(),
                           (evidence_commit, f"{event_path}/REPORT.md"): supplement.encode()})
        for rel, content in outputs.items():
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
        run(None, check_only=False)
        rendered = page_a.read_text()
        for finding in (
                f'id="{event}"', '2 scored capability checks · 1 PASS · 1 FAIL',
                'Performance: 1 of 1 workload measured (not scored).', 'lab-capability',
                '42.25 tok/s · n=1', '0.4375 s · n=1', '800 tok/s · n=1', '512 input tokens',
                'No prompt reuse recorded', 'fixture-runtime b1234 (Vulkan)',
                '4,096-token configured capacity', f'`{profile}`', f'{evidence_commit}/{event_path}/REPORT.md',
                'Bounded hand-authored evidence body.', 'Two capability identities.',
                "`advanced-lc-retrieval-01`: PASS (9,216 rendered prompt tokens).",
                "`advanced-lc-retention-01`: TECHNICAL_INFEASIBLE / NOT_RUN (17,881 required tokens).",
                '| probe | 512 |', 'The client deadline does not bound native processing.'):
            if finding not in rendered:
                failures.append(f"selftest: new v3 event missing {finding!r}")
        event_markup = rendered.split(f'<article class="evaluation-event" id="{event}">', 1)[1].split(
            "</article>", 1)[0]
        if event_markup.index("The client deadline does not bound native processing.") > event_markup.index(
                '<details class="evaluation-event-data">'):
            failures.append("selftest: generated report deployment limitation hidden in results")
        if ('class="lab-context-chart"' in rendered or " · Recommended" in rendered
                or run(None, check_only=True) != 0):
            failures.append("selftest: new v3 event invented findings or generated non-deterministically")

        REGISTRY_PATH, GENERATED_MODELS, GENERATED_EVENTS, GENERATED_FRESHNESS, \
            EVALUATIONS_PAGES, GENERATED_ROUTE_MIGRATION, REDIRECTS_FILE, BASE = orig

        if failures:
            print(json.dumps({"pass": False, "failures": failures}, indent=2))
            return 1
        print(json.dumps({"pass": True, "checks": [
            "one Evaluation page per model at /evaluations/; legacy event stubs served from /labs/ URLs",
            "generated _redirects (section roots + model pages) and route-migration map",
            "multi-profile/multi-event aggregation with anchors",
            "per-surface current-state precedence (classification vs context)",
            "explicit central recommendations/context cannot be replaced by newer specialized events",
            "catalog tested artifacts use published evidence, preserve explicit recommendations, and match model configurations",
            "legacy URL stub targets model page + event anchor",
            "events dataset preserves record_date chronology",
            "second sync is a no-op; --check passes",
            "duplicate event_id rejected",
            "duplicate model_id rejected",
            "profile_id/model collision rejected",
            "technical record without declared model rejected",
            "unknown model_id rejected",
            "duplicate legacy URL rejected",
            "legacy URL colliding with model page rejected",
            "hash mismatch rejected",
            "slug mismatch rejected",
            "pending export with URL rejected",
            "conflicting export identity rejected; matching identity accepted",
            "narrative attached structured evidence retains deployment identity and enforces scientific acceptance",
            "a newly projected central event automatically generates attributed findings, charts and configuration",
            "generated events preserve marked report geometry and visible deployment limitations",
        ]}, indent=2))
        return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic WumboLabs Labs publication sync (model-centric)")
    parser.add_argument("--local-exports", type=Path, default=None,
                        help="directory that registry source.file entries resolve against")
    parser.add_argument("--check", action="store_true", help="verify only; write nothing")
    args = parser.parse_args()
    from evaluations_source import synchronize
    try:
        synchronize(BASE, args.check)
    except (ValueError, OSError) as exc:
        fail(str(exc))
    return run(args.local_exports, args.check)


if __name__ == "__main__":
    argv = sys.argv[1:]
    if argv and argv[0] == "selftest":
        raise SystemExit(selftest())
    raise SystemExit(main())

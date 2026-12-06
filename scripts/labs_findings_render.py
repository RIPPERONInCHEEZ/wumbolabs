#!/usr/bin/env python3
"""Render the model-page reading view without changing its scientific records.

The event browser retains original fragment IDs and a visible immutable report
link. Exact event, profile, task and narrative evidence stays in native details.
Scored counts, recorded inventory, measurements and context are kept separate.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from html import escape
from typing import Any

from labs_charts import (
    capability_chart, chart_text, context_charts, measurement, occupied_timings, repeat_charts,
)

_RUNTIME_TAG_RE = re.compile(r"tag ([A-Za-z0-9][A-Za-z0-9._+-]*)")
_RUNTIME_BUILD_RE = re.compile(r"\b(b[0-9]+)\b")
# Neutral hardware shortening: one mechanical rule set for every vendor string.
# Prefer a parenthesised GPU segment over the machine name, cut recorded lane
# suffixes, strip vendor prefixes and standalone memory sizes.
_GPU_PAREN_RE = re.compile(r"\(([^)]+)\)")
_GPU_LANE_SPLIT_RE = re.compile(r"\s*/\s*")
_GPU_VENDOR_RE = re.compile(
    r"^(?:NVIDIA\s+GeForce|AMD\s+Radeon|NVIDIA|AMD|Intel\s+Arc|Intel|Apple)\s+",
    re.IGNORECASE,
)
_GPU_MEMORY_RE = re.compile(r"\s+\d+\s*GB\b", re.IGNORECASE)
_RECORDED_GPU_RE = re.compile(r"\b(?:RTX 5070|RTX 2060 SUPER|AI PRO R9700)\b")
# Section-count highlight lines ("helicopterbench: 1 recorded identities")
# are superseded by the derived section summaries; matched mechanically.
_COUNT_HIGHLIGHT_RE = re.compile(r"^[A-Za-z0-9-]+: [0-9]+ recorded identit(y|ies)$")
_NARRATIVE_HEADING_RE = re.compile(r"^(#{1,6})(\s+\S.*?)(\s+#+\s*)?$")
_NARRATIVE_FENCE_PREFIXES = ("```", "~~~")


# ---------------------------------------------------------------------------
# mechanical, source-derived identity helpers
# ---------------------------------------------------------------------------

def _precision_short(precision: Any) -> str:
    """``Q6_K (official publisher GGUF)`` -> ``Q6_K``; verbatim when no suffix."""
    if isinstance(precision, str) and precision.strip().casefold() not in {
        "", "unknown", "not recorded", "not available", "n/a"
    }:
        return precision.split(" (", 1)[0].strip() or precision
    return ""


def _published_artifact(events, exports, profile, profile_id):
    """Use only this profile's published exports, then its registry metadata."""
    def recorded(value):
        if not isinstance(value, str) or value.strip().casefold() in {
            "", "unknown", "not recorded", "not available", "n/a", "—"
        }:
            return ""
        return value.strip()

    artifact_format = ""
    tested = ""
    for event in events:
        if event["profile_id"] != profile_id or event["publication_state"] != "published":
            continue
        artifact = (exports.get(event["slug"]) or {}).get("artifact") or {}
        fmt = recorded(artifact.get("format"))
        precision = recorded(artifact.get("precision"))
        if precision:
            return " · ".join(filter(None, (fmt, precision.split(";", 1)[0])))
        artifact_format = artifact_format or fmt
        identity = recorded(artifact.get("tested"))
        if identity.casefold() != event["model_id"].casefold():
            tested = tested or identity
    precision = recorded(profile.get("artifact_precision"))
    if precision:
        return " · ".join(filter(None, (artifact_format, precision.split(";", 1)[0])))
    descriptor = recorded(profile.get("artifact")) or tested
    if descriptor:
        return descriptor.split(" :: ", 1)[0].split(";", 1)[0]
    return f"{artifact_format} · precision not recorded" if artifact_format else ""


def _runtime_short(engine: Any, version: Any) -> str:
    """``llama.cpp (upstream)`` + ``... (tag b10999, ...)`` -> ``llama.cpp b10999``."""
    eng = ((engine or "").replace(" (upstream)", "").strip()) if isinstance(engine, str) else ""
    if isinstance(version, str) and version:
        m = _RUNTIME_TAG_RE.search(version) or _RUNTIME_BUILD_RE.search(version)
        if m:
            return f"{eng} {m.group(1)}".strip()
    return eng

def _runtime_values(runtime: dict[str, Any],
                    profile: dict[str, Any] | None = None) -> tuple[Any, Any]:
    """Read both frozen export schemas before falling back to profile metadata."""
    profile = profile or {}
    return (
        runtime.get("engine") or runtime.get("name") or profile.get("runtime_family"),
        runtime.get("version") or runtime.get("tag") or runtime.get("commit")
        or profile.get("runtime_version"),
    )


def _gpu_short(text: Any) -> str:
    """Neutral GPU shortening applied identically to every vendor string.

    ``WumboJetsII (NVIDIA GeForce RTX 5070 12GB)`` -> ``RTX 5070``;
    ``AMD Radeon AI PRO R9700 32 GB / gfx1201 / HIP`` -> ``AI PRO R9700``;
    ``UNKNOWN`` stays ``UNKNOWN``.
    """
    if not isinstance(text, str) or not text.strip():
        return ""
    s = text.strip()
    inner = _GPU_PAREN_RE.search(s)
    if inner and inner.group(1).strip():
        s = inner.group(1).strip()
    else:
        s = _GPU_LANE_SPLIT_RE.split(s, maxsplit=1)[0].strip()
    prev = None
    while prev != s and s:
        prev = s
        s = _GPU_VENDOR_RE.sub("", s, count=1).strip()
        s = _GPU_MEMORY_RE.sub("", s, count=1).strip()
    return re.sub(r"\s{2,}", " ", s)


def event_gpu_labels(entry, export):
    """Name what the event says, not what a sibling deployment used."""
    gpu = (export.get("hardware") or {}).get("gpu")
    scope = entry.get("hardware") or ""
    if labels := _RECORDED_GPU_RE.findall(f"{gpu or ''} {scope}"):
        return list(dict.fromkeys(labels))
    if gpu and gpu.strip().casefold() not in {"unknown", "not recorded", "not available", "n/a"}:
        return [gpu]
    return []


def profile_short_labels(entries: list[dict[str, Any]],
                         exports: dict[str, dict[str, Any]],
                         profiles: dict[str, dict[str, Any]] | None) -> dict[str, str]:
    """Short config label per profile_id, derived from that profile's own
    fields: the export of one of its own events when one exists, otherwise the
    profile's own registry metadata (never another profile's export).

    Labels that would collide on one page are disambiguated mechanically by
    appending ``; ``-separated deployment-topology segments (registry profile
    field, verbatim) until unique. Full identities stay in the details blocks.
    """
    labels: dict[str, str] = {}
    by_profile: dict[str, list[dict[str, Any]]] = {}
    for entry in entries:
        by_profile.setdefault(entry["profile_id"], []).append(entry)
    for pid, pevents in by_profile.items():
        pair = next(((e, exports.get(e.get("slug") or "")) for e in pevents
                     if exports.get(e.get("slug") or "")), None)
        if pair is None:
            profile = (profiles or {}).get(pid) or {}
            parts = [
                _precision_short(profile.get("artifact_precision")),
                _runtime_short(*_runtime_values({}, profile)),
                _gpu_short(profile.get("hardware_scope")),
            ]
            labels[pid] = " · ".join(p for p in parts if p) \
                or pevents[0].get("profile_name") or pid
            continue
        entry, export = pair
        artifact = export.get("artifact") or {}
        runtime = export.get("runtime") or {}
        hardware = export.get("hardware") or {}
        gpu = hardware.get("gpu") or entry.get("hardware") or ""
        parts = [
            _precision_short(artifact.get("precision")) or entry.get("profile_name") or pid,
            _runtime_short(*_runtime_values(runtime, (profiles or {}).get(pid)))
            or "runtime not recorded",
            _gpu_short(gpu) or "GPU not recorded",
        ]
        labels[pid] = " · ".join(p for p in parts if p)
    related_profiles = {pid for e in entries for pid in e.get("related_profile_ids", [])}
    for pid, profile in (profiles or {}).items():
        if pid not in related_profiles:
            continue
        if pid in labels:
            continue  # covered above; this loop covers related-only surfaces
        parts = [
            _precision_short(profile.get("artifact_precision"))
            or profile.get("profile_display_name") or pid,
            _runtime_short(*_runtime_values({}, profile))
            or "runtime not recorded",
            _gpu_short(profile.get("hardware_scope")) or "GPU not recorded",
        ]
        labels[pid] = " · ".join(p for p in parts if p)

    duplicates = {pid for pid, label in labels.items()
                  if sum(1 for v in labels.values() if v == label) > 1}
    for pid in sorted(duplicates):
        topology = ((profiles or {}).get(pid) or {}).get("deployment_topology") or ""
        segments = [s.strip().rstrip(".") for s in topology.split(";") if s.strip()]
        # Walk the recorded topology from its most distinctive (last) segment.
        for segment in reversed(segments):
            if segment in labels[pid]:
                continue
            candidate = f"{labels[pid]} · {segment}"
            labels[pid] = candidate
            if sum(1 for v in labels.values() if v == candidate) == 1:
                break
        if sum(1 for v in labels.values() if v == labels[pid]) > 1:
            labels[pid] = f"{labels[pid]} · {pid}"
    return labels


# ---------------------------------------------------------------------------
# mechanical derivations of results and failures
# ---------------------------------------------------------------------------

def _num(value: Any) -> str:
    if isinstance(value, bool):
        return str(value)
    if isinstance(value, int):
        return f"{value:,}"
    return str(value)


def _check_result(subcheck: dict[str, Any]) -> str:
    if subcheck.get("unevaluable") or subcheck.get("pass") is None:
        return "UNEVALUABLE"
    return "PASS" if subcheck.get("pass") else "FAIL"


def fmt_or(value: Any, default: str = "not recorded") -> str:
    """Local fmt with the shared vocabulary; None/empty renders as the default."""
    if value is None or value == "":
        return default
    return str(value)


def objective_summary(score: dict[str, Any]) -> dict[str, Any]:
    """Mechanical rollup of one objective_benchmark block (no judgment)."""
    counts: Counter[str] = Counter()
    for category in (score.get("categories") or {}).values():
        for subcheck in (category.get("subchecks") or {}).values():
            counts[_check_result(subcheck)] += 1
    return {
        "final_score": score.get("final_score"),
        "class": score.get("class"),
        "mechanical_points": score.get("mechanical_points"),
        "mechanical_max": score.get("mechanical_max"),
        "counts": counts,
        "generation_outcome": score.get("generation_outcome"),
    }


def _objective_headline(score: dict[str, Any]) -> str:
    """Score phrase for a recorded objective_benchmark block.

    The ``/ 100 normalized`` denominator is printed only for a recorded score
    under a recorded helicopterbench methodology; unknown values stay unknown.
    """
    fs = score.get("final_score")
    normalized = str(score.get("methodology") or "").startswith("helicopterbench")
    if fs is None:
        head = "score not recorded"
    elif normalized:
        head = f"{_num(fs)} / 100 normalized"
    else:
        head = _num(fs)
    if score.get("class") is not None:
        head += f" ({score['class']})"
    return head


def objective_lines(score: dict[str, Any]) -> list[str]:
    """Human-readable objective result: score, categories, then per-check rows.
    Missing optional metrics render as "Not recorded"; nothing is invented."""
    summary = objective_summary(score)
    counts = summary["counts"]
    pts, mx = summary["mechanical_points"], summary["mechanical_max"]
    if pts is not None and mx is not None:
        points_phrase = f" From {_num(pts)}/{_num(mx)} mechanical points."
    else:
        points_phrase = " Mechanical points not recorded."
    lines = [f"- Objective result: {_objective_headline(score)}.{points_phrase}",
             "- Check results: "
             + (" / ".join(f"{counts[k]} {k}"
                           for k in ("PASS", "FAIL", "UNEVALUABLE") if counts[k])
                or "not recorded")
             + "."]
    if summary["generation_outcome"] is not None:
        lines.append(f"- Generation outcome: {summary['generation_outcome']}.")
        if score.get("generation_reason") is not None:
            lines.append(f"- Generation reason (as recorded): {score['generation_reason']}.")
        lines.append("- Generation PASS means a completed submission, not a functioning "
                     "game. Failed gameplay checks remain part of the objective result.")

    categories = score.get("categories") or {}
    if categories:
        lines.append("")
        lines.append("| Category | Points | Max |")
        lines.append("|---|---|---|")
        for name, category in categories.items():
            lines.append(f"| {name} | {fmt_or(category.get('points'), 'Not recorded')} "
                         f"| {fmt_or(category.get('max'), 'Not recorded')} |")
        lines.append(f"| Total | {fmt_or(pts, 'Not recorded')} "
                     f"| {fmt_or(mx, 'Not recorded')} |")
        lines.append("")

    check_rows = [(name, check_id, subcheck)
                  for name, category in categories.items()
                  for check_id, subcheck in (category.get("subchecks") or {}).items()]
    if check_rows:
        lines.append("| Category | Check | Result | Points |")
        lines.append("|---|---|---|---|")
        for name, check_id, subcheck in check_rows:
            lines.append(f"| {name} | {check_id} | {_check_result(subcheck)} "
                         f"| {fmt_or(subcheck.get('points'), 'Not recorded')} |")
        lines.append("")
    return lines


def coverage_lines(coverage: dict[str, Any]) -> list[str]:
    """Per-category pass/fail table exactly as recorded in the coverage block.
    Missing optional counts render as "Not recorded"; nothing is invented."""
    lines: list[str] = []
    if coverage.get("status"):
        lines.append(f"- Coverage status: {coverage['status']}.")
    if coverage.get("rule"):
        lines.append(f"- Coverage rule (as recorded): {coverage['rule']}.")
    if coverage.get("advancement"):
        lines.append(f"- Coverage advancement: {coverage['advancement']}.")
    categories = coverage.get("categories") or {}
    if categories:
        lines.append("")
        lines.append("| Category | Pass | Fail | Measured | Scored | Status |")
        lines.append("|---|---|---|---|---|---|")
        for name, c in categories.items():
            lines.append(f"| {name} | {fmt_or(c.get('pass'), 'Not recorded')} "
                         f"| {fmt_or(c.get('fail'), 'Not recorded')} "
                         f"| {fmt_or(c.get('measured'), 'Not recorded')} "
                         f"| {fmt_or(c.get('scored'), 'Not recorded')} "
                         f"| {fmt_or(c.get('status'))} |")
        lines.append("")
    return lines


def scored_coverage(section: dict[str, Any]) -> tuple[int, int, int, int] | None:
    """Return pass, fail, scored and measured-but-unscored from coverage only."""
    categories = ((section.get("coverage") or {}).get("categories") or {}).values()
    rows = [tuple(c.get(key) for key in ("pass", "fail", "scored", "measured"))
            for c in categories]
    if not rows or any(
        not all(type(n) is int and n >= 0 for n in row)
        or row[0] + row[1] != row[2] or row[2] > row[3] for row in rows
    ):
        return None
    passed, failed, scored, measured = map(sum, zip(*rows))
    return (passed, failed, scored, measured - scored) if scored else None


def unit_outcomes(units: list[dict[str, Any]]) -> Counter[str]:
    return Counter(unit.get("outcome") or "Not recorded" for unit in units)


def outcome_order(counts: Counter[str]) -> list[str]:
    return sorted(counts, key=lambda k: (k not in ("PASS", "FAIL"), k != "PASS", k))


def outcome_text(counts: Counter[str]) -> str:
    return ", ".join(f"{counts[key]} {key}" for key in outcome_order(counts))


def outcome_panel(counts: Counter[str], denominator: str) -> list[str]:
    """One proportional bar with a textual legend and an explicit denominator."""
    keys = outcome_order(counts)
    tones = {"PASS": "pass", "FAIL": "fail"}
    labels = "".join(
        f'<li class="is-{tones.get(key, "other")}"><strong>{counts[key]}</strong> {escape(key)}</li>'
        for key in keys
    )
    segments = "".join(
        f'<span class="is-{tones.get(key, "other")}" style="flex-grow:{counts[key]}"></span>'
        for key in keys if counts[key]
    )
    return [
        '<div class="evaluation-outcomes">',
        f'<p class="evaluation-denominator">{escape(denominator)}</p>',
        f'<ul class="evaluation-outcome-labels">{labels}</ul>',
        f'<div class="evaluation-count-bar" aria-hidden="true">{segments}</div>',
        '</div>', "",
    ]


def separated_baseline_coverage(section, units):
    """Identify observed performance workloads without counting them as capabilities."""
    if section.get("section") != "baseline" or not (coverage := scored_coverage(section)):
        return None
    performance_ids = {o.get("unit_id") for o in section.get("performance_observations") or []
                       if o.get("unit_id")}
    performance = [u for u in units if u.get("unit_id") in performance_ids]
    capability = [u for u in units if u.get("unit_id") not in performance_ids]
    rows = section["coverage"]["categories"]
    perf_row = rows.get("performance") or {}
    measured = perf_row.get("measured")
    if not performance or {u["unit_id"] for u in performance} != performance_ids \
            or len(performance) != len(performance_ids) \
            or perf_row.get("scored") != 0 or type(measured) is not int \
            or not 0 <= measured <= len(performance):
        return None
    outcomes = Counter(u.get("scoring") for u in capability)
    if set(outcomes) - {"SCORED_PASS", "SCORED_FAIL", "NOT_SCOREABLE"} \
            or (outcomes["SCORED_PASS"], outcomes["SCORED_FAIL"]) != coverage[:2] \
            or outcomes["NOT_SCOREABLE"] + measured != coverage[3]:
        return None
    # Coverage's legacy performance row is not the timing inventory: some
    # accepted rows have recorded timings even when that row says measured=0.
    timed = set()
    for obs in section.get("performance_observations") or []:
        timings = obs.get("timings") or {}
        rates = timings.get("tokens_per_second") or {}
        native = timings.get("native_timings") or {}
        if any(measurement(v) for v in (timings.get("ttft_seconds"),
                                       rates.get("generation"), native.get("prompt_per_second"))):
            if obs.get("unit_id") in performance_ids:
                timed.add(obs["unit_id"])
    return capability, len(timed), len(performance)


def outside_scored(section: dict[str, Any], units, unscored: int) -> str:
    if split := separated_baseline_coverage(section, units):
        capability, measured, workloads = split
        limits = [u for u in capability if u.get("scoring") == "NOT_SCOREABLE"]
        budget = sum((u.get("reason") or u.get("exclusion_reason")) == "BUDGET_LIMITED"
                     for u in limits)
        notes = []
        if budget:
            notes.append(f"{budget} budget-limited capability {'check' if budget == 1 else 'checks'}")
        if other := len(limits) - budget:
            notes.append(f"{other} other unscored capability {'check' if other == 1 else 'checks'}")
        scope = (" and ".join(notes) + " outside the scored denominator. ") if notes else ""
        label = "workload" if workloads == 1 else "workloads"
        return f"{scope}Performance: {measured} of {workloads} {label} measured (not scored)."
    if not unscored:
        return ""
    category = section["coverage"]["categories"].get("performance") or {}
    performance = category.get("measured", 0) if category.get("scored") == 0 else 0
    excluded = unit_outcomes([u for u in units if u.get("scoring") == "NOT_SCOREABLE"])
    # Only name the split if both independently recorded facets reconcile.
    if len(units) == scored_coverage(section)[2] + unscored and performance + sum(excluded.values()) == unscored:
        parts = ([f"{performance} performance workload{'s' if performance != 1 else ''}"] if performance else [])
        if excluded:
            parts.append(outcome_text(excluded))
        return " and ".join(parts) + " outside the scored denominator."
    return f"{unscored} measured but not scored in the coverage record."


def section_category_chart(section, title, source=""):
    units = section.get("units") or []
    coverage = scored_coverage(section)
    if not coverage or coverage[2] + coverage[3] != len(units):
        return []
    passed, failed, scored, unscored = coverage
    return capability_chart(
        section["coverage"]["categories"], title,
        f"{scored} scored capability checks · {passed} PASS · {failed} FAIL",
        outside_scored(section, units, unscored), source,
    )


def count_lines(section: dict[str, Any], units: list[dict[str, Any]]) -> list[str]:
    counts = unit_outcomes(units)
    coverage = scored_coverage(section)
    if coverage:
        passed, failed, scored, unscored = coverage
        lines = outcome_panel(Counter(PASS=passed, FAIL=failed), f"{scored} scored capability checks")
        if note := outside_scored(section, units, unscored):
            lines.extend([note, ""])
        if len(units) != scored or counts != Counter(PASS=passed, FAIL=failed):
            lines.extend([f"Full inventory: {len(units)} recorded · {outcome_text(counts)}.", ""])
        return lines
    known = {"SCORED_PASS", "SCORED_FAIL", "NOT_SCOREABLE"}
    scored = sum(u.get("scoring") in {"SCORED_PASS", "SCORED_FAIL"} for u in units)
    lines = outcome_panel(counts, f"{len(units)} recorded units")
    if all(u.get("scoring") in known for u in units) and scored and scored != len(units):
        lines.extend([f"{scored} scored; {len(units) - scored} outside the scored denominator.", ""])
    return lines


def measured_range(values, unit: str) -> str:
    lo, hi = min(values), max(values)
    # Enough significant digits for a reading view; exact values stay in JSON.
    ends = f"{lo:,.4g}" if lo == hi else f"{lo:,.4g}–{hi:,.4g}"
    return f"{ends} {unit}"


def metric_views(metrics: list[tuple[str, list[tuple[str, str]]]]) -> list[str]:
    if not any(rows for _, rows in metrics):
        return []
    lines = ['<div class="evaluation-metrics">']
    for title, rows in metrics:
        if not rows:
            continue
        lines.extend([f'<div><p class="evaluation-metric-title">{title}</p><dl>'])
        for case, value in rows:
            lines.append(f"<dt>{escape(case)}</dt><dd>{escape(value)}</dd>")
        lines.append("</dl></div>")
    return [*lines, "</div>", ""]


def _performance_rows(section):
    groups: dict[tuple, list] = {}
    unavailable: Counter[str | None] = Counter()
    for index, obs in enumerate(section.get("performance_observations") or []):
        t = obs.get("timings") or {}
        usage = t.get("usage") or {}
        prompt = usage.get("prompt_tokens")
        prompt = prompt if type(prompt) is int and prompt >= 0 else None
        cache = (t.get("cache_state") or {}).get("cache_n")
        usage_cache = (usage.get("prompt_tokens_details") or {}).get("cached_tokens")
        if (type(cache) is not int or cache < 0 or (prompt is not None and cache > prompt)
                or (usage_cache is not None and usage_cache != cache)):
            cache = None
        native = t.get("native_timings") or {}
        rates = t.get("tokens_per_second") or {}
        rate = rates.get("generation")
        method = ("Native timing" if measurement(rate) and rate == native.get("predicted_per_second")
                  else "Recorded timing")
        # Report prefill only when the native interval accounts for the input.
        prefill = native.get("prompt_per_second")
        processed = native.get("prompt_n")
        if (prompt is None or cache is None or type(processed) is not int
                or processed <= 0 or processed + cache != prompt):
            prefill = None
        workload, streaming = obs.get("unit_id"), t.get("streaming")
        values = (rate, t.get("ttft_seconds"), prefill)
        if not any(measurement(value) for value in values):
            unavailable[workload] += 1
            continue
        known = bool(workload) and prompt is not None and cache is not None and type(streaming) is bool
        groups.setdefault((workload, prompt, cache, streaming, method, t.get("usage_source"),
                           None if known else index), []).append(values)

    def workload_name(workload: str | None) -> str:
        workload = workload or "Unnamed workload"
        return {"perf-short": "Short workload", "perf-substantial": "Substantial workload"}.get(
            workload, workload)

    missing = [
        f'<p class="lab-chart-note">{chart_text(workload_name(workload))}: no chartable timing for '
        f'{count} recorded {"observation" if count == 1 else "observations"}.</p>'
        for workload, count in unavailable.items()
    ]
    rows = []
    for (workload, prompt, cache, streaming, method, _, sample), samples in groups.items():
        name = workload_name(workload)
        if prompt is not None:
            name += f" · {prompt:,} input tokens"
        if sample is not None:
            name += f" · observation {sample + 1}"
        conditions = (
            "No prompt reuse recorded" if cache == 0 else (
                "Cache reuse not established" if cache is None else f"{cache:,} reused tokens"),
            "Streaming" if streaming is True else (
                "Non-streaming" if streaming is False else "Streaming not recorded"),
            f"{len(samples)} recorded {'repeat' if len(samples) == 1 else 'repeats'}",
        )
        metrics = []
        for column, (title, unit, timing) in enumerate((
            ("Generation throughput", "tok/s", method), ("Time to first token", "s", "Recorded TTFT"),
            ("Prompt processing", "tok/s", "Native uncached interval" if cache else "Native prefill"),
        )):
            values = [s[column] for s in samples if measurement(s[column])]
            if values:
                metrics.append((title, unit, timing, values))
        if metrics:
            rows.append((name, conditions, metrics))
    return rows, missing


def observed_performance(section: dict[str, Any]) -> tuple[list[str], list[str]]:
    rows, missing = _performance_rows(section)
    if not rows:
        return [], missing
    shared = tuple(i for i, condition in enumerate(rows[0][1])
                   if all(other[i] == condition for _, other, _ in rows))
    caption = " · ".join(rows[0][1][i] for i in shared)
    caption = (caption + ". " if caption else "") + "Spans are observed minima and maxima, not uncertainty intervals."
    return repeat_charts([
        (name, " · ".join(c for i, c in enumerate(conditions) if i not in shared), metrics)
        for name, conditions, metrics in rows
    ], caption), missing


def summarized_performance(section: dict[str, Any]) -> list[str]:
    generation, latency, prefill = [], [], []
    for name, row in ((section.get("performance_summary") or {}).get("workloads") or {}).items():
        aggregate = row.get("aggregation") or {}
        conditions = row.get("measurement_conditions") or {}
        cache = conditions.get("cache_condition")
        prompt = aggregate.get("usage.prompt_tokens") or {}
        parts = [name]
        if measurement(prompt.get("min")) and measurement(prompt.get("max")):
            parts.append(measured_range((prompt["min"], prompt["max"]), "input tokens"))
        parts.append(cache or "cache condition not recorded")
        for key, rows, unit, source in (
            ("native_tokens_per_second.generation", generation, "tok/s", "native timing"),
            ("observed_wall_clock.generation_per_second", generation, "tok/s", "wall-clock"),
            ("ttft_seconds", latency, "s", "recorded TTFT"),
        ):
            metric = aggregate.get(key) or {}
            if measurement(metric.get("min")) and measurement(metric.get("max")):
                n = metric.get("samples")
                case = " · ".join([*parts, source, f"{n} samples"] if type(n) is int
                                  else [*parts, source])
                rows.append((case, measured_range((metric["min"], metric["max"]), unit)))
        for key, source in (("native_tokens_per_second.prompt_by_scope", "native timing"),
                            ("observed_wall_clock.prompt_per_second_by_scope", "wall-clock")):
            for scope, metric in (aggregate.get(key) or {}).items():
                if measurement(metric.get("min")) and measurement(metric.get("max")):
                    case = " · ".join([*parts, source, scope.replace("_", " ")])
                    prefill.append((case, measured_range((metric["min"], metric["max"]), "tok/s")))
    return metric_views([("Generation throughput", generation), ("Time to first token", latency),
                         ("Prompt processing", prefill)])


def legacy_performance(perf: dict[str, Any], plotted: set[str]) -> list[str]:
    moderate = perf.get("moderate_input_tokens")
    workloads = [
        ("Short prompt", "short_decode_tps", "short_ttft_s"),
        (f"Moderate prompt · {moderate:,} input tokens" if type(moderate) is int
         else "Moderate prompt", "moderate_decode_tps", "moderate_ttft_s"),
    ]
    generation, latency, prefill = [], [], []
    for rung, values in occupied_timings(perf):
        label = f"{rung}K occupied-context workload"
        if "decode_tps" in values and "decode_tps" not in plotted:
            generation.append((label, f"{values['decode_tps']} tok/s"))
        if "ttft_s" in values and "ttft_s" not in plotted:
            latency.append((label, f"{values['ttft_s']} s"))
    for label, rate, ttft in workloads:
        if measurement(perf.get(rate)):
            generation.append((label, f"{perf[rate]} tok/s"))
        if measurement(perf.get(ttft)):
            latency.append((label, f"{perf[ttft]} s"))
    if measurement(perf.get("moderate_prefill_tps")):
        prefill.append((workloads[1][0], f"{perf['moderate_prefill_tps']} tok/s"))
    lines = metric_views([("Generation throughput", generation), ("Time to first token", latency),
                          ("Prompt processing", prefill)])
    for key in ("surface_note", "notes"):
        if perf.get(key) and not (key == "surface_note" and plotted):
            lines.extend([str(perf[key]), ""])
    lines.extend(details_block("Recorded performance fields (exact values)",
                               ["```json", json.dumps(perf, ensure_ascii=False, indent=2), "```"]))
    return ["#### Recorded performance", "", *lines, ""]

def _performance_highlight(entries, exports, conditions):
    """Summarize at most two observed workload groups on one deployment."""
    fallback = None
    for entry in entries:
        if entry["publication_state"] != "published" or entry["event_type"] == "benchmark-only":
            continue
        export = exports.get(entry["slug"]) or {}
        if not measurements_present(export):
            continue
        eid = entry["event_id"]
        source = (f'**{entry["event_date"]} · {conditions[eid]}**', "",
                  f"[View the full measurements](#{eid}-measurements)", "")
        if fallback is None:
            fallback = list(source)
        for section in export.get("welp_sections") or []:
            if section.get("profile_id", entry["profile_id"]) != entry["profile_id"]:
                continue
            rows, _ = _performance_rows(section)
            metrics = {"Generation throughput": [], "Time to first token": []}
            for workload, scope, values in rows[:2]:
                for title, unit, method, samples in values:
                    if title in metrics:
                        note = " · ".join((workload, *scope, method))
                        metrics[title].append((note, measured_range(samples, unit)))
            if summary := metric_views(list(metrics.items())):
                return [*source[:2], *summary, *source[2:]]
        perf = export.get("performance") or {}
        generation, latency = [], []
        for name, label in (("short", "Short prompt"), ("moderate", "Moderate prompt")):
            prompt = perf.get(f"{name}_input_tokens")
            workload = f"{label} · {prompt:,} input tokens" if type(prompt) is int else label
            if measurement(rate := perf.get(f"{name}_decode_tps")):
                generation.append((workload, f"{rate} tok/s"))
            if measurement(ttft := perf.get(f"{name}_ttft_s")):
                latency.append((workload, f"{ttft} s"))
        if summary := metric_views([("Generation throughput", generation), ("Time to first token", latency)]):
            note = [str(perf["surface_note"]), ""] if perf.get("surface_note") else []
            return [*source[:2], *summary, *note, *source[2:]]
    return fallback or []


def admission_facts(ctx):
    admitted = ctx.get("highest_measured_admitted") or {}
    return [(f"Highest measured/admitted rung{suffix}", admitted[key])
            for key, suffix in (("tokens", ""), ("primary_f16_tokens", " · primary f16"))
            if type(admitted.get(key)) is int]


def context_lines(ctx: dict[str, Any], charts: list[str]) -> list[str]:
    tiles = []
    if type(ctx.get("configured_capacity_tokens")) is int:
        tiles.append(("Configured capacity", ctx["configured_capacity_tokens"],
                      "Configuration only; not measured useful context."))
    tiles.extend((label, value, "Admission is not itself a useful-context pass.")
                 for label, value in admission_facts(ctx))
    facts = []
    if ctx.get("useful_context_finding"):
        facts.append(f"**Useful-context finding:** {ctx['useful_context_finding']}")
    admitted = ctx.get("highest_measured_admitted") or {}
    if admitted.get("note"):
        facts.append(f"**Measured boundary and untested limits:** {admitted['note']}")
    measured = [line for fact in facts for line in (fact, "")] + charts
    facts = []
    for key, title in (("native_maximum_disposition", "Context limit outcome"),
                       ("headline_performance", "Recorded context performance"),
                       ("notes", "Context boundaries")):
        if ctx.get(key):
            facts.append(f"**{title}:** {ctx[key]}")
    if isinstance(ctx.get("tested_surfaces"), list):
        facts.extend(f"- {surface}" for surface in ctx["tested_surfaces"])
    if not tiles and not facts and not measured:
        return []
    lines = ["#### Context evidence", ""]
    if tiles:
        lines.append('<div class="evaluation-context-values">')
        for title, value, note in tiles:
            lines.append(f'<div><span>{escape(title)}</span><strong>{value:,} tokens</strong>'
                         f'<small>{escape(note)}</small></div>')
        lines.extend(['</div>', ''])
    lines.extend(measured)
    for fact in facts:
        lines.extend([fact, ""])
    if ctx.get("exact_max_dispositions"):
        lines.extend(details_block("Per-surface fit and integration dispositions", [
            f"- `{key}`: {value}" for key, value in ctx["exact_max_dispositions"].items()
        ]))
        lines.append("")
    return lines


def section_lines(section: dict[str, Any], measurement_anchor: str = "", opening_chart=None) -> list[str]:
    """Derived, source-faithful summary of one WELP section (bullet facts,
    tables separated by blank lines so Markdown renders them standalone)."""
    lines: list[str] = []
    units = section.get("units") or []
    if units and section.get("section") != "runtime-performance":
        lines.extend(count_lines(section, units))
    elif units:
        lines.extend([f"**Workload execution: {len(units)} recorded · "
                      f"{outcome_text(unit_outcomes(units))}.** Not capability scores.", ""])
    annotated = [u for u in units if u.get("outcome") != "PASS" or u.get("reason") or u.get("exclusion_reason")]
    if annotated:
        summary = Counter((u.get("outcome") or "Not recorded",
                           u.get("reason") or u.get("exclusion_reason")) for u in annotated)
        reason_counts = "; ".join(f"{n} {outcome}" + (f" ({reason})" if reason else "")
                                  for (outcome, reason), n in sorted(summary.items(), key=lambda x: str(x[0])))
        lines.extend([f"**Negative or limited outcomes:** {reason_counts}.", ""])
        rows = []
        for unit in annotated:
            limits = unit.get("limits")
            if isinstance(limits, dict):
                limits = "; ".join(f"{k}: {v}" for k, v in limits.items())
            facts = [unit.get(k) for k in ("outcome", "completion", "execution", "scoring")]
            facts.extend((unit.get("reason") or unit.get("exclusion_reason"), str(limits) if limits is not None else None))
            rows.append(f"- `{fmt_or(unit.get('unit_id'))}` · " + " · ".join(filter(None, facts)))
        lines.extend([*details_block("Task identities, reasons and limits", rows), ""])
    coverage = section.get("coverage")
    if coverage:
        lines.extend(["**Capability breakdown**", ""])
        if section is opening_chart:
            lines.extend(["[View the category chart in the opening findings](#capability-chart).", ""])
        else:
            lines.extend(section_category_chart(section, "Scored outcomes by category"))
        lines.extend(coverage_lines(coverage))
    advancement = (section.get("advancement") or {}).get("decision")
    if advancement:
        lines.extend([*details_block("Recorded progression decision", [f"Advancement: {advancement}."]), ""])
    memory = section.get("memory") or {}
    if memory:
        vram = memory.get("sampled_vram_used_max_bytes")
        host = memory.get("sampled_host_available_min_bytes")
        bounds = []
        if type(vram) is int and vram >= 0:
            bounds.append(f"maximum sampled VRAM used: **{vram / 2**30:.2f} GiB** ({vram:,} bytes)")
        if type(host) is int and host >= 0:
            bounds.append(f"minimum sampled host memory available: **{host / 2**30:.2f} GiB** ({host:,} bytes)")
        if bounds:
            lines.extend(["**Resource boundary samples** (not peak utilization): " + "; ".join(bounds) + ".", ""])
    timings, unavailable = observed_performance(section)
    timings = timings or summarized_performance(section)
    if measurement_anchor:
        lines.extend(["", f'<a id="{measurement_anchor}"></a>'])
    if timings:
        lines.extend(["", "**Measured performance** (this deployment only).", "", *timings])
    if unavailable:
        lines.extend(["", *unavailable, ""])
    score = section.get("objective_benchmark")
    if score:
        if lines and lines[-1] != "":
            lines.append("")
        lines.extend(objective_lines(score))
    return lines


# ---------------------------------------------------------------------------
# collapsible <details> blocks with correct Markdown rendering
# ---------------------------------------------------------------------------

def details_block(summary: str, body: list[str], css_class: str | None = None) -> list[str]:
    """Native details/summary around Markdown body lines.

    Blank lines after <summary> and before </details> keep the body inside a
    Markdown context, so fences and tables inside render correctly.
    """
    attrs = f' class="{css_class}"' if css_class else ""
    return [f"<details{attrs}>", f"<summary>{summary}</summary>", "", *body, "", "</details>"]


def structured_evidence(entry: dict[str, Any], export: dict[str, Any]) -> list[str] | None:
    """Link to admitted immutable exports instead of duplicating them in HTML."""
    source = entry.get("source") or {}
    if entry["publication_state"] == "published" and source.get("kind") == "repository-cache":
        url = f"https://github.com/{source['repo']}/blob/{source['ref']}/{source['path']}"
        # The former player fragment now lands on the archived source.
        legacy_anchor = (' id="independently-captured-gameplay"'
                         if entry["event_id"] == "lfm25-8b-a1b-rtx5070-cuda-helicopterbench-v2-2026-11-11"
                         else "")
        lines = [f'<p class="evaluation-export"{legacy_anchor}><a href="{escape(url)}">'
                 'Structured evidence (JSON)</a>: published export with recorded findings '
                 'and provenance.</p>']
        if media := export.get("gameplay_media"):
            # The sync validates the event, profile, artifact, URL and asset hash.
            # Keep the footage download-only; there is no embedded player.
            lines.extend(["", f'<p class="evaluation-export"><a href="{escape(media["url"])}" download>'
                          'Download the independently captured gameplay (MP4)</a>. '
                          'Supplementary evidence for this event.</p>'])
        return lines
    # Preserve section data when there is no public immutable export to link.
    sections = export.get("welp_sections")
    if not sections:
        return None
    payload = json.dumps({"sections": sections,
                          "profile_conditions": export.get("profile_conditions", [])},
                         ensure_ascii=False, sort_keys=True, indent=2)
    return details_block(
        "Raw section findings and provenance (JSON: outcomes, hashes, manifest and "
        "sampling conditions)",
        ["```json", payload, "```"],
        css_class="lab-findings-provenance",
    )


# ---------------------------------------------------------------------------
# hand-authored narrative bodies: two mechanical, text-preserving transforms
# ---------------------------------------------------------------------------

def _in_fence(line: str, fence: bool) -> bool:
    """Update and return the fenced-block state after ``line``."""
    if line.lstrip().startswith(_NARRATIVE_FENCE_PREFIXES):
        return not fence
    return fence


def _dedupe_report_links(body: list[str], ev_url: str) -> list[str]:
    """Reduce Markdown links that repeat this event's canonical report URL
    verbatim to their link text. Facts stay; other links stay untouched."""
    if not ev_url:
        return body
    pattern = re.compile(r"\[([^\]]+)\]\(" + re.escape(ev_url) + r"\)")
    return [pattern.sub(r"\1", line) for line in body]


def _demote_headings(lines: list[str], *, levels: int = 3) -> list[str]:
    """Nest report headings under their event, clamping at H6.

    Heading text is unchanged, so Zola's generated inbound heading IDs (slugs
    of the unchanged text) survive the level change. Fenced blocks are
    untouched.
    """
    out: list[str] = []
    fence = False
    for line in lines:
        fence_after = _in_fence(line, fence)
        m = None if fence else _NARRATIVE_HEADING_RE.match(line)
        if m:
            level = min(6, len(m.group(1)) + levels)
            out.append("#" * level + m.group(2).rstrip() + (m.group(3) or ""))
        else:
            out.append(line)
        fence = fence_after
    return out


def supplementary_report_sections(body):
    """Select marked report sections without changing generated event presentation."""
    sections = {}
    current = None
    fence = False
    for line in body:
        if not fence and line.startswith("## "):
            current = line[3:].strip()
            sections[current] = [line]
        elif current is not None:
            sections[current].append(line)
        fence = _in_fence(line, fence)
    required = ("Practical Context — measured prompt geometry", "Deployment-specific limitations")
    return sections if all(name in sections for name in required) else {}


# ---------------------------------------------------------------------------
# per-event rendering
# ---------------------------------------------------------------------------

def profile_condition(export, profile_id):
    return next((c for c in export.get("profile_conditions") or []
                 if c.get("profile_id") == profile_id), {})


def event_conditions(entry, export, profile, fallback):
    """Summarize only this event and its own registry profile."""
    artifact = export.get("artifact") or {}
    hardware = export.get("hardware") or {}
    runtime = export.get("runtime") or {}
    condition = profile_condition(export, entry["profile_id"])
    condition_runtime = condition.get("runtime") or {}
    rt = _runtime_short(*_runtime_values(runtime or condition_runtime, profile))
    backend = runtime.get("backend") or condition_runtime.get("backend")
    if backend and rt and backend.casefold() not in rt.casefold():
        rt = f"{rt} ({backend})"
    reasoning = (condition.get("reasoning") or {}).get("arm")
    reasoning_text = {"ON": "Reasoning on", "OFF": "Reasoning off",
                      "NOT_CONFIGURABLE": "Reasoning not configurable"}.get(
                          reasoning, f"Reasoning {reasoning}" if reasoning else "")
    if not reasoning and re.search(r"\bnon-thinking\b", runtime.get("notes") or "", re.I):
        reasoning_text = "Non-thinking (recorded)"
    return " · ".join(filter(None, (
        _precision_short(artifact.get("precision")) or _precision_short(profile.get("artifact_precision")),
        _gpu_short(hardware.get("gpu") or entry.get("hardware") or profile.get("hardware_scope")),
        rt, reasoning_text,
    ))) or fallback


_SECTION_TITLES = {
    "baseline": "Model/Core", "coding": "Advanced Coding", "advanced-reasoning": "Advanced Reasoning",
    "advanced-tool-use": "Advanced Tool Use", "advanced-long-context": "Advanced Long Context",
    "agentic": "Agent Workflows", "agentic-readiness": "Agent Readiness",
    "runtime-performance": "Runtime Performance", "helicopterbench": "HelicopterBench",
}


def section_title(section, entry):
    name = section.get("section") or "Evaluation"
    if name == "coding" and "corrective" in (entry.get("event_title") or "").casefold():
        return "Corrective Advanced Coding"
    return _SECTION_TITLES.get(name, name.replace("-", " ").title())


def event_title(entry, export):
    sections = export.get("welp_sections") or []
    if sections:
        return " + ".join(dict.fromkeys(section_title(s, entry) for s in sections))
    return entry.get("event_title") or entry["event_id"]


def failure_categories(section):
    categories = (section.get("coverage") or {}).get("categories") or {}
    return [(name.replace("_", " ").capitalize(), c["fail"]) for name, c in categories.items()
            if type(c.get("fail")) is int and c["fail"] > 0]


def unit_limits(section):
    units = section.get("units") or []
    if split := separated_baseline_coverage(section, units):
        units = [u for u in split[0] if (u.get("reason") or u.get("exclusion_reason"))
                 != "BUDGET_LIMITED"]
    reasons = Counter((u.get("reason") or u.get("exclusion_reason")) for u in units
                      if u.get("outcome") != "PASS")
    text = [f"{n} {reason}" for reason, n in reasons.items() if reason]
    # These are readable benchmark task names, not categories inferred from IDs.
    if section.get("section") == "agentic":
        failed = [u["unit_id"].capitalize() for u in section.get("units", [])
                  if u.get("outcome") == "FAIL" and u.get("unit_id") in {"research", "repository", "system"}]
        if failed:
            text.append(" and ".join(failed) + ": FAIL")
    return "; ".join(text)


def measurements_present(export):
    return bool(export.get("performance") or any(
        s.get("performance_observations") or (s.get("performance_summary") or {}).get("workloads")
        for s in export.get("welp_sections", [])))


def deployment_limit(narrative):
    prefix = "- **Deployment limitation:** "
    return next((line.removeprefix(prefix) for line in narrative or [] if line.startswith(prefix)), "")


def short_context(export):
    ctx = export.get("context") or {}
    if ctx.get("useful_context_finding"):
        guards = (export.get("quality") or {}).get("key_guardrails") or []
        return guards[0] if guards else ctx["useful_context_finding"]
    return ctx.get("notes") or ""


def result_card(entry, title, condition, body, target=None, *, heading_id=""):
    eid = entry["event_id"]
    date = entry["event_date"]
    heading = f"### {title}" + (f" {{#{heading_id}}}" if heading_id else "")
    return ['<article class="evaluation-finding">', "", heading, "",
            *body, f'<p class="evaluation-card-source"><a href="#{target or eid}">{date} event</a>'
            + (f' · {escape(condition)}' if condition else '') + '</p>', "", '</article>', ""]


def _finding_cards(entry, export, condition, profiles, *, only_lane=None):
    cards = []
    for section in export.get("welp_sections") or []:
        if section.get("section") == "runtime-performance":
            continue
        lane = "agentic" if section.get("section") in {"agentic", "agentic-readiness"} else "capability"
        if only_lane and lane != only_lane:
            continue
        units = section.get("units") or []
        coverage = scored_coverage(section)
        title = section_title(section, entry)
        version = (section.get("methodology") or "").partition("/")[2]
        # Keep the existing fragment for links to the formerly suffixed heading.
        heading_id = re.sub(r"[^a-z0-9]+", "-", f"{title} {version}".lower()).strip("-") if version else ""
        if (score := section.get("objective_benchmark")):
            benchmark, _, revision = (score.get("methodology") or "").partition("/")
            if benchmark == "helicopterbench" and revision:
                title = f"{title} v{revision}"
            body = [f"**{_objective_headline(score)}**", ""]
        elif coverage and units:
            passed, failed, scored, unscored = coverage
            body = outcome_panel(Counter(PASS=passed, FAIL=failed), f"{scored} scored capability checks")
            if note := outside_scored(section, units, unscored):
                body.extend([note, ""])
        elif units:
            body = outcome_panel(unit_outcomes(units), f"{len(units)} recorded units")
        else:
            continue
        if limits := unit_limits(section):
            body.extend([limits + ".", ""])
        scope = condition
        if (pid := section.get("profile_id")) and pid != entry["profile_id"]:
            gpu = _gpu_short((profiles.get(pid) or {}).get("hardware_scope"))
            scope = f"{gpu or 'GPU not recorded for this profile'} · Profile {pid}"
        cards.append((lane, result_card(entry, title, scope, body, heading_id=heading_id)))
    if not only_lane and not cards and not admission_facts(export.get("context") or {}):
        summary = (entry.get("headline") or (export.get("quality") or {}).get("constrained_result"))
        if not summary and measurements_present(export):
            summary = "Deployment measurements, not capability scores."
        if summary:
            cards.append(("overview", result_card(entry, event_title(entry, export), condition, [summary, ""])))
    return cards


def event_result_brief(entry, export, context_summary):
    lines = []
    for section in export.get("welp_sections") or []:
        title = section_title(section, entry)
        units = section.get("units") or []
        coverage = scored_coverage(section)
        if (score := section.get("objective_benchmark")):
            text = _objective_headline(score)
        elif section.get("section") == "runtime-performance":
            text = f"{len(units)} recorded workloads; deployment measurements only"
        elif coverage:
            passed, failed, scored, unscored = coverage
            text = f"{passed} PASS · {failed} FAIL · {scored} scored"
            if note := outside_scored(section, units, unscored):
                text += f". {note}"
        elif units:
            text = outcome_text(unit_outcomes(units)) + f" · {len(units)} recorded"
        else:
            continue
        lines.append(f"<li><strong>{escape(title)}:</strong> {escape(text)}</li>")
        if limits := unit_limits(section):
            lines.append(f'<li class="evaluation-brief-note">{escape(limits)}.</li>')
        if (section.get("advancement") or {}).get("decision") == "EXPLORATORY":
            lines.append('<li class="evaluation-brief-note">Exploratory result.</li>')
        if failures := failure_categories(section):
            notes = " · ".join(f"{name} {n} FAIL" for name, n in failures)
            lines.append(f'<li class="evaluation-brief-note">{escape(notes)}</li>')
    if not lines:
        summary = (short_context(export) or entry.get("headline") or
                   (export.get("quality") or {}).get("constrained_result"))
        if summary:
            lines.append(f"<li>{escape(summary)}</li>")
    if context_summary:
        lines.append(f'<li class="evaluation-brief-note">{escape(context_summary)}</li>')
    return lines


def _caption_scope(lines, scope):
    source = f'<span class="lab-chart-source">{chart_text(scope)}</span>'
    return [line.replace("</figcaption>", f"{source}</figcaption>")
            if line.startswith("<figcaption>") and 'class="lab-chart-source"' not in line else line
            for line in lines]


def section_results(export, entry, fmt, opening_chart):
    sections = export.get("welp_sections") or []
    if not sections:
        return []
    lines = ["#### Section results", ""]
    next_measurement = f'{entry["event_id"]}-measurements' if not export.get("performance") else ""
    for section in sections:
        lines.extend([f"##### {fmt(section.get('section'))} ({fmt(section.get('methodology'))})", ""])
        pid = section.get("profile_id")
        if pid and pid != entry["profile_id"]:
            lines.extend([f"Tested profile: `{pid}`.", ""])
        anchor = next_measurement if (section.get("performance_observations") or
                                      section.get("performance_summary")) else ""
        if not pid or pid == entry["profile_id"]:
            gpu = (export.get("hardware") or {}).get("gpu") or entry.get("hardware")
            scope = f'{entry["event_date"]} · {_gpu_short(gpu) or "GPU not recorded"}'
        else:
            scope = f'{entry["event_date"]} · Profile {pid}; see tested configurations'
        lines.extend([*_caption_scope(section_lines(section, anchor, opening_chart), scope), ""])
        if anchor:
            next_measurement = ""
    for deferred in export.get("excluded_sections") or []:
        lines.extend([f"**Outside accepted scope: {fmt(deferred.get('section'))}** "
                      f"({fmt(deferred.get('methodology'))}). {fmt(deferred.get('reason'))}", ""])
    return lines


def review_scope_lines(export):
    acceptance = export.get("scientific_acceptance") or {}
    if acceptance.get("decision") == "HUMAN_ACCEPTED":
        return ["**Scientific review:** Accepted for the recorded sections on this tested "
                "configuration. The original review and its publication decision at the time "
                "are preserved under Technical evidence.", ""]
    return []


def _event_header(entry, export, label, context_summary, narrative):
    """The visible directory card and immutable report link for an event."""
    eid, date = entry["event_id"], entry["event_date"]
    lines = [f'<article class="evaluation-event" id="{eid}">',
             '<div class="evaluation-event-summary">',
             '<div class="evaluation-event-identity">',
             f'<time datetime="{date}">{date}</time>',
             f'<h3><a href="#{eid}">{escape(event_title(entry, export))}</a></h3>',
             f'<p class="evaluation-condition">{escape(label)}</p>']
    if len(event_gpu_labels(entry, export)) > 1 and (scope := entry.get("hardware")):
        lines.append(f'<p class="evaluation-condition">Recorded hardware scope: {escape(scope)}</p>')
    lines.append('</div>')
    brief = event_result_brief(entry, export, context_summary)
    notes = []
    if limit := deployment_limit(narrative):
        notes.append(f'<p><strong>Deployment limit:</strong> {escape(limit)}</p>')
    if narrative:
        review = False
        for line in narrative:
            if line.startswith("## "):
                review = line.casefold().startswith("## blinded-review reconciliation:")
            if review and line.startswith("- ") and not re.search(r"\b[a-f0-9]{40,64}\b", line):
                notes.append(f'<p class="evaluation-brief-note">{escape(line[2:])}</p>')
    for section in export.get("welp_sections") or []:
        for unit, erratum in (section.get("scoring_errata") or {}).items():
            recorded = erratum.get("original_outcome")
            checked = erratum.get("source_oracle_outcome")
            notes.append(f'<p><strong>Scoring erratum:</strong> {escape(unit)} · '
                         f'Recorded {escape(str(recorded))}; source check {escape(str(checked))}. '
                         'Original totals unchanged.</p>')
    if brief or notes:
        lines.append('<div class="evaluation-event-brief">')
        if brief:
            lines.extend(['<ul>', *brief, '</ul>'])
        lines.extend([*notes, '</div>'])
    links = []
    if ev_url := (entry.get("canonical_evidence") or {}).get("url"):
        links.append(f'<a href="{escape(ev_url)}">Original report</a>')
    if report_page := entry.get("report_page"):
        report_url = f"/{report_page[:-3]}/" if report_page.endswith(".md") else report_page
        links.append(f'<a href="{escape(report_url)}">Long-form report</a>')
    if measurements_present(export):
        links.append(f'<a href="#{eid}-measurements">Measurements</a>')
    urls = entry.get("profile_metadata_urls") or {}
    for pid in entry.get("related_profile_ids") or []:
        if urls.get(pid):
            links.append(f'<a href="{escape(urls[pid])}">Related profile: {escape(pid)}</a>')
        else:
            links.append(f'<span>Related profile: {escape(pid)}</span>')
    if links:
        lines.extend(['<div class="evaluation-event-links">', *links, '</div>'])
    lines.extend(['</div>', ""])
    if entry["publication_state"] == "published":
        citation = f'{event_title(entry, export)} ({date}). Event: {eid}. Configuration: {entry["profile_id"]}.'
        if ev_url:
            citation += f' Original evidence: {ev_url}.'
        lines.extend([f'<details class="publication-citation" id="{eid}-citation">',
                      '<summary>Cite this event</summary>',
                      f'<p data-citation-text>{chart_text(citation)}</p>',
                      f'<p><a href="#{eid}" data-citation-permalink>Permanent event link</a></p>',
                      '<button type="button" data-copy-citation hidden>Copy citation</button>',
                      '<span role="status" data-copy-status></span>',
                      '</details>', ""])
    return lines


def event_metadata(entry, full_profile_name, fmt):
    body = [f'#### {entry["event_date"]}: {fmt(entry.get("event_title"))}', "",
            *([("Historical event note, not current publication status: "
                if "DEFERRED_BY_OWNER" in entry["event_kicker"] else "") + fmt(entry["event_kicker"]), ""]
              if entry.get("event_kicker") else []),
            f'Configuration: {full_profile_name} · `{entry["profile_id"]}`.', ""]
    for key, label in (("evidence_maturity", "Evidence maturity"), ("welp_status", "Recorded status")):
        if entry.get(key):
            body.append(f"- {label}: {entry[key]}")
    recorded = entry.get("welp") or {}
    if isinstance(recorded, dict) and recorded.get("snapshot"):
        body.append(f"- Methodology snapshot: `{recorded['snapshot'].strip()}`")
        if recorded.get("welp_commit"):
            body.append(f"- WELP commit: `{recorded['welp_commit']}`")
    if entry.get("report_title"):
        body.append(f'- Long-form report title: {entry["report_title"]}')
    return details_block("Event identity and recorded status", body)


def event_section_lines(entry, export, label, full_profile_name, fmt, narrative_body=None,
                        context_summary="", opening_chart=None, supplementary=None,
                        model_producer=None):
    export = export or {}
    header = _event_header(entry, export, label, context_summary, narrative_body)
    body = event_results(entry, export, narrative_body, fmt, opening_chart, model_producer)
    if supplementary:
        report_url = (entry.get("canonical_evidence") or {}).get("url", "")
        selected = []
        for title in ("Model/Core — capability outcomes", "Practical Context — measured prompt geometry",
                      "Advanced Coding — independent result"):
            selected.extend(supplementary.get(title, []))
        selected.extend(supplementary.get("Advanced Long Context — independent result")
                        or supplementary.get("Advanced Long Context — outcomes", []))
        if selected:
            body.extend([*details_block("Supplementary report findings",
                         _demote_headings(_dedupe_report_links(selected, report_url))), ""])
        header.extend(_demote_headings(_dedupe_report_links(
            supplementary["Deployment-specific limitations"], report_url), levels=2))
    body.extend([*event_metadata(entry, full_profile_name, fmt), ""])
    return [*header, *details_block("Results and evidence", body, css_class="evaluation-event-data"),
            "", '</article>', ""]


def event_results(entry, export, narrative_body, fmt, opening_chart, model_producer=None):
    """Render an event without replacing its authored or structured evidence."""
    lines: list[str] = []
    measurement_id = entry["event_id"] + "-measurements"
    perf = export.get("performance") or {}
    ctx = export.get("context") or {}
    context_graphs, plotted = context_charts(perf)
    gpu = (export.get("hardware") or {}).get("gpu") or entry.get("hardware")
    context_graphs = _caption_scope(context_graphs,
                                    f'{entry["event_date"]} · {_gpu_short(gpu) or "GPU not recorded"}')
    if context_graphs and perf.get("surface_note"):
        context_graphs[:0] = [f'<p class="lab-chart-note">{chart_text(perf["surface_note"])}</p>', ""]
    if narrative_body is not None:
        ev_url = (entry.get("canonical_evidence") or {}).get("url", "")
        narrative = _demote_headings(_dedupe_report_links(narrative_body, ev_url))
        lines.extend(section_results(export, entry, fmt, opening_chart))
        if perf:
            lines.extend([f'<a id="{measurement_id}"></a>', "", *legacy_performance(perf, plotted)])
        if context := context_lines(ctx, context_graphs):
            lines.extend([f'<a id="{entry["event_id"]}-context"></a>', "", *context])
        lines.extend([*details_block("Original narrative and provenance", narrative), ""])
        if provenance := structured_evidence(entry, export):
            lines.extend([*provenance, ""])
        return lines

    model = export.get("model") or {}
    artifact = export.get("artifact") or {}
    runtime = export.get("runtime") or {}
    hardware = export.get("hardware") or {}
    welp = export.get("welp") or {}
    quality = export.get("quality") or {}
    lmx = export.get("localmaxxing") or {}
    published = entry.get("publication_state") == "published"
    pending = (not published and
               (export.get("canonical_evidence") or {}).get("state") == "PENDING_HUMAN_GATE")
    date = entry.get("record_date") or export.get("publication_date") or ""

    if pending:
        proposed = (export.get("canonical_evidence") or {}).get("proposed_repo")
        lines.extend([
            "> **Evidence publication pending.** Canonical public evidence for this",
            "> record has not been published yet"
            + (f" (proposed repository: `{proposed}`)" if proposed else "") + ".",
            "> This section is a local derivative prepared ahead of publication; no",
            "> canonical evidence URL is claimed. The listed measurements come from",
            "> the accepted local WELP campaign named below.",
            "",
        ])

    verdict = ["#### WELP outcome", "",
               f'- **Outcome:** {fmt(welp.get("outcome"))}',
               f'- **Classification:** {fmt(welp.get("classification"))}']
    for key, label in (("artifact_classification", "Artifact classification"),
                       ("snapshot", "Methodology snapshot"), ("contract", "Classification contract")):
        if welp.get(key):
            verdict.append(f"- **{label}:** {welp[key]}")
    if published:
        verdict.extend(["", "Website publication: published."])
    elif pending:
        verdict.extend(["", "Website publication: evidence pending review."])
    verdict.extend(["", *review_scope_lines(export)])
    lines.extend([*details_block("Recorded verdict and review scope", verdict), ""])

    lines.extend(section_results(export, entry, fmt, opening_chart))
    if perf:
        lines.extend([f'<a id="{measurement_id}"></a>', "", *legacy_performance(perf, plotted)])
    if context := context_lines(ctx, context_graphs):
        lines.extend([f'<a id="{entry["event_id"]}-context"></a>', "", *context])

    highlights = [cap for cap in quality.get("capability_highlights") or []
                  if not _COUNT_HIGHLIGHT_RE.match(str(cap))]
    if highlights or quality.get("reliability_summary") or not export.get("welp_sections"):
        lines.extend(["#### Quality and capabilities", ""])
    if quality.get("constrained_result"):
        lines.append(f'- **Constrained result:** {quality["constrained_result"]}')
    lines.extend(f"- {cap}" for cap in highlights)
    if quality.get("reliability_summary"):
        lines.append(f'- **Reliability:** {quality["reliability_summary"]}')
    for guard in quality.get("key_guardrails") or []:
        lines.append(f"- {guard}")
    lines.append("")

    if lmx:
        lmx_lines = [f'- Status as recorded: {fmt(lmx.get("status"))}']
        if isinstance(lmx.get("canonical_context_tokens"), int):
            lmx_lines.append(f'- Canonical context: {lmx["canonical_context_tokens"]:,} tokens')
        if lmx.get("tok_s_out") is not None:
            lmx_lines.append(f"- tok/s out: {_num(lmx['tok_s_out'])}")
        if isinstance(lmx.get("ttft_ms"), (int, float)):
            lmx_lines.append(f"- TTFT: {_num(lmx['ttft_ms'])} ms")
        lmx_lines.append(f'- Submission reference: {fmt(lmx.get("submission_ref"))}')
        lmx_lines.append(f'- verifiedRun: {fmt(lmx.get("verified_run"), "null (not claimed)")}')
        if lmx.get("note"):
            lmx_lines.append(f"<p><small>{lmx['note']}</small></p>")
        if lmx.get("status") == "BLOCKED" and not lmx.get("submission_ref"):
            lines.extend([*details_block("LocalMaxxing record (as recorded)", lmx_lines), ""])
        else:
            lines.extend(["#### LocalMaxxing", "", *lmx_lines, ""])

    # Keep practical and model-card boundaries distinct from measurements.
    attribution: list[str] = []
    if isinstance(ctx.get("practical_default_tokens"), int):
        piece = f"context {ctx['practical_default_tokens']:,} default"
        if isinstance(ctx.get("guarded_tokens"), int):
            piece += f" / {ctx['guarded_tokens']:,} guarded"
        attribution.append(piece)
    if isinstance(ctx.get("useful_context_max_tokens"), int):
        attribution.append(
            f"useful context maximum {ctx['useful_context_max_tokens']:,} tokens")
    if isinstance(ctx.get("native_maximum_tokens"), int):
        attribution.append(f"native model-card maximum {ctx['native_maximum_tokens']:,} tokens")
    if isinstance(ctx.get("envelope_complete"), bool):
        attribution.append(f"envelope complete: {fmt(ctx['envelope_complete'])}")
    condition = profile_condition(export, entry["profile_id"])
    if not ctx.get("configured_capacity_tokens") and type(condition.get("context_capacity")) is int:
        attribution.append(f"configured capacity {condition['context_capacity']:,} tokens")
    if attribution:
        lines.extend(["**Context profile:** " + " · ".join(attribution) + ".", ""])
    for title, record in (("Runtime conditions", runtime), ("Hardware conditions", hardware)):
        if record.get("notes"):
            lines.extend([f"**{title}:** {record['notes']}", ""])
    provenance = structured_evidence(entry, export)
    if provenance:
        lines.extend(provenance)
        lines.append("")

    # ---- collapsed identity, runtime and context metadata ----
    detail: list[str] = [
        "#### Identity", "",
        "| Field | Value |", "|---|---|",
        f'| Profile identity | `{entry["profile_id"]}` |',
        f'| Model | {fmt(model.get("display_name"))} |',
        (f'| Producer (event record) | {fmt(model["producer"])} |' if model.get("producer")
         else f'| Producer (model catalog) | {fmt(model_producer)} |' if model_producer
         else '| Producer (event record) | Not recorded |'),
    ]
    if model.get("official_id"):
        detail.append(f'| Official model | {model["official_id"]}'
                      + (f' @ `{model["official_revision"]}`' if model.get("official_revision")
                         else "") + " |")
    detail.extend([
        f'| Tested artifact | {fmt(artifact.get("tested"))} |',
        f'| Precision | {fmt(artifact.get("precision"))} |',
    ])
    if artifact.get("sha256"):
        sha = artifact["sha256"]
        if re.fullmatch(r"[a-f0-9]{64}", str(sha)):
            detail.append(f"| Artifact SHA-256 | `{sha}` |")
        else:
            detail.append(f"| Artifact hash evidence | {sha} |")
    detail.extend([
        f'| Campaign | `{fmt(export.get("campaign"))}` |',
        f"| Record date | {date} |", "",
        "#### Runtime and hardware", "",
        "| Field | Value |", "|---|---|",
        f'| Engine | {fmt(_runtime_values(runtime)[0])}'
        + (f' {_runtime_values(runtime)[1]}' if _runtime_values(runtime)[1] else "") + " |",
    ])
    for key in ("tag", "commit", "build", "backend"):
        if runtime.get(key):
            detail.append(f"| Runtime {key} | `{runtime[key]}` |")
    if hardware.get("machine") or hardware.get("gpu"):
        gpu = fmt(hardware.get("gpu"))
        machine = hardware.get("machine")
        detail.append(f'| Hardware | {f"{machine} ({gpu})" if machine else gpu} |')
    if runtime.get("notes"):
        detail.append(f'| Runtime notes | {runtime["notes"]} |')
    if hardware.get("notes"):
        detail.append(f'| Hardware notes | {hardware["notes"]} |')
    if ctx:
        detail.extend(["", "#### Context profile", "",
                       "| Field | Value |", "|---|---|",
                       f'| Practical default | {fmt(ctx.get("practical_default_tokens"))} tokens |',
                       f'| Guarded context | {fmt(ctx.get("guarded_tokens"))} tokens |'])
        if isinstance(ctx.get("useful_context_max_tokens"), int):
            detail.append(f'| Useful context maximum '
                          f'| {ctx["useful_context_max_tokens"]:,} tokens |')
        detail.extend([
            f'| Native model-card maximum | {fmt(ctx.get("native_maximum_tokens"))} tokens |',
            f'| Model-card envelope complete | {fmt(ctx.get("envelope_complete"))} |',
            f'| Native maximum disposition | {fmt(ctx.get("native_maximum_disposition"))} |',
        ])
        if ctx.get("notes"):
            detail.extend(["", f"<p><small>{chart_text(ctx['notes'])}</small></p>"])
    lines.extend(details_block(
        "Full tested identity, runtime and context details (exact hashes, versions "
        "and configuration)",
        detail, css_class="lab-findings-configs"))
    lines.append("")
    return lines


# ---------------------------------------------------------------------------
# page assembly
# ---------------------------------------------------------------------------

def render_findings_first_page(*, model, entries, entries_sorted, profile_ids,
                               profile_events, cls_event, ctx_event, rec_event, latest,
                               exports, catalog_weight, shared_for_model=None,
                               profiles=None, fmt, anchor_link, event_body,
                               editorial_presentation) -> str:
    """Findings-first presentation for one model page (same outputs contract as
    sync_labs.render_model_page: one deterministic Markdown page string)."""
    mid = model["model_id"]
    display = model["display_name"]
    labels = profile_short_labels(entries, exports, profiles)
    profile_names = {e["profile_id"]: e.get("profile_name") for e in entries}
    for pid, profile in (profiles or {}).items():
        profile_names.setdefault(pid, profile.get("profile_display_name"))
    profiles = profiles or {}
    profile_entries = {
        pid: sorted(events, key=lambda e: (e["event_date"], e["slug"]), reverse=True)
        for pid, events in profile_events.items()
    }
    published_profiles = dict.fromkeys(e["profile_id"] for e in entries_sorted
                                       if e["publication_state"] == "published")
    artifacts = {
        pid: _published_artifact(events, exports, profiles.get(pid, {}), pid)
        for pid, events in profile_entries.items()
        if any(e["publication_state"] == "published" for e in events)
    }
    recommended_id = (model.get("current_state") or {}).get("recommended_profile_id")
    catalog_profile = next((pid for pid in (recommended_id, *published_profiles)
                            if pid in published_profiles and artifacts[pid]), None)
    conditions = {
        e["event_id"]: event_conditions(e, exports.get(e["slug"]) or {},
                                        profiles.get(e["profile_id"], {}),
                                        labels.get(e["profile_id"], e["profile_id"]))
        for e in entries
    }
    by_id = {e["event_id"]: e for e in entries}
    state = model.get("current_state") or {}
    core = by_id.get(state.get("capabilities"))
    primary = core or by_id.get(state.get("practical-use")) or cls_event
    contrast = by_id.get(state.get("agent-backend")) or by_id.get(state.get("specialized"))
    selected = {e["event_id"]: e for e in (primary, contrast) if e}
    measured_context = next((e for e in entries_sorted if admission_facts(
        (exports.get(e["slug"]) or {}).get("context") or {})), None)
    narratives = {e["event_id"]: event_body(e, exports).rstrip().splitlines()
                  for e in entries if e.get("authoring") != "generated"}
    supplements = {e["event_id"]: supplementary_report_sections(event_body(e, exports).splitlines())
                   for e in entries if e.get("authoring") == "generated" and e.get("event_body")}
    single_context = (model.get("context_summary") or "") if len(entries) == 1 and ctx_event else ""
    # Omit registry digests that serialize field names instead of a short finding.
    if len(single_context) > 280 or "practical_default_tokens:" in single_context:
        single_context = ""
    single_limit = deployment_limit(narratives.get(entries[0]["event_id"])) if len(entries) == 1 else ""
    if not selected:
        finding = next((e for e in entries_sorted
                        if set(e.get("evidence_scope") or ()) - {"performance", "serving-profile"}),
                       latest)
        selected[finding["event_id"]] = finding
    guard_sources: dict[str, list[dict[str, Any]]] = {}
    errata = []
    for entry in entries_sorted:
        export = exports.get(entry["slug"]) or {}
        for guard in (export.get("quality") or {}).get("key_guardrails") or []:
            guard_sources.setdefault(guard, []).append(entry)
        for section in export.get("welp_sections") or []:
            for unit, erratum in (section.get("scoring_errata") or {}).items():
                errata.append((entry, section, unit, erratum))

    desc = f"Tested configurations, results, and original evidence for {display}."

    lines: list[str] = []
    lines.extend(["+++", f'title = {json.dumps(display, ensure_ascii=False)}', f"description = {json.dumps(desc, ensure_ascii=False)}",
                  'template = "lab_model.html"', f"weight = {catalog_weight}", "",
                  "[extra]", 'kind = "model"', f'model_id = "{mid}"',
                  f'vendor = {json.dumps(fmt(model.get("vendor")), ensure_ascii=False)}',
                  'findings_first = true'])
    if cls_event:
        lines.append(f'classification = "{fmt(cls_event.get("welp_status"))}"')
    if rec_event and recommended_id:
        lines.append(f'recommended_profile_id = "{rec_event["profile_id"]}"')
        lines.append(f'recommended_profile_name = {json.dumps(fmt(rec_event.get("profile_name")), ensure_ascii=False)}')
    if catalog_profile:
        lines.append(f'catalog_artifact = {json.dumps(artifacts[catalog_profile], ensure_ascii=False)}')
        lines.append(f'catalog_profile_id = "{catalog_profile}"')
        if catalog_profile == recommended_id:
            lines.append("catalog_profile_recommended = true")
    ctx_export = exports.get(ctx_event["slug"]) if ctx_event else None
    if ctx_export and isinstance(ctx_export.get("context"), dict):
        c = ctx_export["context"]
        if isinstance(c.get("practical_default_tokens"), int):
            practical = f"{c['practical_default_tokens']:,} default"
            if isinstance(c.get("guarded_tokens"), int):
                practical += f" / {c['guarded_tokens']:,} guarded"
            lines.append(f'practical_context = "{practical} tokens"')
    lines.extend([f"profile_count = {len(profile_ids)}",
                  f"event_count = {len(entries)}",
                  f'latest_evidence_date = {latest["event_date"]}'])
    opening_condition = len(profile_ids) == 1 and len(set(conditions.values())) == 1
    if opening_condition:
        lines.append("opening_condition = " + json.dumps(conditions[latest["event_id"]], ensure_ascii=False))
    lines.extend(["+++", ""])

    # Reader-facing results reuse the existing findings, grouped by subject.
    overview_cards, capability_cards, agentic_cards, context_cards = [], [], [], []
    finding_groups = {"overview": overview_cards, "capability": capability_cards, "agentic": agentic_cards}
    for eid, entry in selected.items():
        for lane, card in _finding_cards(entry, exports.get(entry["slug"]) or {}, conditions[eid], profiles):
            finding_groups[lane].extend(card)
    if single_context:
        capacity = ((ctx_export or {}).get("context") or {}).get("configured_capacity_tokens")
        body = [f"**{capacity:,} tokens configured**", ""] if type(capacity) is int else []
        context_cards.extend(result_card(ctx_event, "Context", conditions[ctx_event["event_id"]],
                                         [*body, single_context, ""]))
    elif measured_context:
        eid = measured_context["event_id"]
        export = exports[measured_context["slug"]]
        (label, value), *_ = admission_facts(export["context"])
        context_cards.extend(result_card(measured_context, "Context admission", conditions[eid],
                                         [f"**{value:,} tokens** · {label.lower()}.", "",
                                          short_context(export), ""], f"{eid}-context"))
    lead_events = [*selected.values(), *(e for e in entries_sorted if e["event_id"] not in selected)]
    if not agentic_cards:
        for entry in lead_events[len(selected):]:
            if entry["publication_state"] != "published":
                continue
            cards = _finding_cards(entry, exports.get(entry["slug"]) or {},
                                   conditions[entry["event_id"]], profiles, only_lane="agentic")
            if cards:
                for _, card in cards:
                    agentic_cards.extend(card)
                break
    performance = _performance_highlight(lead_events, exports, conditions)
    external = [e for e in entries_sorted if e["publication_state"] == "published"
                and e["event_type"] == "benchmark-only" and "localmaxxing" in (e.get("evidence_scope") or ())]
    lines.extend([
        '<nav class="evaluation-jumps" aria-label="On this evaluation page">',
        '<a href="#current-state">Overview</a>',
        *(['<a href="#evaluation-capabilities">Capabilities</a>'] if capability_cards else []),
        *(['<a href="#evaluation-performance">Performance</a>'] if performance else []),
        *(['<a href="#evaluation-context">Context</a>'] if context_cards else []),
        *(['<a href="#evaluation-agentic">Agentic evaluation</a>'] if agentic_cards else []),
        *(['<a href="#evaluation-benchmarks">External benchmarks</a>'] if external else []),
        '<a href="#tested-profiles">Configurations</a>',
        *(['<a href="#limitations">Limitations</a>'] if guard_sources or errata else []),
        '<a href="#testing-history">Event history</a>',
        '<a href="#canonical-evidence">Evidence</a>',
        '</nav>', "",
        '<a id="current-state"></a><a id="findings"></a>', "", "## Overview {#at-a-glance}", "",
        "Findings apply to the named deployment and evidence date.", "",
    ])
    # Editorial takeaway for this accepted WELP event, not the separate speed run.
    spark_event = "spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28"
    if mid == "spark-x2.6-4b" and any(
        entry["event_id"] == spark_event and entry["publication_state"] == "published"
        for entry in entries_sorted
    ):
        lines.extend([
            "**Key finding:** On the RTX 5070 with Q4_K_M and thinking on, Spark passed all "
            "3 Advanced Reasoning checks and generated 104.8–107.1 tokens per second on the longer "
            "workload. The shorter workload timed out on all 3 attempts without usable output. "
            f"[See the WELP run and tested settings.](#{spark_event})",
            "",
        ])
    if overview_cards:
        lines.extend(['<div class="evaluation-findings">', "", *overview_cards, '</div>', ""])
    if single_limit:
        lines.extend([f"**Deployment limit:** {single_limit}", ""])
    if cls_event:
        lines.append(f'- **Model classification: {fmt(cls_event.get("welp_status"))}** '
                     f"· [{cls_event['event_date']} event](#{cls_event['event_id']}) · "
                     f"{conditions[cls_event['event_id']]}.")
    if rec_event and recommended_id:
        lines.append(f'- **Recommended configuration:** '
                     f'[{fmt(rec_event.get("profile_name"))}](#{rec_event["event_id"]}) · '
                     f'{rec_event["event_date"]} · {conditions[rec_event["event_id"]]}.')
    if ctx_export and isinstance(ctx_export.get("context"), dict) \
            and isinstance(ctx_export["context"].get("practical_default_tokens"), int):
        c = ctx_export["context"]
        practical = f"{c['practical_default_tokens']:,} default"
        if isinstance(c.get("guarded_tokens"), int):
            practical += f" / {c['guarded_tokens']:,} guarded"
        lines.append(f'- **Practical context:** {practical} tokens · '
                     f"[{ctx_event['event_date']} event](#{ctx_event['event_id']}) · "
                     f"{conditions[ctx_event['event_id']]}.")
    lines.append("")
    lines.append("")
    if capability_cards:
        lines.extend(["## Capabilities {#evaluation-capabilities}", "",
                      '<div class="evaluation-findings">', "", *capability_cards, '</div>', ""])
    opening_chart = None
    for entry in selected.values():
        export = exports.get(entry["slug"]) or {}
        for section in export.get("welp_sections") or []:
            if section.get("profile_id", entry["profile_id"]) != entry["profile_id"]:
                continue
            title = f"{section_title(section, entry)}: scored outcomes by category"
            source = f'{entry["event_date"]} · {conditions[entry["event_id"]]}'
            if chart := section_category_chart(section, title, source):
                lines.extend(['<a id="capability-chart"></a>', "", *chart])
                opening_chart = section
                break
        if opening_chart is not None:
            break

    if performance:
        lines.extend(["## Performance {#evaluation-performance}", "", *performance])
    if context_cards:
        lines.extend(["## Context {#evaluation-context}", "",
                      '<div class="evaluation-findings">', "", *context_cards, '</div>', ""])
    if agentic_cards:
        lines.extend(["## Agentic evaluation {#evaluation-agentic}", "",
                      '<div class="evaluation-findings">', "", *agentic_cards, '</div>', ""])
    if external:
        lines.extend(["## External benchmarks {#evaluation-benchmarks}", "",
                      "LocalMaxxing tests inference speed separately from WELP evaluations.", ""])
        for entry in external:
            eid = entry["event_id"]
            lines.append(f"- [LocalMaxxing run evidence ({entry['event_date']})](#{eid}) · {conditions[eid]}.")
        lines.append("")

    # One directory; the historical section fragments still land here.
    lines.extend(['<a id="testing-history"></a><a id="event-results"></a>'
                  '<a id="chronology"></a><a id="event-history"></a>', "", "## Event history {#event-browser}", "",
                  "Open an event for its full results, test conditions and original evidence.", "",
                  '<div class="evaluation-events">', ""])
    result_order = ([core] + [e for e in entries_sorted if e != core]) if core else entries_sorted
    for entry in result_order:
        eid = entry["event_id"]
        lines.extend(event_section_lines(
            entry, exports.get(entry["slug"]), conditions[eid],
            fmt(profile_names.get(entry["profile_id"]), default=entry["profile_id"]),
            fmt, narrative_body=narratives.get(eid),
            context_summary=single_context if entry == ctx_event else "",
            opening_chart=opening_chart, supplementary=supplements.get(eid),
            model_producer=model.get("vendor")))
    lines.extend(['</div>', ""])

    # ---- source-attributed limitations; no empty boilerplate section ----
    if guard_sources or errata:
        lines.extend(['<a id="limitations"></a>', "", "## Limitations and errata", ""])
        for entry, section, unit, erratum in errata:
            title = entry.get("event_title") or entry["event_id"]
            lines.append(
                f"- **Scoring erratum: `{unit}` ({section['methodology']}).** "
                f"Recorded outcome: **{fmt(erratum.get('original_outcome'))}**; "
                f"pinned source check: **{fmt(erratum.get('source_oracle_outcome'))}**. "
                f"Original outcomes and totals are unchanged. "
                f"[{title} ({entry['event_date']})](#{entry['event_id']}).")
        for guard, sources in guard_sources.items():
            if len(sources) == 1:
                source = sources[0]
                title = source.get("event_title") or source["event_id"]
                lines.append(f"- {guard} [{title} ({source['event_date']})](#{source['event_id']}).")
            else:
                lines.append(f"- {guard} ({len(sources)} events)")
        shared_guards = [(guard, sources) for guard, sources in guard_sources.items()
                         if len(sources) > 1]
        if shared_guards:
            links = []
            for guard, sources in shared_guards:
                links.extend([f"**{guard}**", "",
                              *(f"- {anchor_link(source)}" for source in sources), ""])
            lines.extend(["", *details_block("Sources for recurring guardrails", links)])
        lines.append("")

    # ---- compact tested configurations ----
    lines.extend(['<a id="tested-profiles"></a>', "", "## Tested configurations", "",
                  "Expand a configuration to see its settings and related events.", "",
                  '<div class="evaluation-configurations">', ""])
    for pid in profile_ids:
        pevents = profile_entries[pid]
        first = pevents[0]
        registry_profile = (profiles or {}).get(pid) or {}
        own = [e for e in pevents if e["profile_id"] == pid]
        status_source = own[0] if own else first
        status = registry_profile.get("status") or status_source.get("profile_status")
        export = next((exports[e["slug"]] for e in own if e["slug"] in exports), {})
        full_name = (registry_profile.get("profile_display_name")
                     or (own[0].get("profile_name") if own else None)
                     or first.get("profile_name") or pid)
        body: list[str] = [
            f"- Full profile name: {fmt(full_name)}.",
            f"- Profile identity: `{pid}`.",
            *([f"- Status: {status}."] if status else []),
        ]
        if registry_profile.get("deployment_topology"):
            body.append(f"- Deployment topology (as recorded): "
                        f"{registry_profile['deployment_topology']}")
        if registry_profile.get("artifact"):
            body.append(f"- Artifact (as recorded): {registry_profile['artifact']}")
        artifact = (export or {}).get("artifact") or {}
        if artifact.get("revision"):
            body.append(f"- Artifact revision: {artifact['revision']}.")
        if artifact.get("format"):
            body.append(f"- Artifact format: {artifact['format']}.")
        runtime = (export or {}).get("runtime") or {}
        rt_engine, rt_version = _runtime_values(runtime, registry_profile)
        if rt_engine:
            body.append(f"- Runtime (as recorded): {rt_engine}"
                        + (f" {rt_version}" if rt_version else "") + ".")
        hardware = (export or {}).get("hardware") or {}
        if hardware.get("machine") or hardware.get("gpu"):
            gpu = fmt(hardware.get("gpu"))
            machine = hardware.get("machine")
            body.append(f"- Hardware (as recorded): "
                        f"{f'{machine} ({gpu})' if machine else gpu}.")
        condition = profile_condition(export, pid)
        if condition:
            sampling = condition.get("sampling") or {}
            if sampling:
                rendered = ", ".join(f"{k} {sampling[k]}" for k in sorted(sampling))
                body.append(f"- Sampling (as recorded): {rendered}.")
            reasoning = condition.get("reasoning") or {}
            if reasoning.get("arm"):
                body.append(f"- Reasoning arm: {reasoning['arm']}.")
            if isinstance(condition.get("context_capacity"), int):
                body.append(f"- Configured capacity: "
                            f"{condition['context_capacity']:,} tokens.")
        metadata_url = (first.get("profile_metadata_urls") or {}).get(pid)
        if metadata_url:
            body.append(f"- [Profile Metadata]({metadata_url})")
        body.extend(["", "Events on this configuration:", ""])
        for e in pevents:
            body.append(f"- {anchor_link(e)}; status: {fmt(e.get('welp_status'))}")
        context = export.get("context") or {}
        capacity = condition.get("context_capacity", context.get("configured_capacity_tokens"))
        reasoning = (condition.get("reasoning") or {}).get("arm")
        backend = runtime.get("backend")
        rt_label = _runtime_short(rt_engine, rt_version)
        if backend and rt_label and backend.casefold() not in rt_label.casefold():
            rt_label += f" ({backend})"
        summary = " · ".join(filter(None, (
            artifacts.get(pid) or "Artifact not recorded", rt_label,
            _gpu_short(hardware.get("gpu") or registry_profile.get("hardware_scope")),
            f"{capacity:,}-token configured capacity" if type(capacity) is int else "",
            f"reasoning {reasoning}" if reasoning else "",
            f"{len(pevents)} event{'s' if len(pevents) != 1 else ''}",
        )))
        recommended = " · Recommended" if pid == recommended_id else ""
        lines.extend(details_block(
            f'{escape(full_name)}{recommended}<small>{escape(summary)}</small>',
            body, css_class="lab-findings-configs"))
        lines.append("")

    lines.extend(['</div>', ""])

    # ---- collapsible technical provenance ----
    lines.extend(['<a id="canonical-evidence"></a><a id="technical-provenance"></a>', "",
                  "## Technical evidence", "",
                  "Acceptance records, source pins and provenance for the results above.", ""])
    tree_urls = sorted({e.get("model_evidence_url") for e in entries_sorted
                        if e.get("model_evidence_url")})
    for tree in tree_urls:
        lines.extend([f"[Model evidence tree (GitHub)]({tree})", ""])
    for entry in entries_sorted:
        export = exports.get(entry.get("slug") or "")
        body = []
        if export:
            evidence = export.get("canonical_evidence") or {}
            welp = export.get("welp") or {}
            acceptance = export.get("scientific_acceptance") or {}
            if export.get("campaign"):
                body.append(f"- Campaign: `{export['campaign']}`")
            if export.get("disposition"):
                disposition = export["disposition"]
                if export.get("publication_date"):
                    disposition += f"; publication date {export['publication_date']}"
                body.append(f"- Export disposition: {disposition}")
            if evidence.get("url"):
                body.append(f"- Canonical citation (immutable commit/path pin): "
                            f"`{evidence['url']}`")
            for key, title in (("snapshot", "Methodology snapshot"),
                               ("contract", "Classification contract"),
                               ("rule", "Classification rule"),
                               ("review_adjudication", "Review adjudication"),
                               ("setup_revalidation", "Setup revalidation")):
                if welp.get(key):
                    body.append(f"- {title}: {welp[key]}")
            if acceptance:
                body.append(f"- Scientific acceptance: schema {acceptance.get('schema')}, "
                            f"decision {acceptance.get('decision')}"
                            + (f", reviewed {acceptance['reviewed_at']}"
                               if acceptance.get("reviewed_at") else ""))
            if acceptance.get("basis"):
                body.append("- Historical acceptance basis (including publication scope at the time, "
                            f"not current site status): {acceptance['basis']}")
            if acceptance.get("review_source_sha256"):
                body.append(f"- Review source SHA-256: "
                            f"`{acceptance['review_source_sha256']}`")
            manifests = acceptance.get("section_manifests") or {}
            if manifests:
                body.append("")
                body.append("| Section | Manifest SHA-256 |")
                body.append("|---|---|")
                for name, manifest in sorted(manifests.items()):
                    body.append(f"| {name} | `{manifest}` |")
                body.append("")
            artifact = export.get("artifact") or {}
            if artifact.get("revision"):
                body.append(f"- Artifact revision: {artifact['revision']}")
            if artifact.get("format"):
                body.append(f"- Artifact format: {artifact['format']}")
            runtime = export.get("runtime") or {}
            if runtime.get("backend"):
                body.append(f"- Runtime backend: {runtime['backend']}")
            identity = export.get("identity") or {}
            if identity:
                body.append("- Export identity: " + ", ".join(
                    f"{k} `{identity[k]}`" for k in sorted(identity) if identity[k]))
            source = entry.get("source") or {}
            if source:
                pin = (f"{source.get('kind')} {source.get('repo', '')}"
                       + (f" @ `{source['ref']}`" if source.get("ref") else "")
                       + (f" path {source['path']}" if source.get("path") else "")
                       + (f" sha256 `{source['sha256']}`" if source.get("sha256") else ""))
                body.append(f"- Export source pin: {pin.strip()}")
                if source.get("url"):
                    body.append(f"- Source URL: `{source['url']}`")
            note = (entry.get("publication_provenance") or {}).get("note")
            if note:
                body.append("")
                body.append(f"<p><small>Historical publication provenance note (as recorded): "
                            f"{chart_text(note)}</small></p>")
        if body:
            lines.extend(details_block(
                f"Event provenance: {entry['event_date']} "
                f"{escape(event_title(entry, export))}",
                body, css_class="lab-findings-provenance"))
            lines.append("")

    legacy_sources = {
        (source["repo"], source["commit"], source["path"])
        for e in entries for source in e.get("legacy_sources", [])
    }
    if legacy_sources:
        lines.extend(["### Legacy provenance", ""])
        for repo, commit, path in sorted(legacy_sources):
            lines.append(f"- [{repo} @ `{commit}`](https://github.com/{repo}/blob/{commit}/{path})")
        lines.append("")

    if shared_for_model:
        lines.extend([
            "## Shared comparison events", "",
            "This model appears in shared multi-model comparisons. Each report is "
            "stored once in WumboLabs/evaluations/shared-events/; the model's "
            "measured entries remain attributed to the same historical event:", "",
        ])
        for s in sorted(shared_for_model,
                        key=lambda x: (x["entry"]["event_date"], x["entry"]["slug"])):
            e = s["entry"]
            note = s.get("note")
            shared_url = (e.get("canonical_evidence") or {}).get("url", "")
            # Own-model events already carry their single full-report link in
            # the event result above; only foreign-model events need the link
            # repeated here.
            link = ""
            if e.get("model_id") != mid and shared_url:
                link = f" [Canonical evidence / full report]({shared_url})"
            lines.append(f"- {anchor_link(e)}"
                         + (f": {note}" if note else "")
                         + link)
        lines.append("")

    while lines and lines[-1] == "":
        lines.pop()
    return editorial_presentation("\n".join(lines) + "\n")

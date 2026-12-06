+++
title = "Grug 12B"
description = "Tested configurations, results, and original evidence for Grug 12B."
template = "lab_model.html"
weight = 58

[extra]
kind = "model"
model_id = "grug-12b"
vendor = "kai-os"
findings_first = true
recommended_profile_id = "grug-12b-llamacpp-q4km"
recommended_profile_name = "llama.cpp Q4_K_M"
catalog_artifact = "kai-os/Grug-12B-GGUF Q4_K_M"
catalog_profile_id = "grug-12b-llamacpp-q4km"
catalog_profile_recommended = true
profile_count = 1
event_count = 2
latest_evidence_date = 2026-07-04
opening_condition = "RTX 5070 · llama.cpp"
+++

<nav class="evaluation-jumps" aria-label="On this evaluation page">
<a href="#current-state">Overview</a>
<a href="#tested-profiles">Configurations</a>
<a href="#testing-history">Event history</a>
<a href="#canonical-evidence">Evidence</a>
</nav>

<a id="current-state"></a><a id="findings"></a>

## Overview {#at-a-glance}

Findings apply to the named deployment and evidence date.

<div class="evaluation-findings">

<article class="evaluation-finding">

### Honesty smoke + provenance refresh

Honesty smoke (2026-07-04) and provenance-refresh re-run (2026-07-24) for the Grug practical record.

<p class="evaluation-card-source"><a href="#grug-honesty-smoke-2026-07-04">2026-07-04 event</a> · RTX 5070 · llama.cpp</p>

</article>

</div>

- **Recommended configuration:** [llama.cpp Q4_K_M](#grug-lmx-speed-2026-07-04) · 2026-07-04 · RTX 5070 · llama.cpp.


<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="grug-lmx-speed-2026-07-04">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-07-04">2026-07-04</time>
<h3><a href="#grug-lmx-speed-2026-07-04">LMX speed run</a></h3>
<p class="evaluation-condition">RTX 5070 · llama.cpp</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>LMX local speed evidence: 69.24 tok/s out (llama.cpp Q4_K_M).</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/grug-12b/events/grug-lmx-speed-2026-07-04/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="grug-lmx-speed-2026-07-04-citation">
<summary>Cite this event</summary>
<p data-citation-text>LMX speed run (2026-07-04). Event: grug-lmx-speed-2026-07-04. Configuration: grug-12b-llamacpp-q4km. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/grug-12b/events/grug-lmx-speed-2026-07-04/REPORT.md.</p>
<p><a href="#grug-lmx-speed-2026-07-04" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `grug-12b-llamacpp-q4km`: llama.cpp Q4_K_M
- Evidence maturity: **BENCHMARK_ONLY**
- Evidence scope: performance
- Hardware: WumboJetsII (RTX 5070 12GB)

LMX local speed evidence: 69.24 tok/s out (llama.cpp Q4_K_M).

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-07-04: LMX speed run

Benchmark Only — LMX local speed

Configuration: llama.cpp Q4_K_M · `grug-12b-llamacpp-q4km`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LMX local speed)

</details>


</details>

</article>

<article class="evaluation-event" id="grug-honesty-smoke-2026-07-04">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-07-04">2026-07-04</time>
<h3><a href="#grug-honesty-smoke-2026-07-04">Honesty smoke + provenance refresh</a></h3>
<p class="evaluation-condition">RTX 5070 · llama.cpp</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Honesty smoke (2026-07-04) and provenance-refresh re-run (2026-07-24) for the Grug practical record.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/grug-12b/events/grug-honesty-smoke-2026-07-04/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="grug-honesty-smoke-2026-07-04-citation">
<summary>Cite this event</summary>
<p data-citation-text>Honesty smoke + provenance refresh (2026-07-04). Event: grug-honesty-smoke-2026-07-04. Configuration: grug-12b-llamacpp-q4km. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/grug-12b/events/grug-honesty-smoke-2026-07-04/REPORT.md.</p>
<p><a href="#grug-honesty-smoke-2026-07-04" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `grug-12b-llamacpp-q4km`: llama.cpp Q4_K_M
- Evidence maturity: **SPECIALIZED_TEST**
- Evidence scope: specialized
- Hardware: WumboJetsII (RTX 5070 12GB)

Honesty smoke (2026-07-04) and provenance-refresh re-run (2026-07-24) for the Grug practical record.

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-07-04: Honesty smoke + provenance refresh

Specialized Test — honesty/provenance

Configuration: llama.cpp Q4_K_M · `grug-12b-llamacpp-q4km`.

- Evidence maturity: SPECIALIZED_TEST
- Recorded status: SPECIALIZED_TEST / UNSCORED_SMOKE

</details>


</details>

</article>

</div>

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp Q4_K_M · Recommended<small>kai-os/Grug-12B-GGUF Q4_K_M · llama.cpp · RTX 5070 · 2 events</small></summary>

- Full profile name: llama.cpp Q4_K_M.
- Profile identity: `grug-12b-llamacpp-q4km`.
- Status: current.
- Artifact (as recorded): kai-os/Grug-12B-GGUF Q4_K_M
- Runtime (as recorded): llama.cpp.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/grug-12b/profiles/grug-12b-llamacpp-q4km/profile.json)

Events on this configuration:

- [LMX speed run (2026-07-04)](/evaluations/grug-12b#grug-lmx-speed-2026-07-04); status: BENCHMARK_ONLY (LMX local speed)
- [Honesty smoke + provenance refresh (2026-07-04)](/evaluations/grug-12b#grug-honesty-smoke-2026-07-04); status: SPECIALIZED_TEST / UNSCORED_SMOKE

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/grug-12b)

### Legacy provenance

- [WumboLabs/eval-grug-12b @ `1f10b6b157b79b5077e9d4d540db57de78c697c7`](https://github.com/WumboLabs/eval-grug-12b/blob/1f10b6b157b79b5077e9d4d540db57de78c697c7/events/grug-honesty-smoke-2026-07.md)
- [WumboLabs/eval-grug-12b @ `1f10b6b157b79b5077e9d4d540db57de78c697c7`](https://github.com/WumboLabs/eval-grug-12b/blob/1f10b6b157b79b5077e9d4d540db57de78c697c7/events/grug-lmx-speed-2026-07-04.md)

## Shared comparison events

This model appears in shared multi-model comparisons. Each report is stored once in WumboLabs/evaluations/shared-events/; the model's measured entries remain attributed to the same historical event:

- [12B practical pool comparison v025 + Grug (2026-07-04)](/evaluations/gemma-4-12b#gemma4-12b-practical-pool-v025-2026-07-04): Grug-12B scored 243.6/300 (4.06 avg); viable, not a practical-default replacement. [Canonical evidence / full report](https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/shared-events/practical-use-comparison-2026-07-04/REPORT.md)

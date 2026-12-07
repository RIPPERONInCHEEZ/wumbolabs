+++
title = "Gemmable 4 12B MTP"
description = "Tested configurations, results, and original evidence for Gemmable 4 12B MTP."
template = "lab_model.html"
weight = 61

[extra]
kind = "model"
model_id = "gemmable-4-12b"
vendor = "Mia-AiLab (Gemma 4 12B MTP derivative)"
findings_first = true
recommended_profile_id = "gemmable-4-12b-llamacpp-q4km"
recommended_profile_name = "llama.cpp Q4_K_M"
catalog_artifact = "Mia-AiLab/Gemmable-4-12B-MTP-GGUF Q4_K_M"
catalog_profile_id = "gemmable-4-12b-llamacpp-q4km"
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

### Agent-backend + fake-tool runs

Agent-backend-v1 and fake-tool answer-only probes for the Gemmable MTP artifact.

<p class="evaluation-card-source"><a href="#gemmable-agent-backend-2026-06-21">2026-06-21 event</a> · RTX 5070 · llama.cpp</p>

</article>

</div>

- **Recommended configuration:** [llama.cpp Q4_K_M](#gemmable-lmx-speed-2026-07-04) · 2026-07-04 · RTX 5070 · llama.cpp.


<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="gemmable-lmx-speed-2026-07-04">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-07-04">2026-07-04</time>
<h3><a href="#gemmable-lmx-speed-2026-07-04">LMX speed run</a></h3>
<p class="evaluation-condition">RTX 5070 · llama.cpp</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>LMX local speed evidence: 71.24 tok/s out (llama.cpp Q4_K_M).</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/gemmable-4-12b/events/gemmable-lmx-speed-2026-07-04/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="gemmable-lmx-speed-2026-07-04-citation">
<summary>Cite this event</summary>
<p data-citation-text>LMX speed run (2026-07-04). Event: gemmable-lmx-speed-2026-07-04. Configuration: gemmable-4-12b-llamacpp-q4km. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/gemmable-4-12b/events/gemmable-lmx-speed-2026-07-04/REPORT.md.</p>
<p><a href="#gemmable-lmx-speed-2026-07-04" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `gemmable-4-12b-llamacpp-q4km`: llama.cpp Q4_K_M
- Evidence maturity: **BENCHMARK_ONLY**
- Evidence scope: performance
- Hardware: WumboJetsII (RTX 5070 12GB)

LMX local speed evidence: 71.24 tok/s out (llama.cpp Q4_K_M).

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-07-04: LMX speed run

Benchmark Only — LMX local speed

Configuration: llama.cpp Q4_K_M · `gemmable-4-12b-llamacpp-q4km`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LMX local speed)

</details>


</details>

</article>

<article class="evaluation-event" id="gemmable-agent-backend-2026-06-21">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-06-21">2026-06-21</time>
<h3><a href="#gemmable-agent-backend-2026-06-21">Agent-backend + fake-tool runs</a></h3>
<p class="evaluation-condition">RTX 5070 · llama.cpp</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Agent-backend-v1 and fake-tool answer-only probes for the Gemmable MTP artifact.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/gemmable-4-12b/events/gemmable-agent-backend-2026-06-21/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="gemmable-agent-backend-2026-06-21-citation">
<summary>Cite this event</summary>
<p data-citation-text>Agent-backend + fake-tool runs (2026-06-21). Event: gemmable-agent-backend-2026-06-21. Configuration: gemmable-4-12b-llamacpp-q4km. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/gemmable-4-12b/events/gemmable-agent-backend-2026-06-21/REPORT.md.</p>
<p><a href="#gemmable-agent-backend-2026-06-21" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `gemmable-4-12b-llamacpp-q4km`: llama.cpp Q4_K_M
- Evidence maturity: **SPECIALIZED_TEST**
- Evidence scope: specialized, agent-backend
- Hardware: WumboJetsII (RTX 5070 12GB)

Agent-backend-v1 and fake-tool answer-only probes for the Gemmable MTP artifact.

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-06-21: Agent-backend + fake-tool runs

Specialized Test — agent backend

Configuration: llama.cpp Q4_K_M · `gemmable-4-12b-llamacpp-q4km`.

- Evidence maturity: SPECIALIZED_TEST
- Recorded status: SPECIALIZED_TEST

</details>


</details>

</article>

</div>

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp Q4_K_M · Recommended<small>Mia-AiLab/Gemmable-4-12B-MTP-GGUF Q4_K_M · llama.cpp · RTX 5070 · 2 events</small></summary>

- Full profile name: llama.cpp Q4_K_M.
- Profile identity: `gemmable-4-12b-llamacpp-q4km`.
- Status: current.
- Artifact (as recorded): Mia-AiLab/Gemmable-4-12B-MTP-GGUF Q4_K_M
- Runtime (as recorded): llama.cpp.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/gemmable-4-12b/profiles/gemmable-4-12b-llamacpp-q4km/profile.json)

Events on this configuration:

- [LMX speed run (2026-07-04)](/evaluations/gemmable-4-12b#gemmable-lmx-speed-2026-07-04); status: BENCHMARK_ONLY (LMX local speed)
- [Agent-backend + fake-tool runs (2026-06-21)](/evaluations/gemmable-4-12b#gemmable-agent-backend-2026-06-21); status: SPECIALIZED_TEST

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models/gemmable-4-12b)

### Legacy provenance

- [WumboLabs/eval-gemmable-4-12b @ `f307603ad9e1515ff59261d86f842e1cace43980`](https://github.com/WumboLabs/eval-gemmable-4-12b/blob/f307603ad9e1515ff59261d86f842e1cace43980/events/gemmable-agent-backend-2026-06.md)
- [WumboLabs/eval-gemmable-4-12b @ `f307603ad9e1515ff59261d86f842e1cace43980`](https://github.com/WumboLabs/eval-gemmable-4-12b/blob/f307603ad9e1515ff59261d86f842e1cace43980/events/gemmable-lmx-speed-2026-07-04.md)

## Shared comparison events

This model appears in shared multi-model comparisons. Each report is stored once in WumboLabs/evaluations/shared-events/; the model's measured entries remain attributed to the same historical event:

- [12B Gemma practical-use test (QAT vs UD-Q5 vs Gemmable) (2026-06-21)](/evaluations/gemma-4-12b#gemma4-12b-practical-use-family-2026-06-21): Gemmable 4 12B MTP Q4_K_M scored 119.8/300 (2.0 avg) on the same suite [Canonical evidence / full report](https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/shared-events/practical-use-comparison-2026-06-21/REPORT.md)

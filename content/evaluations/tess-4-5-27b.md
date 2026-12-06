+++
title = "Tess-4.5-27B"
description = "Tested configurations, results, and original evidence for Tess-4.5-27B."
template = "lab_model.html"
weight = 28

[extra]
kind = "model"
model_id = "tess-4.5-27b"
vendor = "Migtissera"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "tess-4.5-27b-r9700-hip-on-2026-11-17"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-11-17
opening_condition = "Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on"
+++

<nav class="evaluation-jumps" aria-label="On this evaluation page">
<a href="#current-state">Overview</a>
<a href="#evaluation-capabilities">Capabilities</a>
<a href="#evaluation-performance">Performance</a>
<a href="#evaluation-context">Context</a>
<a href="#tested-profiles">Configurations</a>
<a href="#limitations">Limitations</a>
<a href="#testing-history">Event history</a>
<a href="#canonical-evidence">Evidence</a>
</nav>

<a id="current-state"></a><a id="findings"></a>

## Overview {#at-a-glance}

Findings apply to the named deployment and evidence date.



## Capabilities {#evaluation-capabilities}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Advanced Tool Use {#advanced-tool-use-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#tess45-27b-r9700-hip-on-2026-11-17">2026-11-17 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>54</strong> PASS</li><li class="is-fail"><strong>4</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:54"></span><span class="is-fail" style="flex-grow:4"></span></div>
</div>

1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#tess45-27b-r9700-hip-on-2026-11-17">2026-11-17 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>58 scored capability checks · 54 PASS · 4 FAIL</span><span class="lab-chart-source">2026-11-17 · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>1</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="17" height="10"/><rect class="lab-bar-fail" x="17" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>17</b> PASS · <b>2</b> FAIL · 19 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-11-17 · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 71 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>29.55–29.57 tok/s</dd>
<dt>Substantial workload · 3,671 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>27.4–27.42 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 71 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.2088–0.2566 s</dd>
<dt>Substantial workload · 3,671 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>4.994–5.003 s</dd>
</dl></div>
</div>

[View the full measurements](#tess45-27b-r9700-hip-on-2026-11-17-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

All eight bounded Practical Context checks passed. The 16,384-token serving capacity is configuration, not a validated useful-context default.

<p class="evaluation-card-source"><a href="#tess45-27b-r9700-hip-on-2026-11-17">2026-11-17 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="tess45-27b-r9700-hip-on-2026-11-17">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-17">2026-11-17</time>
<h3><a href="#tess45-27b-r9700-hip-on-2026-11-17">Advanced Tool Use + Model/Core</a></h3>
<p class="evaluation-condition">Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Tool Use:</strong> 3 PASS · 3 recorded</li>
<li><strong>Model/Core:</strong> 54 PASS · 4 FAIL · 58 scored. 1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Instruction following 1 FAIL · Reasoning 1 FAIL · Reliability 2 FAIL</li>
<li class="evaluation-brief-note">All eight bounded Practical Context checks passed. The 16,384-token serving capacity is configuration, not a validated useful-context default.</li>
</ul>
<p><strong>Scoring erratum:</strong> Q02 · Recorded FAIL; source check PASS. Original totals unchanged.</p>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/5a8ecd7cafe5ff70c5f718620820d02f03be9ca5/models/tess-4.5-27b/events/tess45-27b-r9700-hip-on-2026-11-17/REPORT.md">Original report</a>
<a href="#tess45-27b-r9700-hip-on-2026-11-17-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="tess45-27b-r9700-hip-on-2026-11-17-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Tool Use + Model/Core (2026-11-17). Event: tess45-27b-r9700-hip-on-2026-11-17. Configuration: tess-4.5-27b-r9700-hip-on-2026-11-17. Original evidence: https://github.com/WumboLabs/evaluations/blob/5a8ecd7cafe5ff70c5f718620820d02f03be9ca5/models/tess-4.5-27b/events/tess45-27b-r9700-hip-on-2026-11-17/REPORT.md.</p>
<p><a href="#tess45-27b-r9700-hip-on-2026-11-17" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

#### Section results

##### advanced-tool-use (tool-use-advanced/1)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>54</strong> PASS</li><li class="is-fail"><strong>4</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:54"></span><span class="is-fail" style="flex-grow:4"></span></div>
</div>

1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 56 PASS, 4 FAIL, 1 NOT_EVALUABLE.

**Negative or limited outcomes:** 4 FAIL; 1 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `Q02` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE_WITH_DOCUMENTED_LIMITATIONS.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 8 | 0 | 8 | 8 | COMPLETE |
| instruction_following | 14 | 1 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 1 | 6 | 6 | COMPLETE |
| reliability | 17 | 2 | 20 | 19 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **17.13 GiB** (18,397,265,920 bytes).


<a id="tess45-27b-r9700-hip-on-2026-11-17-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-11-17 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 71 input tokens</span><span class="lab-repeat-value">29.55–29.57 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:73.870675663411%;--plot-width:0.051252220468%"></b><i style="--plot-x:73.870675663411%;--plot-y:25.000000000000%"></i><i style="--plot-x:73.921927883879%;--plot-y:50.000000000000%"></i><i style="--plot-x:73.898126154658%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,671 input tokens</span><span class="lab-repeat-value">27.4–27.42 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:68.506163727904%;--plot-width:0.033756846208%"></b><i style="--plot-x:68.539920574112%;--plot-y:25.000000000000%"></i><i style="--plot-x:68.515551203042%;--plot-y:50.000000000000%"></i><i style="--plot-x:68.506163727904%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>10</span><span>20</span><span>30</span><span>40</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-11-17 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 71 input tokens</span><span class="lab-repeat-value">0.2088–0.2566 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:2.609713474999%;--plot-width:0.597771087502%"></b><i style="--plot-x:3.207484562500%;--plot-y:25.000000000000%"></i><i style="--plot-x:2.609713474999%;--plot-y:50.000000000000%"></i><i style="--plot-x:2.642402887503%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,671 input tokens</span><span class="lab-repeat-value">4.994–5.003 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:62.420966712500%;--plot-width:0.113222799999%"></b><i style="--plot-x:62.420966712500%;--plot-y:25.000000000000%"></i><i style="--plot-x:62.534189512499%;--plot-y:50.000000000000%"></i><i style="--plot-x:62.496092362503%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2</span><span>4</span><span>6</span><span>8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-11-17 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 71 input tokens</span><span class="lab-repeat-value">279.3–344.5 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:34.913866017302%;--plot-width:8.149635057466%"></b><i style="--plot-x:34.913866017302%;--plot-y:25.000000000000%"></i><i style="--plot-x:43.063501074768%;--plot-y:50.000000000000%"></i><i style="--plot-x:42.503567905137%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,671 input tokens</span><span class="lab-repeat-value">734.7–736 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:91.835960710720%;--plot-width:0.165288761983%"></b><i style="--plot-x:92.001249472703%;--plot-y:25.000000000000%"></i><i style="--plot-x:91.835960710720%;--plot-y:50.000000000000%"></i><i style="--plot-x:91.889678318542%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>200</span><span>400</span><span>600</span><span>800</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 71 input tokens</strong> (Native timing): 29.548270265364575, 29.568771153551687, 29.559250461863286 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,671 input tokens</strong> (Native timing): 27.41596822964492, 27.40622048121669, 27.40246549116179 tok/s</li>
<li><strong>Time to first token · Short workload · 71 input tokens</strong> (Recorded TTFT): 0.2565987650000352, 0.20877707799991185, 0.2113922310002181 s</li>
<li><strong>Time to first token · Substantial workload · 3,671 input tokens</strong> (Recorded TTFT): 4.993677337000008, 5.002735160999919, 4.999687389000201 s</li>
<li><strong>Prompt processing · Short workload · 71 input tokens</strong> (Native prefill): 279.31092813841235, 344.5080085981435, 340.0285432410946 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,671 input tokens</strong> (Native prefill): 736.0099957816262, 734.6876856857583, 735.1174265483323 tok/s</li>
</ul></details>


<a id="tess45-27b-r9700-hip-on-2026-11-17-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

<details>
<summary>Original narrative and provenance</summary>

#### Tess-4.5-27B: accepted WELP scientific findings

**HUMAN_ACCEPTED scope:** Model/Core baseline and Advanced Tool Use only. Event `tess45-27b-r9700-hip-on-2026-11-17`; evidence `REAL_MODEL`. No readiness certification or serving recommendation.

##### Model/Core baseline (model-baseline/2)

All 61 identities executed: 59 capability checks and two separate timed workloads. The original capability counts are **54 PASS, 4 FAIL, 1 BUDGET_LIMITED**. These are counts of task outcomes, not a universal quality score. The timed workloads are not capability credit.

All five baseline coding probes, both structured-output tasks and three basic-tool probes passed. Genuine negatives included unsupported claims about a helper and about a later event absent from the evidence. One task was budget-limited, not a semantic failure. Advanced Tool Use passed executed native-tool selection, read-only permission compliance and feedback recovery on a deterministic simulator; this was not production tool access or an Agentic evaluation.

All eight bounded Practical Context checks passed. The 16,384-token serving capacity is configuration, not a validated useful-context default.

| Original unit | Outcome | Disposition |
|---|---|---|
| `Q02` | FAIL | SCI-01: see the separate source-oracle interpretation below. |
| `hall-fake-package` | FAIL | Recorded frozen-check or rubric outcome. |
| `hall-git-timewarp` | NOT_EVALUABLE | BUDGET_LIMITED |
| `linux-diagnosis-stale-config-bind-failure` | FAIL | Recorded frozen-check or rubric outcome. |
| `strict-extract-09` | FAIL | Recorded frozen-check or rubric outcome. |

##### Advanced Tool Use (tool-use-advanced/1)

Three of three bounded tasks passed after the recorded Q02-independent ADVANCE decision. Tasks: `advanced-tool-permission-01`, `advanced-tool-recovery-01`, `advanced-tool-selection-01`. This independent section is not a composite score or a general capability or autonomy guarantee.

##### SCI-01 and limits

**SCI-01 Q02:** the original recorded FAIL and totals are retained. The saved snapshot reversed the required JSON key order. The unchanged answer replays as PASS under the pinned source oracle; that is a separate corrective interpretation, not a replacement score.

Verified Q02 erratum SHA-256: `8a2399e05835a605fd13d89c5236e9a14c75c366a1fdaa20f5a145c68a061b99`. It binds the original baseline manifest. The accepted structured export retains the source-fixture hash and both outcomes.

SCI-02: the strict extraction wording admits more than one plausible interpretation; its frozen FAIL is not proof of general instruction-following failure. SCI-03: exact lexical/accept-set checks are not semantic judgments beyond their specified predicates. Budget-limited work is not a semantic FAIL. Timing samples are workload- and cache-specific; unknown measurements are not zero.

##### Identity and deployment

- Profile: `tess-4.5-27b-r9700-hip-on-2026-11-17`, revision `e0be742026915f58b45c969480b2054b7bdbd5c032dddb66fdf6b9b2a52057c5`.
- Tested artifact: [migtissera/Tess-4.5-27B-GGUF](https://huggingface.co/migtissera/Tess-4.5-27B-GGUF/tree/e632461c0b8b835db69c7efc6aaac539f55b84de), GGUF Q4_K_M, 16,547,399,904 bytes; SHA-256 `7a3157e2d4ab96a2abcee99a986bea11cfe282b58815ec676c5abe7e6a92d8dc`.
- Runtime: llama.cpp `b11311-f7b384c1e5c5b2c5b321a4a7cefea04b15b54cb7` (HIP); tested GPU: AMD Radeon AI PRO R9700.
- Reasoning ON; configured capacity 16,384 tokens; min_p=0, presence_penalty=0, repeat_penalty=1, seed=42, temperature=1, top_k=20, top_p=0.95.
- Original manifest SHA-256: baseline `ff99acf02512a66e884929573727f46dc4c9869411aaee7d529cd222fea1b778`; advanced-tool-use `ed19e38f8bb711261bdcdbf43ba0590e5fea2bd3b89c5747e8baa1c977ad7af6`.
- Authentic owner decision: 2026-11-18 UTC; private original decision SHA-256 `bbd66fe6a7314746f8bb77e386c5e68cf78b6121c374c35d5a0a22a2b54b10e4`.

The accompanying `website-publication.json` in the central event directory retains the complete identity-level record, measurements, profile conditions and acceptance receipt. Neither derivative contains raw answers or private decision-source bytes. Original evidence governs scientific conflicts.

</details>

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/5a8ecd7cafe5ff70c5f718620820d02f03be9ca5/models/tess-4.5-27b/events/tess45-27b-r9700-hip-on-2026-11-17/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-17: Tess-4.5-27B: Model/Core and Advanced Tool Use

HUMAN_ACCEPTED independent sections; SCI-01 Q02 interpretation attributed separately

Configuration: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 HIP, reasoning ON · `tess-4.5-27b-r9700-hip-on-2026-11-17`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- **Scoring erratum: `Q02` (model-baseline/2).** Recorded outcome: **FAIL**; pinned source check: **PASS**. Original outcomes and totals are unchanged. [Tess-4.5-27B: Model/Core and Advanced Tool Use (2026-11-17)](#tess45-27b-r9700-hip-on-2026-11-17).
- Model and Agentic findings are independent. [Tess-4.5-27B: Model/Core and Advanced Tool Use (2026-11-17)](#tess45-27b-r9700-hip-on-2026-11-17).
- Performance is deployment-attributed, never model-quality credit. [Tess-4.5-27B: Model/Core and Advanced Tool Use (2026-11-17)](#tess45-27b-r9700-hip-on-2026-11-17).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Tess-4.5-27B: Model/Core and Advanced Tool Use (2026-11-17)](#tess45-27b-r9700-hip-on-2026-11-17).
- SCI-01 (baseline Q02): recorded FAIL used the wrong key order. The unchanged answer replays as PASS under the pinned source check. Section rows and totals remain as recorded. [Tess-4.5-27B: Model/Core and Advanced Tool Use (2026-11-17)](#tess45-27b-r9700-hip-on-2026-11-17).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 HIP, reasoning ON<small>GGUF · Q4_K_M · llama.cpp b11311 (HIP) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 HIP, reasoning ON.
- Profile identity: `tess-4.5-27b-r9700-hip-on-2026-11-17`.
- Status: current.
- Deployment topology (as recorded): llama.cpp, HIP, AMD Radeon AI PRO R9700, native reasoning ON; configured 16384 tokens, not validation at full capacity. No serving recommendation assigned.
- Artifact (as recorded): migtissera/Tess-4.5-27B-GGUF; revision e632461c0b8b835db69c7efc6aaac539f55b84de; GGUF Q4_K_M; sha256 7a3157e2d4ab96a2abcee99a986bea11cfe282b58815ec676c5abe7e6a92d8dc
- Artifact revision: e632461c0b8b835db69c7efc6aaac539f55b84de.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b11311-f7b384c1e5c5b2c5b321a4a7cefea04b15b54cb7.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/tess-4.5-27b/profiles/tess-4.5-27b-r9700-hip-on-2026-11-17/profile.json)

Events on this configuration:

- [Tess-4.5-27B: Model/Core and Advanced Tool Use (2026-11-17)](/evaluations/tess-4-5-27b#tess45-27b-r9700-hip-on-2026-11-17); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/tess-4.5-27b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-17 Advanced Tool Use + Model/Core</summary>

- Campaign: `tess45-27b-r9700-hip-on-2026-11-17`
- Export disposition: WEBSITE_READY; publication date 2026-11-17
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/5a8ecd7cafe5ff70c5f718620820d02f03be9ca5/models/tess-4.5-27b/events/tess45-27b-r9700-hip-on-2026-11-17/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-18
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted the original Model/Core and Advanced Tool Use findings for this tested profile, including negative and budget-limited outcomes. Advanced Tool Use passed all three native-tool simulator tasks. The baseline retained unsupported assertions about a helper and a startup record, and a budget-limited task. These findings do not establish autonomy. SCI-01 Q02 remains recorded FAIL; only the unchanged answer under the pinned source oracle replays as PASS. Original totals are retained. SCI-02 exact extraction is ambiguous; SCI-03 lexical checks do not establish broad semantic failures. Tested artifact, reasoning mode and bounded context only; no general readiness certification.
- Review source SHA-256: `bbd66fe6a7314746f8bb77e386c5e68cf78b6121c374c35d5a0a22a2b54b10e4`

| Section | Manifest SHA-256 |
|---|---|
| advanced-tool-use | `ed19e38f8bb711261bdcdbf43ba0590e5fea2bd3b89c5747e8baa1c977ad7af6` |
| baseline | `ff99acf02512a66e884929573727f46dc4c9869411aaee7d529cd222fea1b778` |

- Artifact revision: e632461c0b8b835db69c7efc6aaac539f55b84de
- Artifact format: GGUF
- Runtime backend: HIP
- Export identity: event_date `2026-11-17`, event_id `tess45-27b-r9700-hip-on-2026-11-17`, event_type `welp-recharacterization`, model_id `tess-4.5-27b`, profile_id `tess-4.5-27b-r9700-hip-on-2026-11-17`
- Export source pin: repository-cache WumboLabs/evaluations @ `5a8ecd7cafe5ff70c5f718620820d02f03be9ca5` path models/tess-4.5-27b/events/tess45-27b-r9700-hip-on-2026-11-17/website-publication.json sha256 `dd7e6f2e422a6822aea13632880bd2304efe0de59a42b21a33fdee823f1f2eb6`

<p><small>Historical publication provenance note (as recorded): Direct owner scientific acceptance 2026-11-18 UTC with private decision-source SHA-256 bbd66fe6a7314746f8bb77e386c5e68cf78b6121c374c35d5a0a22a2b54b10e4. Original sections and outcomes retained; SCI-01 Q02 is an attributed interpretation, not a rescore. Event and registry pins remain distinct.</small></p>

</details>

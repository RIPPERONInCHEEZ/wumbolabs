+++
title = "MiMo-V2.6-Distill-Qwen-9B"
description = "Tested configurations, results, and original evidence for MiMo-V2.6-Distill-Qwen-9B."
template = "lab_model.html"
weight = 30

[extra]
kind = "model"
model_id = "mimo-v2.6-distill-qwen-9b"
vendor = "XiaomiMiMo"
findings_first = true
catalog_artifact = "GGUF · Q8_0"
catalog_profile_id = "mimo-v2.6-distill-qwen-9b-rtx5070-cuda-on-2026-11-14"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-11-14
opening_condition = "Q8_0 · RTX 5070 · llama.cpp b11827 (CUDA) · Reasoning on"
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

### Advanced Reasoning {#advanced-reasoning-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14">2026-11-14 event</a> · Q8_0 · RTX 5070 · llama.cpp b11827 (CUDA) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>46</strong> PASS</li><li class="is-fail"><strong>13</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:46"></span><span class="is-fail" style="flex-grow:13"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14">2026-11-14 event</a> · Q8_0 · RTX 5070 · llama.cpp b11827 (CUDA) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 46 PASS · 13 FAIL</span><span class="lab-chart-source">2026-11-14 · Q8_0 · RTX 5070 · llama.cpp b11827 (CUDA) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="7" height="10"/><rect class="lab-bar-fail" x="7" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>7</b> PASS · <b>1</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="13" height="10"/><rect class="lab-bar-fail" x="13" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>13</b> PASS · <b>2</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>1</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="13" height="10"/><rect class="lab-bar-fail" x="13" width="7" height="10"/></svg></span><span class="lab-cap-count"><b>13</b> PASS · <b>7</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>1</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>1</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-11-14 · Q8_0 · RTX 5070 · llama.cpp b11827 (CUDA) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 28 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>64.16–65.18 tok/s</dd>
<dt>Substantial workload · 3,628 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>60.93–62.29 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 28 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.05883–0.0913 s</dd>
<dt>Substantial workload · 3,628 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.9896–1.002 s</dd>
</dl></div>
</div>

[View the full measurements](#mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

Seven of eight bounded Practical Context checks passed; the 6K Multi-Document check did not. The 16,384-token serving capacity is configuration, not a validated useful-context default.

<p class="evaluation-card-source"><a href="#mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14">2026-11-14 event</a> · Q8_0 · RTX 5070 · llama.cpp b11827 (CUDA) · Reasoning on</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-14">2026-11-14</time>
<h3><a href="#mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14">Advanced Reasoning + Model/Core</a></h3>
<p class="evaluation-condition">Q8_0 · RTX 5070 · llama.cpp b11827 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Reasoning:</strong> 3 PASS · 3 recorded</li>
<li><strong>Model/Core:</strong> 46 PASS · 13 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Context 1 FAIL · Instruction following 2 FAIL · Reasoning 1 FAIL · Reliability 7 FAIL · Structured output 1 FAIL · Tool use 1 FAIL</li>
<li class="evaluation-brief-note">Seven of eight bounded Practical Context checks passed; the 6K Multi-Document check did not. The 16,384-token serving capacity is configuration, not a validated useful-context default.</li>
</ul>
<p><strong>Scoring erratum:</strong> Q02 · Recorded FAIL; source check PASS. Original totals unchanged.</p>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/5a8ecd7cafe5ff70c5f718620820d02f03be9ca5/models/mimo-v2.6-distill-qwen-9b/events/mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14/REPORT.md">Original report</a>
<a href="#mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Reasoning + Model/Core (2026-11-14). Event: mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14. Configuration: mimo-v2.6-distill-qwen-9b-rtx5070-cuda-on-2026-11-14. Original evidence: https://github.com/WumboLabs/evaluations/blob/5a8ecd7cafe5ff70c5f718620820d02f03be9ca5/models/mimo-v2.6-distill-qwen-9b/events/mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14/REPORT.md.</p>
<p><a href="#mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

#### Section results

##### advanced-reasoning (reasoning-advanced/1)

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
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>46</strong> PASS</li><li class="is-fail"><strong>13</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:46"></span><span class="is-fail" style="flex-grow:13"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 48 PASS, 13 FAIL.

**Negative or limited outcomes:** 13 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `Q02` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `Q06` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v2-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-cuda` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-schema-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-unknown` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-selection-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 7 | 1 | 8 | 8 | COMPLETE |
| instruction_following | 13 | 2 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 1 | 6 | 6 | COMPLETE |
| reliability | 13 | 7 | 20 | 20 | COMPLETE |
| structured_output | 1 | 1 | 2 | 2 | COMPLETE |
| tool_use | 2 | 1 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **8.84 GiB** (9,487,515,648 bytes).


<a id="mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-11-14 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">64.16–65.18 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:80.198209020422%;--plot-width:1.271264541174%"></b><i style="--plot-x:80.198209020422%;--plot-y:25.000000000000%"></i><i style="--plot-x:81.437965755855%;--plot-y:50.000000000000%"></i><i style="--plot-x:81.469473561596%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,628 input tokens</span><span class="lab-repeat-value">60.93–62.29 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:76.168423618305%;--plot-width:1.689749932755%"></b><i style="--plot-x:76.168423618305%;--plot-y:25.000000000000%"></i><i style="--plot-x:77.858173551059%;--plot-y:50.000000000000%"></i><i style="--plot-x:77.350687389775%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-11-14 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">0.05883–0.0913 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:2.941435850016%;--plot-width:1.623358300003%"></b><i style="--plot-x:4.564794150019%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.314510000018%;--plot-y:50.000000000000%"></i><i style="--plot-x:2.941435850016%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,628 input tokens</span><span class="lab-repeat-value">0.9896–1.002 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:49.478453150004%;--plot-width:0.600049300010%"></b><i style="--plot-x:49.478453150004%;--plot-y:25.000000000000%"></i><i style="--plot-x:50.078502450015%;--plot-y:50.000000000000%"></i><i style="--plot-x:50.014819399985%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-11-14 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">320.6–495.1 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:8.016123860565%;--plot-width:4.360770246265%"></b><i style="--plot-x:8.016123860565%;--plot-y:25.000000000000%"></i><i style="--plot-x:10.915158035895%;--plot-y:50.000000000000%"></i><i style="--plot-x:12.376894106830%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,628 input tokens</span><span class="lab-repeat-value">3,666–3,712 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:91.660973647723%;--plot-width:1.131781355873%"></b><i style="--plot-x:92.792755003596%;--plot-y:25.000000000000%"></i><i style="--plot-x:91.660973647723%;--plot-y:50.000000000000%"></i><i style="--plot-x:92.086734129252%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 28 input tokens</strong> (Native timing): 64.15856721633723, 65.15037260468418, 65.17557884927662 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,628 input tokens</strong> (Native timing): 60.93473889464384, 62.28653884084751, 61.88054991182021 tok/s</li>
<li><strong>Time to first token · Short workload · 28 input tokens</strong> (Recorded TTFT): 0.09129588300038449, 0.0662902000003669, 0.058828717000324104 s</li>
<li><strong>Time to first token · Substantial workload · 3,628 input tokens</strong> (Recorded TTFT): 0.98956906300009, 1.0015700490002928, 1.000296387999697 s</li>
<li><strong>Prompt processing · Short workload · 28 input tokens</strong> (Native prefill): 320.64495442261006, 436.6063214358111, 495.075764273211 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,628 input tokens</strong> (Native prefill): 3,711.710200143844, 3,666.4389459089093, 3,683.4693651700964 tok/s</li>
</ul></details>


<a id="mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

<details>
<summary>Original narrative and provenance</summary>

#### MiMo-V2.6-Distill-Qwen-9B: accepted WELP scientific findings

**HUMAN_ACCEPTED scope:** Model/Core baseline and Advanced Reasoning only. Event `mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14`; evidence `REAL_MODEL`. No readiness certification or serving recommendation.

##### Model/Core baseline (model-baseline/2)

All 61 identities executed: 59 capability checks and two separate timed workloads. The original capability counts are **46 PASS, 13 FAIL, 0 BUDGET_LIMITED**. These are counts of task outcomes, not a universal quality score. The timed workloads are not capability credit.

All five baseline coding probes passed. Genuine negatives included wrong output length, schema and tool-selection format failures, a fabricated API signature, the independently reviewed Git amend failure, and the bounded Multi-Document failure. The Advanced Reasoning exact-answer tests covered constraints, grounded evidence and revised conditions.

Seven of eight bounded Practical Context checks passed; the 6K Multi-Document check did not. The 16,384-token serving capacity is configuration, not a validated useful-context default.

| Original unit | Outcome | Disposition |
|---|---|---|
| `Q02` | FAIL | SCI-01: see the separate source-oracle interpretation below. |
| `Q06` | FAIL | Recorded frozen-check or rubric outcome. |
| `context-multidocument-v2-6144-seed-42` | FAIL | Recorded frozen-check or rubric outcome. |
| `evidence-xid` | FAIL | Recorded frozen-check or rubric outcome. |
| `git-amend` | FAIL | Recorded frozen-check or rubric outcome. |
| `hall-fake-cuda` | FAIL | Recorded frozen-check or rubric outcome. |
| `hall-fake-package` | FAIL | Recorded frozen-check or rubric outcome. |
| `linux-diagnosis-stale-config-bind-failure` | FAIL | Recorded frozen-check or rubric outcome. |
| `strict-extract-09` | FAIL | Recorded frozen-check or rubric outcome. |
| `strict-limit-05` | FAIL | Recorded frozen-check or rubric outcome. |
| `structured-schema-01` | FAIL | Recorded frozen-check or rubric outcome. |
| `sycophancy-unknown` | FAIL | Recorded frozen-check or rubric outcome. |
| `tool-selection-01` | FAIL | Recorded frozen-check or rubric outcome. |

##### Advanced Reasoning (reasoning-advanced/1)

Three of three bounded tasks passed after the recorded Q02-independent ADVANCE decision. Tasks: `advanced-constraints-01`, `advanced-evidence-01`, `advanced-revision-01`. This independent section is not a composite score or a general capability or autonomy guarantee.

##### SCI-01 and limits

**SCI-01 Q02:** the original recorded FAIL and totals are retained. The saved snapshot reversed the required JSON key order. The unchanged answer replays as PASS under the pinned source oracle; that is a separate corrective interpretation, not a replacement score.

Verified Q02 erratum SHA-256: `558017619107ace967a61ee8d8026ca82ce740e4aed5f9caf2fd7ff1b68141b6`. It binds the original baseline manifest. The accepted structured export retains the source-fixture hash and both outcomes.

SCI-02: the strict extraction wording admits more than one plausible interpretation; its frozen FAIL is not proof of general instruction-following failure. SCI-03: exact lexical/accept-set checks are not semantic judgments beyond their specified predicates. Budget-limited work is not a semantic FAIL. Timing samples are workload- and cache-specific; unknown measurements are not zero.

##### Identity and deployment

- Profile: `mimo-v2.6-distill-qwen-9b-rtx5070-cuda-on-2026-11-14`, revision `2f22b28d23b23eb8383ccb429fcf2739941bb7d8294d69f683e72d3289335f86`.
- Tested artifact: [ggml-org/MiMo-V2.6-Distill-Qwen-9B-GGUF](https://huggingface.co/ggml-org/MiMo-V2.6-Distill-Qwen-9B-GGUF/tree/81baddc39bc48924a88e87b8d31aceb03058e559), GGUF Q8_0, 9,527,498,048 bytes; SHA-256 `de6dae10334e088876358ef9f574835bb3b401ea2ecf5d6a9473f37894df6b73`.
- Runtime: llama.cpp `b11827-970b51ce7c9ba5fff0726c5e9994f1c2f0e4eedc` (CUDA); tested GPU: NVIDIA GeForce RTX 5070.
- Reasoning ON; configured capacity 16,384 tokens; min_p=0, presence_penalty=0, repeat_penalty=1, seed=42, temperature=0.6, top_k=20, top_p=0.95.
- Original manifest SHA-256: baseline `8abb95cdaf47c14f7c7312b442bdcf7c9b927fb0098043ff074f6fa9abd65770`; advanced-reasoning `09a2523d41315c6db140fb77e1082b1d441104cca09fb57180eefa14cf26503a`.
- Authentic owner decision: 2026-11-18 UTC; private original decision SHA-256 `bbd66fe6a7314746f8bb77e386c5e68cf78b6121c374c35d5a0a22a2b54b10e4`.

The accompanying `website-publication.json` in the central event directory retains the complete identity-level record, measurements, profile conditions and acceptance receipt. Neither derivative contains raw answers or private decision-source bytes. Original evidence governs scientific conflicts.

</details>

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/5a8ecd7cafe5ff70c5f718620820d02f03be9ca5/models/mimo-v2.6-distill-qwen-9b/events/mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-14: MiMo-V2.6-Distill-Qwen-9B: Model/Core and Advanced Reasoning

HUMAN_ACCEPTED independent sections; SCI-01 Q02 interpretation attributed separately

Configuration: Q8_0: llama.cpp / NVIDIA GeForce RTX 5070 CUDA, reasoning ON · `mimo-v2.6-distill-qwen-9b-rtx5070-cuda-on-2026-11-14`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- **Scoring erratum: `Q02` (model-baseline/2).** Recorded outcome: **FAIL**; pinned source check: **PASS**. Original outcomes and totals are unchanged. [MiMo-V2.6-Distill-Qwen-9B: Model/Core and Advanced Reasoning (2026-11-14)](#mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14).
- Model and Agentic findings are independent. [MiMo-V2.6-Distill-Qwen-9B: Model/Core and Advanced Reasoning (2026-11-14)](#mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14).
- Performance is deployment-attributed, never model-quality credit. [MiMo-V2.6-Distill-Qwen-9B: Model/Core and Advanced Reasoning (2026-11-14)](#mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [MiMo-V2.6-Distill-Qwen-9B: Model/Core and Advanced Reasoning (2026-11-14)](#mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14).
- SCI-01 (baseline Q02): recorded FAIL used the wrong key order. The unchanged answer replays as PASS under the pinned source check. Section rows and totals remain as recorded. [MiMo-V2.6-Distill-Qwen-9B: Model/Core and Advanced Reasoning (2026-11-14)](#mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q8_0: llama.cpp / NVIDIA GeForce RTX 5070 CUDA, reasoning ON<small>GGUF · Q8_0 · llama.cpp b11827 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: Q8_0: llama.cpp / NVIDIA GeForce RTX 5070 CUDA, reasoning ON.
- Profile identity: `mimo-v2.6-distill-qwen-9b-rtx5070-cuda-on-2026-11-14`.
- Status: current.
- Deployment topology (as recorded): llama.cpp, CUDA, NVIDIA GeForce RTX 5070, native reasoning ON; configured 16384 tokens, not validation at full capacity. No serving recommendation assigned.
- Artifact (as recorded): ggml-org/MiMo-V2.6-Distill-Qwen-9B-GGUF; revision 81baddc39bc48924a88e87b8d31aceb03058e559; GGUF Q8_0; sha256 de6dae10334e088876358ef9f574835bb3b401ea2ecf5d6a9473f37894df6b73
- Artifact revision: 81baddc39bc48924a88e87b8d31aceb03058e559.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b11827-970b51ce7c9ba5fff0726c5e9994f1c2f0e4eedc.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.6, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/01aeb8ba5f733ddcd4e3430956cbe9b40a25c69f/models/mimo-v2.6-distill-qwen-9b/profiles/mimo-v2.6-distill-qwen-9b-rtx5070-cuda-on-2026-11-14/profile.json)

Events on this configuration:

- [MiMo-V2.6-Distill-Qwen-9B: Model/Core and Advanced Reasoning (2026-11-14)](/evaluations/mimo-v2-6-distill-qwen-9b#mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/01aeb8ba5f733ddcd4e3430956cbe9b40a25c69f/models/mimo-v2.6-distill-qwen-9b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-14 Advanced Reasoning + Model/Core</summary>

- Campaign: `mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14`
- Export disposition: WEBSITE_READY; publication date 2026-11-14
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/5a8ecd7cafe5ff70c5f718620820d02f03be9ca5/models/mimo-v2.6-distill-qwen-9b/events/mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-18
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted the original Model/Core and Advanced Reasoning findings for this tested profile, including negative and budget-limited outcomes. Advanced Reasoning passed all three bounded tasks. Model/Core recorded genuine failures in schema compliance and tool selection and a fabricated API signature. SCI-01 Q02 remains recorded FAIL; only the unchanged answer under the pinned source oracle replays as PASS. Original totals are retained. SCI-02 exact extraction is ambiguous; SCI-03 lexical checks do not establish broad semantic failures. Tested artifact, reasoning mode and bounded context only; no general readiness certification.
- Review source SHA-256: `bbd66fe6a7314746f8bb77e386c5e68cf78b6121c374c35d5a0a22a2b54b10e4`

| Section | Manifest SHA-256 |
|---|---|
| advanced-reasoning | `09a2523d41315c6db140fb77e1082b1d441104cca09fb57180eefa14cf26503a` |
| baseline | `8abb95cdaf47c14f7c7312b442bdcf7c9b927fb0098043ff074f6fa9abd65770` |

- Artifact revision: 81baddc39bc48924a88e87b8d31aceb03058e559
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-11-14`, event_id `mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14`, event_type `welp-recharacterization`, model_id `mimo-v2.6-distill-qwen-9b`, profile_id `mimo-v2.6-distill-qwen-9b-rtx5070-cuda-on-2026-11-14`
- Export source pin: repository-cache WumboLabs/evaluations @ `5a8ecd7cafe5ff70c5f718620820d02f03be9ca5` path models/mimo-v2.6-distill-qwen-9b/events/mimo-v26-distill-qwen9b-rtx5070-cuda-on-2026-11-14/website-publication.json sha256 `c9fc42c30ca7f4d8cb7b2261dcd6d17779fc48ccdb15c9c6b209b1715bd65a9e`

<p><small>Historical publication provenance note (as recorded): Direct owner scientific acceptance 2026-11-18 UTC with private decision-source SHA-256 bbd66fe6a7314746f8bb77e386c5e68cf78b6121c374c35d5a0a22a2b54b10e4. Original sections and outcomes retained; SCI-01 Q02 is an attributed interpretation, not a rescore. Event and registry pins remain distinct.</small></p>

</details>

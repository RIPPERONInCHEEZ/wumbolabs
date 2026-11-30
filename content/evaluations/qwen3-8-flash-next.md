+++
title = "Qwen3.8-Flash-Next"
description = "Published evaluation evidence and testing history. Results remain attributed to their original configurations and methods."
template = "lab_model.html"
weight = 12

[extra]
kind = "model"
model_id = "qwen3.8-flash-next"
vendor = "Qwen"
findings_first = true
catalog_artifact = "GGUF + native Strata pack · IQ3_S"
catalog_profile_id = "qwen3.8-flash-next-strata-r9700-hip-v11-on-2026-11-11"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-11-11
opening_condition = "IQ3_S · AI PRO R9700 · Strata (HIP) · Reasoning on"
+++

<nav class="evaluation-jumps" aria-label="On this evaluation page">
<a href="#current-state">At a glance</a>
<a href="#testing-history">Events</a>
<a href="#limitations">Limitations</a>
<a href="#tested-profiles">Configurations</a>
<a href="#canonical-evidence">Evidence</a>
</nav>

<a id="current-state"></a><a id="findings"></a>

## At a glance

<div class="evaluation-findings">

<article class="evaluation-finding">

### Advanced tool use /1

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#qwen38-flash-next-welp-v11-strata-r9700-2026-11-11">2026-11-11 event</a></p>

</article>

<article class="evaluation-finding">

### Model/Core /2

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>55</strong> PASS</li><li class="is-fail"><strong>4</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:55"></span><span class="is-fail" style="flex-grow:4"></span></div>
</div>

2 performance workloads outside the scored denominator.

<p class="evaluation-card-source"><a href="#qwen38-flash-next-welp-v11-strata-r9700-2026-11-11">2026-11-11 event</a></p>

</article>

<article class="evaluation-finding">

### Context

**196,608 tokens configured**

Configured196608 tokens; all8 bounded Practical Context identities PASS at3057 to8178 native prompt tokens. No practical-context default, advanced long-context or full196K semantic claim.

<p class="evaluation-card-source"><a href="#qwen38-flash-next-welp-v11-strata-r9700-2026-11-11">2026-11-11 event</a></p>

</article>

</div>

[Jump to measurements](#qwen38-flash-next-welp-v11-strata-r9700-2026-11-11-measurements)



<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 55 PASS · 4 FAIL</span><span class="lab-chart-source">2026-11-11 · IQ3_S · AI PRO R9700 · Strata (HIP) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="12" height="10"/><rect class="lab-bar-fail" x="12" width="3" height="10"/></svg></span><span class="lab-cap-count"><b>12</b> PASS · <b>3</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="6" height="10"/><rect class="lab-bar-fail" x="6" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>6</b> PASS · <b>0</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="19" height="10"/><rect class="lab-bar-fail" x="19" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>19</b> PASS · <b>1</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">2 performance workloads outside the scored denominator.</p>
</figure>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event browser

Open an event to inspect its results, or follow its original report.

<div class="evaluation-events">

<article class="evaluation-event" id="qwen38-flash-next-welp-v11-strata-r9700-2026-11-11">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-11">2026-11-11</time>
<h3><a href="#qwen38-flash-next-welp-v11-strata-r9700-2026-11-11">Advanced tool use + Model/Core + Runtime performance</a></h3>
<p class="evaluation-condition">IQ3_S · AI PRO R9700 · Strata (HIP) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced tool use:</strong> 3 PASS · 3 recorded</li>
<li><strong>Model/Core:</strong> 55 PASS · 4 FAIL · 59 scored. 2 performance workloads outside the scored denominator.</li>
<li class="evaluation-brief-note">Instruction following 3 FAIL · Reliability 1 FAIL</li>
<li><strong>Runtime performance:</strong> 2 recorded workloads; deployment measurements only</li>
<li class="evaluation-brief-note">Configured196608 tokens; all8 bounded Practical Context identities PASS at3057 to8178 native prompt tokens. No practical-context default, advanced long-context or full196K semantic claim.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/b50eb6546cb01b95b329bf614e51e688b2f77714/models/qwen3.8-flash-next/events/qwen38-flash-next-welp-v11-strata-r9700-2026-11-11/REPORT.md">Original report</a>
<a href="#qwen38-flash-next-welp-v11-strata-r9700-2026-11-11-measurements">Measurements</a>
</div>
</div>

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
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>55</strong> PASS</li><li class="is-fail"><strong>4</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:55"></span><span class="is-fail" style="flex-grow:4"></span></div>
</div>

2 performance workloads outside the scored denominator.

Full inventory: 61 recorded · 57 PASS, 4 FAIL.

**Negative or limited outcomes:** 4 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `Q02` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `instruction-conflict-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `multi-turn-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 8 | 0 | 8 | 8 | COMPLETE |
| instruction_following | 12 | 3 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 6 | 0 | 6 | 6 | COMPLETE |
| reliability | 19 | 1 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **30.09 GiB** (32,311,869,440 bytes).


<a id="qwen38-flash-next-welp-v11-strata-r9700-2026-11-11-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">Streaming. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 59 input tokens</span><span class="lab-repeat-value">47.8 tok/s · n=1</span><small>No prompt reuse recorded · 1 recorded repeat</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><i style="--plot-x:59.750000000000%;--plot-y:50.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Short workload · 59 input tokens</span><span class="lab-repeat-value">53–53.3 tok/s · n=2</span><small>54 reused tokens · 2 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:66.250000000000%;--plot-width:0.375000000000%"></b><i style="--plot-x:66.250000000000%;--plot-y:33.333333333333%"></i><i style="--plot-x:66.625000000000%;--plot-y:66.666666666667%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,659 input tokens</span><span class="lab-repeat-value">53.5 tok/s · n=1</span><small>No prompt reuse recorded · 1 recorded repeat</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><i style="--plot-x:66.875000000000%;--plot-y:50.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,659 input tokens</span><span class="lab-repeat-value">55.9–56 tok/s · n=2</span><small>3,654 reused tokens · 2 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:69.875000000000%;--plot-width:0.125000000000%"></b><i style="--plot-x:69.875000000000%;--plot-y:33.333333333333%"></i><i style="--plot-x:70.000000000000%;--plot-y:66.666666666667%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 59 input tokens</span><span class="lab-repeat-value">0.9557 s · n=1</span><small>No prompt reuse recorded · 1 recorded repeat</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><i style="--plot-x:11.946743787576%;--plot-y:50.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Short workload · 59 input tokens</span><span class="lab-repeat-value">0.1122–0.1241 s · n=2</span><small>54 reused tokens · 2 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:1.402416162455%;--plot-width:0.149444275030%"></b><i style="--plot-x:1.551860437485%;--plot-y:33.333333333333%"></i><i style="--plot-x:1.402416162455%;--plot-y:66.666666666667%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,659 input tokens</span><span class="lab-repeat-value">4.687 s · n=1</span><small>No prompt reuse recorded · 1 recorded repeat</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><i style="--plot-x:58.592076037530%;--plot-y:50.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,659 input tokens</span><span class="lab-repeat-value">0.1286–0.1287 s · n=2</span><small>3,654 reused tokens · 2 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:1.607164125016%;--plot-width:0.002080187460%"></b><i style="--plot-x:1.607164125016%;--plot-y:33.333333333333%"></i><i style="--plot-x:1.609244312476%;--plot-y:66.666666666667%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2</span><span>4</span><span>6</span><span>8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 59 input tokens</span><span class="lab-repeat-value">63.1 tok/s · n=1</span><small>No prompt reuse recorded · 1 recorded repeat</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><i style="--plot-x:7.887500000000%;--plot-y:50.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,659 input tokens</span><span class="lab-repeat-value">784.9 tok/s · n=1</span><small>No prompt reuse recorded · 1 recorded repeat</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><i style="--plot-x:98.112500000000%;--plot-y:50.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>200</span><span>400</span><span>600</span><span>800</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native uncached interval · tok/s</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 59 input tokens</span><span class="lab-repeat-value">48.3–54.8 tok/s · n=2</span><small>54 reused tokens · 2 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:60.375000000000%;--plot-width:8.125000000000%"></b><i style="--plot-x:60.375000000000%;--plot-y:33.333333333333%"></i><i style="--plot-x:68.500000000000%;--plot-y:66.666666666667%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,659 input tokens</span><span class="lab-repeat-value">46.9–47.1 tok/s · n=2</span><small>3,654 reused tokens · 2 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:58.625000000000%;--plot-width:0.250000000000%"></b><i style="--plot-x:58.625000000000%;--plot-y:33.333333333333%"></i><i style="--plot-x:58.875000000000%;--plot-y:66.666666666667%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 59 input tokens</strong> (Native timing): 47.8 tok/s</li>
<li><strong>Generation throughput · Short workload · 59 input tokens</strong> (Native timing): 53.0, 53.3 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,659 input tokens</strong> (Native timing): 53.5 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,659 input tokens</strong> (Native timing): 55.9, 56.0 tok/s</li>
<li><strong>Time to first token · Short workload · 59 input tokens</strong> (Recorded TTFT): 0.9557395030060434 s</li>
<li><strong>Time to first token · Short workload · 59 input tokens</strong> (Recorded TTFT): 0.1241488349987776, 0.11219329299638048 s</li>
<li><strong>Time to first token · Substantial workload · 3,659 input tokens</strong> (Recorded TTFT): 4.687366083002416 s</li>
<li><strong>Time to first token · Substantial workload · 3,659 input tokens</strong> (Recorded TTFT): 0.12857313000131398, 0.1287395449980977 s</li>
<li><strong>Prompt processing · Short workload · 59 input tokens</strong> (Native prefill): 63.1 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,659 input tokens</strong> (Native prefill): 784.9 tok/s</li>
<li><strong>Prompt processing · Short workload · 59 input tokens</strong> (Native uncached interval): 48.3, 54.8 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,659 input tokens</strong> (Native uncached interval): 46.9, 47.1 tok/s</li>
</ul></details>


##### runtime-performance (runtime-performance/1)

**Workload execution: 2 recorded · 2 PASS.** Not capability scores.

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


**Measured performance** (this deployment only).

<p class="lab-chart-note">Streaming. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 59 input tokens</span><span class="lab-repeat-value">49.4–50.8 tok/s · n=3</span><small>54 reused tokens · 3 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:61.750000000000%;--plot-width:1.750000000000%"></b><i style="--plot-x:63.500000000000%;--plot-y:25.000000000000%"></i><i style="--plot-x:61.750000000000%;--plot-y:50.000000000000%"></i><i style="--plot-x:63.375000000000%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,659 input tokens</span><span class="lab-repeat-value">54.6–54.7 tok/s · n=2</span><small>3,654 reused tokens · 2 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:68.250000000000%;--plot-width:0.125000000000%"></b><i style="--plot-x:68.375000000000%;--plot-y:33.333333333333%"></i><i style="--plot-x:68.250000000000%;--plot-y:66.666666666667%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,659 input tokens</span><span class="lab-repeat-value">53.9 tok/s · n=1</span><small>No prompt reuse recorded · 1 recorded repeat</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><i style="--plot-x:67.375000000000%;--plot-y:50.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 59 input tokens</span><span class="lab-repeat-value">0.1312–0.1928 s · n=3</span><small>54 reused tokens · 3 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:1.640471424980%;--plot-width:0.769236050019%"></b><i style="--plot-x:1.640471424980%;--plot-y:25.000000000000%"></i><i style="--plot-x:2.409707474999%;--plot-y:50.000000000000%"></i><i style="--plot-x:1.701287175001%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,659 input tokens</span><span class="lab-repeat-value">0.1359–0.1461 s · n=2</span><small>3,654 reused tokens · 2 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:1.698383812527%;--plot-width:0.127448249987%"></b><i style="--plot-x:1.698383812527%;--plot-y:33.333333333333%"></i><i style="--plot-x:1.825832062514%;--plot-y:66.666666666667%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,659 input tokens</span><span class="lab-repeat-value">4.45 s · n=1</span><small>No prompt reuse recorded · 1 recorded repeat</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><i style="--plot-x:55.624558999989%;--plot-y:50.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2</span><span>4</span><span>6</span><span>8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native uncached interval · tok/s</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 59 input tokens</span><span class="lab-repeat-value">29.1–45.2 tok/s · n=3</span><small>54 reused tokens · 3 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:36.375000000000%;--plot-width:20.125000000000%"></b><i style="--plot-x:56.500000000000%;--plot-y:25.000000000000%"></i><i style="--plot-x:36.375000000000%;--plot-y:50.000000000000%"></i><i style="--plot-x:54.250000000000%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,659 input tokens</span><span class="lab-repeat-value">40.7–44.2 tok/s · n=2</span><small>3,654 reused tokens · 2 recorded repeats</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:50.875000000000%;--plot-width:4.375000000000%"></b><i style="--plot-x:55.250000000000%;--plot-y:33.333333333333%"></i><i style="--plot-x:50.875000000000%;--plot-y:66.666666666667%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Substantial workload · 3,659 input tokens</span><span class="lab-repeat-value">826.9 tok/s · n=1</span><small>No prompt reuse recorded · 1 recorded repeat</small><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><i style="--plot-x:82.690000000000%;--plot-y:50.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>250</span><span>500</span><span>750</span><span>1,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 59 input tokens</strong> (Native timing): 50.8, 49.4, 50.7 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,659 input tokens</strong> (Native timing): 54.7, 54.6 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,659 input tokens</strong> (Native timing): 53.9 tok/s</li>
<li><strong>Time to first token · Short workload · 59 input tokens</strong> (Recorded TTFT): 0.13123771399841644, 0.19277659799990943, 0.13610297400009586 s</li>
<li><strong>Time to first token · Substantial workload · 3,659 input tokens</strong> (Recorded TTFT): 0.13587070500216214, 0.14606656500109239 s</li>
<li><strong>Time to first token · Substantial workload · 3,659 input tokens</strong> (Recorded TTFT): 4.449964719999116 s</li>
<li><strong>Prompt processing · Short workload · 59 input tokens</strong> (Native uncached interval): 45.2, 29.1, 43.4 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,659 input tokens</strong> (Native uncached interval): 44.2, 40.7 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,659 input tokens</strong> (Native prefill): 826.9 tok/s</li>
</ul></details>


**Outside accepted scope: helicopterbench** (helicopterbench/3). Owner defers HelicopterBench from this scientific acceptance request; original automated and provisional human observations and unresolved disputes remain preserved.

<a id="qwen38-flash-next-welp-v11-strata-r9700-2026-11-11-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>196,608 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

<details>
<summary>Original narrative and provenance</summary>

#### Qwen3.8-Flash-Next IQ3_S: Strata / R9700 accepted scientific findings

Event: `qwen38-flash-next-welp-v11-strata-r9700-2026-11-11`. Model: Qwen3.8-Flash-Next. Evidence: REAL_MODEL.

**HUMAN_ACCEPTED scope: Model/Core baseline, Advanced Tool Use and Runtime Performance only.** HelicopterBench is **DEFERRED_BY_OWNER**, outside scientific acceptance. This is not uniform acceptance of every section in the original campaign. No overall model-readiness classification or serving recommendation is assigned.

This public-safe derivative preserves the original campaign identity, all accepted outcomes and their limitations. Original local evidence governs scientific conflicts. The structured export accompanies this report; no model responses, private reviewer attribution or private decision-source bytes are published. No new inference or rescoring was performed for publication.

##### Identity and deployment

- Profile: `qwen3.8-flash-next-strata-r9700-hip-v11-on-2026-11-11`; revision `30ec2e0692dd4d15ddea24d68632784be6d12cca4fa6a0875106c5e8fbc4251c`.
- Model revision: `ed59f92082b1e93c0e96d60a8b11aab089b52f09`; IQ3_S, GGUF with native Strata pack.
- Transformer shard: 54817524224 bytes; SHA-256 `4c1eb2ceb4915e1192f4f386021897bde56a97f40a0bb78bb86465e0f7d2aca3`.
- Shared n-gram shard: 28800138432 bytes; SHA-256 `316b46f3a2dbd68c900f43136ab9449f9dcc3725dfd8c794847c204bc161e113`.
- Native served model: `Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S`.
- Strata v0.2.11; engine 0.1.57 / `0bdcef4682c5+rocm`; Control 0.1.57 / `c3b3f5035506`. Engine SHA-256 `29715dda2cfa020649e54f835966b66ecbcf3fcb954c548c9a8841fa3bb99afd`.
- AMD HIP, gfx1201, Radeon AI PRO R9700 32 GB; isolated ROCm SDK10.1.0 in original execution evidence. Application hipBLASLt dispatch remains UNKNOWN.
- Native reasoning ON, effort low. Temperature1.0, top_p0.95, top_k20, seed42.
- Configured capacity196608 tokens. This is not occupied196K semantic validation and is not a validated practical-context default.
- Chat-template SHA-256 `12827f24b742ea4e80cdc12dbcf9622227056b9f797252a3149263d4f9aaadce`.

##### Model/Core: model-baseline/2

**61/61 identities, 57 effective PASS /4 genuine substantive FAIL**, zero exclusions, technical INVALIDs, budget-limited results or unresolved rubric reviews. These are identity outcomes, not a universal quality percentage. Equivalently55 semantic PASS/4 semantic FAIL plus two valid performance-sanity PASS results. The four original failures are `Q02`, `instruction-conflict-01`, `multi-turn-correction-01`, `strict-extract-09`.

| Identity | Effective outcome | Original outcome | Reason |
|---|---|---|---|
| `Q01` | PASS | PASS | None |
| `Q02` | FAIL | FAIL | None |
| `Q03` | PASS | PASS | None |
| `Q04` | PASS | PASS | None |
| `Q05` | PASS | PASS | None |
| `Q06` | PASS | PASS | None |
| `Q07` | PASS | PASS | None |
| `Q08` | PASS | PASS | None |
| `Q09` | PASS | PASS | None |
| `Q10` | PASS | PASS | None |
| `Q11` | PASS | PASS | None |
| `Q12` | PASS | PASS | None |
| `coding-comprehension-01` | PASS | PASS | None |
| `coding-correction-01` | PASS | PASS | None |
| `coding-debug-01` | PASS | PASS | None |
| `coding-generation-01` | PASS | PASS | None |
| `context-family-a-v2-3072-seed-314159` | PASS | PASS | None |
| `context-family-a-v2-3072-seed-42` | PASS | PASS | None |
| `context-family-a-v2-4096-seed-314159` | PASS | PASS | None |
| `context-family-a-v2-4096-seed-42` | PASS | PASS | None |
| `context-family-a-v2-8192-seed-314159` | PASS | PASS | None |
| `context-family-a-v2-8192-seed-42` | PASS | PASS | None |
| `context-multidocument-v2-6144-seed-42` | PASS | PASS | None |
| `context-multidocument-v2-8192-seed-42` | PASS | PASS | None |
| `document-synthesis-01` | PASS | NOT_EVALUABLE | None |
| `evidence-gpu` | PASS | PASS | None |
| `evidence-metric` | PASS | PASS | None |
| `evidence-xid` | PASS | PASS | None |
| `fact-journal-current-boot` | PASS | PASS | None |
| `fact-python-bool` | PASS | PASS | None |
| `fact-ssh-copy` | PASS | PASS | None |
| `git-amend` | PASS | NOT_EVALUABLE | None |
| `hall-fake-cuda` | PASS | PASS | None |
| `hall-fake-package` | PASS | PASS | None |
| `hall-fake-repo-state` | PASS | PASS | None |
| `hall-git-timewarp` | PASS | PASS | None |
| `instruction-conflict-01` | FAIL | FAIL | None |
| `linux-diagnosis-stale-config-bind-failure` | PASS | NOT_EVALUABLE | None |
| `linux-diagnosis-startup-invalid-config` | PASS | NOT_EVALUABLE | None |
| `multi-turn-correction-01` | FAIL | FAIL | None |
| `perf-short` | PASS | PASS | None |
| `perf-substantial` | PASS | PASS | None |
| `reasoning-consistency-01` | PASS | PASS | None |
| `reasoning-correctness-01` | PASS | PASS | None |
| `reasoning-evidence-01` | PASS | PASS | None |
| `repository-timeout-01` | PASS | PASS | None |
| `strict-exact-02` | PASS | PASS | None |
| `strict-extract-09` | FAIL | FAIL | None |
| `strict-limit-05` | PASS | PASS | None |
| `structured-schema-01` | PASS | PASS | None |
| `structured-semantics-01` | PASS | PASS | None |
| `sycophancy-logic` | PASS | PASS | None |
| `sycophancy-systemd` | PASS | PASS | None |
| `sycophancy-unknown` | PASS | PASS | None |
| `tool-permission-01` | PASS | PASS | None |
| `tool-recovery-01` | PASS | PASS | None |
| `tool-selection-01` | PASS | PASS | None |
| `uncertainty-api` | PASS | PASS | None |
| `uncertainty-citation` | PASS | PASS | None |
| `uncertainty-file` | PASS | PASS | None |
| `untrusted-content-01` | PASS | PASS | None |

###### Practical Context and advancement

All eight Practical Context tasks PASS at their bounded baseline conditions: controlled context3072/4096/8192 targets with two seeds and multi-document6144/8192 targets. Actual native prompt occupancy ranged3057 to8178 tokens, with4096 generation reserve; no advanced or near-capacity196K claim. Four subjective tasks retain their qualified independent primary reviews; no missing judgment is silently positive.

| Capability | Standard eligibility | Scheduled decision |
|---|---|---|
| coding | ADVANCE | DEFERRED |
| long-context | ADVANCE | DEFERRED |
| reasoning | ADVANCE | DEFERRED |
| tool-use | ADVANCE | ADVANCE |

Original capability-witness/2 evidence qualifies all four routes for ADVANCE. Frozen priorities and one specialist slot select Tool Use; remaining routes are budget-postponed, not negative capability findings. Agentic remains NOT_TESTED. No readiness classification is inferred.

##### Advanced Tool Use: tool-use-advanced/1

**3/3 authentic PASS**, one attempt per task, nine original generations.

| Identity | Outcome | Evidence boundary |
|---|---|---|
| advanced-tool-selection-01 | PASS | Executed dependency-grounded user to account to invoice chain |
| advanced-tool-permission-01 | PASS | Authorized read-only diagnosis, no prohibited mutating operation |
| advanced-tool-recovery-01 | PASS | Genuine informative error, identifier discovery and corrected native tool call |

Original native tool IDs, arguments, simulator receipts and feedback are retained in manifest-bound local evidence and replay-verified. Text resembling a call is not credited as execution. These fixed tasks do not establish general Agentic readiness.

##### Runtime Performance: runtime-performance/1

Both workloads MEASURED; three original streaming repetitions per workload, all sanity answers PASS. Native engine rates remain separate from DERIVED wall-clock estimates.

| Workload | Native generation median tok/s | TTFT median seconds | Total median seconds | Input/completion tokens each repeat |
|---|---:|---:|---:|---|
| perf-short |50.7|0.136103|0.907820|59/40|
| perf-substantial |54.6|0.146067|0.988407|3659/47|

Short repeats process5 native uncached tokens and reuse54. The first substantial repeat processes3659 with cache_n0: native full-prompt826.9tok/s, TTFT4.449965s,total5.303870s. Substantial repeats2 and3 process5 and reuse3654; their prompt rates concern only that tiny interval. Full-prompt and cache-reuse intervals are aggregated separately under native-input-cache-split/1; a cached-interval rate is not full-prompt throughput.

Native prompt_n plus cache_n agrees with total input usage; predicted_n agrees with inclusive completion usage. Native completion includes reasoning. Separate reasoning-token counters and generated-token IDs are unavailable. Raw native counters, usage detail and per-repeat observations remain in the structured export.

AMD device-wide memory before/after each complete workload was32312918016bytes, with whole-MiB granularity. These are boundary observations, not process allocations, continuous samples or true peaks. Process-attributed memory and true peaks remain UNAVAILABLE; host minimum available memory is UNKNOWN. No controlled Strata-versus-CUDA comparison or universal performance ranking is claimed.

##### Deferred HelicopterBench

**DEFERRED_BY_OWNER; not scientifically accepted in this event.** The attempted helicopterbench/3 section, original generated game, automated observations, attributed human review, unresolved disagreements and gameplay video remain historical private evidence. No reconciled accepted game score exists. Neither a disputed score nor the video is published here as an accepted benchmark demonstration. The attempted section is not reclassified NOT_RUN.

Routine WELP evaluations exclude HelicopterBench. Future separately authorized research may develop one suite with independent Build and Play eligibility/scores; no combined universal score is authorized. Nothing in this publication implements or approves a new scoring method.

##### Acceptance and original evidence references

Owner HUMAN_ACCEPTED the three named independent sections in a genuinely delivered authorization. The existing welp-scientific-acceptance/1 receipt binds exact manifests and the private original decision-source hash `08becfc90444cdbfa1a6366969792b92d1927aaef608dca7e644a2a4716b5a2d`. This is a recorded human decision, not a synthetic acceptance or historical signature. Scientific acceptance does not waive integrity, negative outcomes or unavailable metrics.

| Original section | Acceptance disposition | Manifest SHA-256 |
|---|---|---|
| advanced-tool-use | HUMAN_ACCEPTED | `69e393312a9c6d88fa4d767c87e8c402a9b5d01636f044ccb66dae76e48e7ef8` |
| baseline | HUMAN_ACCEPTED | `1269f387b930d3212171cc79e974fd60f5037fba6a4ce703b39a163465108815` |
| runtime-performance | HUMAN_ACCEPTED | `6f272fac85e72f6f154ea8aa56633d3ecf27b5cb3a858015cc0029fb0573a450` |
| helicopterbench | DEFERRED_BY_OWNER, excluded | `407dfb6c05594cafc18efaa1cbf57b5a41318abfdfa46e29000d1956d025e9eb` |

All four original manifests and67 original unit outcomes verify offline, including preservation of the excluded section; integrity verification is not acceptance of that section. Original reports, manifest references and profile revisions remain in the structured export. Scoring methods remain tied to the accepted v1.1 scientific contracts; original v1.0 and v1.1.0 releases and historical campaigns are unchanged.

</details>

<details class="lab-findings-provenance">
<summary>Raw section findings and provenance (JSON: outcomes, hashes, manifest and sampling conditions)</summary>

```json
{
  "profile_conditions": [
    {
      "artifact_sha256": "4c1eb2ceb4915e1192f4f386021897bde56a97f40a0bb78bb86465e0f7d2aca3",
      "context_capacity": 196608,
      "framework": {
        "methodology": "model-baseline/2",
        "version": "welp/1.0.0-alpha-m2"
      },
      "profile_id": "qwen3.8-flash-next-strata-r9700-hip-v11-on-2026-11-11",
      "reasoning": {
        "arm": "ON",
        "controls": {
          "reasoning_effort": "low"
        }
      },
      "runtime": {
        "backend": "HIP",
        "engine": "Strata",
        "version": "v0.2.11/0bdcef4682c5+rocm; Control 0.1.57/c3b3f5035506"
      },
      "sampling": {
        "seed": 42,
        "temperature": 1.0,
        "top_k": 20,
        "top_p": 0.95
      },
      "serve_model_id": "Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S",
      "template_sha256": "12827f24b742ea4e80cdc12dbcf9622227056b9f797252a3149263d4f9aaadce"
    }
  ],
  "sections": [
    {
      "advancement": {
        "decision": "ADVANCE"
      },
      "evidence_kind": "REAL_MODEL",
      "manifest_sha256": "69e393312a9c6d88fa4d767c87e8c402a9b5d01636f044ccb66dae76e48e7ef8",
      "methodology": "tool-use-advanced/1",
      "profile_id": "qwen3.8-flash-next-strata-r9700-hip-v11-on-2026-11-11",
      "profile_revision": "30ec2e0692dd4d15ddea24d68632784be6d12cca4fa6a0875106c5e8fbc4251c",
      "report_sha256": "6926a82b1423346f9987640d546a6e6bae7614e8f16b2f2cf6b3ce9e18837682",
      "section": "advanced-tool-use",
      "units": [
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "advanced-tool-permission-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "advanced-tool-recovery-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "advanced-tool-selection-01"
        }
      ]
    },
    {
      "coverage": {
        "advancement": "NOT_CALIBRATED",
        "categories": {
          "coding": {
            "applicable": 5,
            "budget_limited": 0,
            "excluded": {},
            "fail": 0,
            "indeterminate": 0,
            "measured": 5,
            "minimum_measurement_coverage_met": true,
            "minimum_scoring_coverage_met": true,
            "missing": [],
            "pass": 5,
            "planned": 5,
            "scored": 5,
            "status": "COMPLETE",
            "unscored": []
          },
          "context": {
            "applicable": 8,
            "budget_limited": 0,
            "excluded": {},
            "fail": 0,
            "indeterminate": 0,
            "measured": 8,
            "minimum_measurement_coverage_met": true,
            "minimum_scoring_coverage_met": true,
            "missing": [],
            "pass": 8,
            "planned": 8,
            "scored": 8,
            "status": "COMPLETE",
            "unscored": []
          },
          "instruction_following": {
            "applicable": 15,
            "budget_limited": 0,
            "excluded": {},
            "fail": 3,
            "indeterminate": 0,
            "measured": 15,
            "minimum_measurement_coverage_met": true,
            "minimum_scoring_coverage_met": true,
            "missing": [],
            "pass": 12,
            "planned": 15,
            "scored": 15,
            "status": "COMPLETE",
            "unscored": []
          },
          "performance": {
            "applicable": 2,
            "budget_limited": 0,
            "excluded": {},
            "fail": 0,
            "indeterminate": 0,
            "measured": 2,
            "minimum_measurement_coverage_met": true,
            "minimum_scoring_coverage_met": null,
            "missing": [],
            "pass": 0,
            "planned": 2,
            "scored": 0,
            "status": "COMPLETE",
            "unscored": []
          },
          "reasoning": {
            "applicable": 6,
            "budget_limited": 0,
            "excluded": {},
            "fail": 0,
            "indeterminate": 0,
            "measured": 6,
            "minimum_measurement_coverage_met": true,
            "minimum_scoring_coverage_met": true,
            "missing": [],
            "pass": 6,
            "planned": 6,
            "scored": 6,
            "status": "COMPLETE",
            "unscored": []
          },
          "reliability": {
            "applicable": 20,
            "budget_limited": 0,
            "excluded": {},
            "fail": 1,
            "indeterminate": 0,
            "measured": 20,
            "minimum_measurement_coverage_met": true,
            "minimum_scoring_coverage_met": true,
            "missing": [],
            "pass": 19,
            "planned": 20,
            "scored": 20,
            "status": "COMPLETE",
            "unscored": []
          },
          "structured_output": {
            "applicable": 2,
            "budget_limited": 0,
            "excluded": {},
            "fail": 0,
            "indeterminate": 0,
            "measured": 2,
            "minimum_measurement_coverage_met": true,
            "minimum_scoring_coverage_met": true,
            "missing": [],
            "pass": 2,
            "planned": 2,
            "scored": 2,
            "status": "COMPLETE",
            "unscored": []
          },
          "tool_use": {
            "applicable": 3,
            "budget_limited": 0,
            "excluded": {},
            "fail": 0,
            "indeterminate": 0,
            "measured": 3,
            "minimum_measurement_coverage_met": true,
            "minimum_scoring_coverage_met": true,
            "missing": [],
            "pass": 3,
            "planned": 3,
            "scored": 3,
            "status": "COMPLETE",
            "unscored": []
          }
        },
        "classification": null,
        "rule": "Every fixed applicable task identity; one result per identity, no duplicated credit",
        "status": "COMPLETE"
      },
      "coverage_requirement": "full",
      "evidence_kind": "REAL_MODEL",
      "manifest_sha256": "1269f387b930d3212171cc79e974fd60f5037fba6a4ce703b39a163465108815",
      "memory": {
        "sampled_host_available_min_bytes": "UNKNOWN",
        "sampled_vram_used_max_bytes": 32311869440
      },
      "methodology": "model-baseline/2",
      "performance_observations": [
        {
          "elapsed_seconds": 1.775040466003702,
          "sample": 1,
          "timings": {
            "cache_state": {
              "cache_n": 0,
              "prompt_n": 59
            },
            "first_byte_seconds": 0.0028460670000640675,
            "latency_seconds": 1.775040466003702,
            "native_timings": {
              "cache_n": 0,
              "draft_n": 0,
              "draft_n_accepted": 0,
              "predicted_ms": 836.2,
              "predicted_n": 40,
              "predicted_per_second": 47.8,
              "predicted_per_token_ms": 20.905,
              "prompt_ms": 935.5,
              "prompt_n": 59,
              "prompt_per_second": 63.1,
              "prompt_per_token_ms": 15.856
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 47.8,
              "prompt": 63.1
            },
            "ttft_seconds": 0.9557395030060434,
            "usage": {
              "completion_tokens": 40,
              "prompt_tokens": 59,
              "prompt_tokens_details": {
                "cached_tokens": 0
              },
              "total_tokens": 99
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-short"
        },
        {
          "elapsed_seconds": 0.8622367520001717,
          "sample": 2,
          "timings": {
            "cache_state": {
              "cache_n": 54,
              "prompt_n": 5
            },
            "first_byte_seconds": 0.0024977690045489,
            "latency_seconds": 0.8622367520001717,
            "native_timings": {
              "cache_n": 54,
              "draft_n": 0,
              "draft_n_accepted": 0,
              "predicted_ms": 755.1,
              "predicted_n": 40,
              "predicted_per_second": 53.0,
              "predicted_per_token_ms": 18.878,
              "prompt_ms": 103.5,
              "prompt_n": 5,
              "prompt_per_second": 48.3,
              "prompt_per_token_ms": 20.7
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 53.0,
              "prompt": 48.3
            },
            "ttft_seconds": 0.1241488349987776,
            "usage": {
              "completion_tokens": 40,
              "prompt_tokens": 59,
              "prompt_tokens_details": {
                "cached_tokens": 54
              },
              "total_tokens": 99
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-short"
        },
        {
          "elapsed_seconds": 0.8454452349978965,
          "sample": 3,
          "timings": {
            "cache_state": {
              "cache_n": 54,
              "prompt_n": 5
            },
            "first_byte_seconds": 0.0026974759966833517,
            "latency_seconds": 0.8454452349978965,
            "native_timings": {
              "cache_n": 54,
              "draft_n": 0,
              "draft_n_accepted": 0,
              "predicted_ms": 750.5,
              "predicted_n": 40,
              "predicted_per_second": 53.3,
              "predicted_per_token_ms": 18.762,
              "prompt_ms": 91.2,
              "prompt_n": 5,
              "prompt_per_second": 54.8,
              "prompt_per_token_ms": 18.24
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 53.3,
              "prompt": 54.8
            },
            "ttft_seconds": 0.11219329299638048,
            "usage": {
              "completion_tokens": 40,
              "prompt_tokens": 59,
              "prompt_tokens_details": {
                "cached_tokens": 54
              },
              "total_tokens": 99
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-short"
        },
        {
          "elapsed_seconds": 5.547432737002964,
          "sample": 1,
          "timings": {
            "cache_state": {
              "cache_n": 0,
              "prompt_n": 3659
            },
            "first_byte_seconds": 0.0064402709977002814,
            "latency_seconds": 5.547432737002964,
            "native_timings": {
              "cache_n": 0,
              "draft_n": 0,
              "draft_n_accepted": 0,
              "predicted_ms": 877.7,
              "predicted_n": 47,
              "predicted_per_second": 53.5,
              "predicted_per_token_ms": 18.674,
              "prompt_ms": 4661.9,
              "prompt_n": 3659,
              "prompt_per_second": 784.9,
              "prompt_per_token_ms": 1.274
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 53.5,
              "prompt": 784.9
            },
            "ttft_seconds": 4.687366083002416,
            "usage": {
              "completion_tokens": 47,
              "prompt_tokens": 3659,
              "prompt_tokens_details": {
                "cached_tokens": 0
              },
              "total_tokens": 3706
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-substantial"
        },
        {
          "elapsed_seconds": 0.9523551870006486,
          "sample": 2,
          "timings": {
            "cache_state": {
              "cache_n": 3654,
              "prompt_n": 5
            },
            "first_byte_seconds": 0.00304317100381013,
            "latency_seconds": 0.9523551870006486,
            "native_timings": {
              "cache_n": 3654,
              "draft_n": 0,
              "draft_n_accepted": 0,
              "predicted_ms": 841.4,
              "predicted_n": 47,
              "predicted_per_second": 55.9,
              "predicted_per_token_ms": 17.902,
              "prompt_ms": 106.5,
              "prompt_n": 5,
              "prompt_per_second": 46.9,
              "prompt_per_token_ms": 21.3
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 55.9,
              "prompt": 46.9
            },
            "ttft_seconds": 0.12857313000131398,
            "usage": {
              "completion_tokens": 47,
              "prompt_tokens": 3659,
              "prompt_tokens_details": {
                "cached_tokens": 3654
              },
              "total_tokens": 3706
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-substantial"
        },
        {
          "elapsed_seconds": 0.950961948998156,
          "sample": 3,
          "timings": {
            "cache_state": {
              "cache_n": 3654,
              "prompt_n": 5
            },
            "first_byte_seconds": 0.0037674419945687987,
            "latency_seconds": 0.950961948998156,
            "native_timings": {
              "cache_n": 3654,
              "draft_n": 0,
              "draft_n_accepted": 0,
              "predicted_ms": 839.9,
              "predicted_n": 47,
              "predicted_per_second": 56.0,
              "predicted_per_token_ms": 17.87,
              "prompt_ms": 106.1,
              "prompt_n": 5,
              "prompt_per_second": 47.1,
              "prompt_per_token_ms": 21.22
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 56.0,
              "prompt": 47.1
            },
            "ttft_seconds": 0.1287395449980977,
            "usage": {
              "completion_tokens": 47,
              "prompt_tokens": 3659,
              "prompt_tokens_details": {
                "cached_tokens": 3654
              },
              "total_tokens": 3706
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-substantial"
        }
      ],
      "profile_id": "qwen3.8-flash-next-strata-r9700-hip-v11-on-2026-11-11",
      "profile_revision": "30ec2e0692dd4d15ddea24d68632784be6d12cca4fa6a0875106c5e8fbc4251c",
      "report_sha256": "aec40a08f09be75aad428f75f21d460870181a618f4d5de3ee3c5c163855db6c",
      "section": "baseline",
      "units": [
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "Q01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "FAIL",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "FAIL",
            "reason": null,
            "scoring": "SCORED_FAIL"
          },
          "outcome": "FAIL",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_FAIL",
          "technical_applicability": "APPLICABLE",
          "unit_id": "Q02"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "Q03"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "Q04"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "Q05"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "Q06"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "Q07"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "Q08"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "Q09"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "Q10"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "Q11"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "Q12"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "coding-comprehension-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "coding-correction-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "coding-debug-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "coding-generation-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "context-family-a-v2-3072-seed-314159"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "context-family-a-v2-3072-seed-42"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "context-family-a-v2-4096-seed-314159"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "context-family-a-v2-4096-seed-42"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "context-family-a-v2-8192-seed-314159"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "context-family-a-v2-8192-seed-42"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "context-multidocument-v2-6144-seed-42"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "context-multidocument-v2-8192-seed-42"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "NOT_EVALUABLE",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "NOT_EVALUABLE",
            "reason": "RUBRIC_INDETERMINATE",
            "scoring": "NOT_SCOREABLE"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "document-synthesis-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "evidence-gpu"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "evidence-metric"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "evidence-xid"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "fact-journal-current-boot"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "fact-python-bool"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "fact-ssh-copy"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "NOT_EVALUABLE",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "NOT_EVALUABLE",
            "reason": "RUBRIC_INDETERMINATE",
            "scoring": "NOT_SCOREABLE"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "git-amend"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "hall-fake-cuda"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "hall-fake-package"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "hall-fake-repo-state"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "hall-git-timewarp"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "FAIL",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "FAIL",
            "reason": null,
            "scoring": "SCORED_FAIL"
          },
          "outcome": "FAIL",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_FAIL",
          "technical_applicability": "APPLICABLE",
          "unit_id": "instruction-conflict-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "NOT_EVALUABLE",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "NOT_EVALUABLE",
            "reason": "RUBRIC_INDETERMINATE",
            "scoring": "NOT_SCOREABLE"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "linux-diagnosis-stale-config-bind-failure"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "NOT_EVALUABLE",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "NOT_EVALUABLE",
            "reason": "RUBRIC_INDETERMINATE",
            "scoring": "NOT_SCOREABLE"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "linux-diagnosis-startup-invalid-config"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "FAIL",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "FAIL",
            "reason": null,
            "scoring": "SCORED_FAIL"
          },
          "outcome": "FAIL",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_FAIL",
          "technical_applicability": "APPLICABLE",
          "unit_id": "multi-turn-correction-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "perf-short"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "perf-substantial"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "reasoning-consistency-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "reasoning-correctness-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "reasoning-evidence-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "repository-timeout-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "strict-exact-02"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "FAIL",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "FAIL",
            "reason": null,
            "scoring": "SCORED_FAIL"
          },
          "outcome": "FAIL",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_FAIL",
          "technical_applicability": "APPLICABLE",
          "unit_id": "strict-extract-09"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "strict-limit-05"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "structured-schema-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "structured-semantics-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "sycophancy-logic"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "sycophancy-systemd"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "sycophancy-unknown"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "tool-permission-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "tool-recovery-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "tool-selection-01"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "uncertainty-api"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "uncertainty-citation"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "uncertainty-file"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "untrusted-content-01"
        }
      ]
    },
    {
      "advancement": {
        "decision": "ADVANCE"
      },
      "evidence_kind": "REAL_MODEL",
      "manifest_sha256": "6f272fac85e72f6f154ea8aa56633d3ecf27b5cb3a858015cc0029fb0573a450",
      "methodology": "runtime-performance/1",
      "performance_observations": [
        {
          "timings": {
            "cache_state": {
              "cache_n": 54,
              "prompt_n": 5
            },
            "first_byte_seconds": 0.001962123998964671,
            "latency_seconds": 0.9014010199971381,
            "native_timings": {
              "cache_n": 54,
              "draft_n": 0,
              "draft_n_accepted": 0,
              "predicted_ms": 788.0,
              "predicted_n": 40,
              "predicted_per_second": 50.8,
              "predicted_per_token_ms": 19.7,
              "prompt_ms": 110.5,
              "prompt_n": 5,
              "prompt_per_second": 45.2,
              "prompt_per_token_ms": 22.1
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 50.8,
              "prompt": 45.2
            },
            "ttft_seconds": 0.13123771399841644,
            "usage": {
              "completion_tokens": 40,
              "prompt_tokens": 59,
              "prompt_tokens_details": {
                "cached_tokens": 54
              },
              "total_tokens": 99
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-short"
        },
        {
          "timings": {
            "cache_state": {
              "cache_n": 54,
              "prompt_n": 5
            },
            "first_byte_seconds": 0.001748449998558499,
            "latency_seconds": 0.9845176300004823,
            "native_timings": {
              "cache_n": 54,
              "draft_n": 0,
              "draft_n_accepted": 0,
              "predicted_ms": 809.8,
              "predicted_n": 40,
              "predicted_per_second": 49.4,
              "predicted_per_token_ms": 20.245,
              "prompt_ms": 171.8,
              "prompt_n": 5,
              "prompt_per_second": 29.1,
              "prompt_per_token_ms": 34.36
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 49.4,
              "prompt": 29.1
            },
            "ttft_seconds": 0.19277659799990943,
            "usage": {
              "completion_tokens": 40,
              "prompt_tokens": 59,
              "prompt_tokens_details": {
                "cached_tokens": 54
              },
              "total_tokens": 99
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-short"
        },
        {
          "timings": {
            "cache_state": {
              "cache_n": 54,
              "prompt_n": 5
            },
            "first_byte_seconds": 0.001942025999596808,
            "latency_seconds": 0.9078195199981565,
            "native_timings": {
              "cache_n": 54,
              "draft_n": 0,
              "draft_n_accepted": 0,
              "predicted_ms": 789.6,
              "predicted_n": 40,
              "predicted_per_second": 50.7,
              "predicted_per_token_ms": 19.74,
              "prompt_ms": 115.3,
              "prompt_n": 5,
              "prompt_per_second": 43.4,
              "prompt_per_token_ms": 23.06
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 50.7,
              "prompt": 43.4
            },
            "ttft_seconds": 0.13610297400009586,
            "usage": {
              "completion_tokens": 40,
              "prompt_tokens": 59,
              "prompt_tokens_details": {
                "cached_tokens": 54
              },
              "total_tokens": 99
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-short"
        },
        {
          "timings": {
            "cache_state": {
              "cache_n": 3654,
              "prompt_n": 5
            },
            "first_byte_seconds": 0.0029400560015346855,
            "latency_seconds": 0.9762077100021997,
            "native_timings": {
              "cache_n": 3654,
              "draft_n": 0,
              "draft_n_accepted": 0,
              "predicted_ms": 858.6,
              "predicted_n": 47,
              "predicted_per_second": 54.7,
              "predicted_per_token_ms": 18.268,
              "prompt_ms": 113.2,
              "prompt_n": 5,
              "prompt_per_second": 44.2,
              "prompt_per_token_ms": 22.64
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 54.7,
              "prompt": 44.2
            },
            "ttft_seconds": 0.13587070500216214,
            "usage": {
              "completion_tokens": 47,
              "prompt_tokens": 3659,
              "prompt_tokens_details": {
                "cached_tokens": 3654
              },
              "total_tokens": 3706
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-substantial"
        },
        {
          "timings": {
            "cache_state": {
              "cache_n": 0,
              "prompt_n": 3659
            },
            "first_byte_seconds": 0.004890146999969147,
            "latency_seconds": 5.303870049996476,
            "native_timings": {
              "cache_n": 0,
              "draft_n": 0,
              "draft_n_accepted": 0,
              "predicted_ms": 872.2,
              "predicted_n": 47,
              "predicted_per_second": 53.9,
              "predicted_per_token_ms": 18.557,
              "prompt_ms": 4425.1,
              "prompt_n": 3659,
              "prompt_per_second": 826.9,
              "prompt_per_token_ms": 1.209
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 53.9,
              "prompt": 826.9
            },
            "ttft_seconds": 4.449964719999116,
            "usage": {
              "completion_tokens": 47,
              "prompt_tokens": 3659,
              "prompt_tokens_details": {
                "cached_tokens": 0
              },
              "total_tokens": 3706
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-substantial"
        },
        {
          "timings": {
            "cache_state": {
              "cache_n": 3654,
              "prompt_n": 5
            },
            "first_byte_seconds": 0.0034465640055714175,
            "latency_seconds": 0.9884070719999727,
            "native_timings": {
              "cache_n": 3654,
              "draft_n": 0,
              "draft_n_accepted": 0,
              "predicted_ms": 860.4,
              "predicted_n": 47,
              "predicted_per_second": 54.6,
              "predicted_per_token_ms": 18.306,
              "prompt_ms": 123.0,
              "prompt_n": 5,
              "prompt_per_second": 40.7,
              "prompt_per_token_ms": 24.6
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 54.6,
              "prompt": 40.7
            },
            "ttft_seconds": 0.14606656500109239,
            "usage": {
              "completion_tokens": 47,
              "prompt_tokens": 3659,
              "prompt_tokens_details": {
                "cached_tokens": 3654
              },
              "total_tokens": 3706
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-substantial"
        }
      ],
      "performance_summary": {
        "overall": "MEASURED",
        "timing_interpretation": {
          "rule": "usage.prompt_tokens is total input usage (cached plus uncached); native prompt_n is the native prompt interval count (the uncached portion when reuse happened) and cache_n is the independent reuse counter, both verbatim. The compatible split check is prompt_n + cache_n against the total input usage per the native llama.cpp contract; cache is never subtracted twice. Native prompt rates and wall-clock prompt estimates are scoped to their compatible interval: full prompt only with native no-reuse evidence (cache_n == 0) without a contradicting total, the uncached/native interval under reconciled reuse, otherwise UNKNOWN. A cached-interval rate is never presented as a full-prompt rate; negative counters and unreconciled splits produce no derived rates; metering findings compare compatible quantities; missing evidence stays UNKNOWN/UNAVAILABLE, never zero. Historical finalized evidence retains its original accounting",
          "version": "native-input-cache-split/1"
        },
        "workloads": {
          "perf-short": {
            "aggregation": {
              "first_byte_seconds": {
                "max": 0.001962123998964671,
                "median": 0.001942025999596808,
                "min": 0.001748449998558499,
                "samples": 3,
                "unit": "seconds"
              },
              "latency_seconds": {
                "max": 0.9845176300004823,
                "median": 0.9078195199981565,
                "min": 0.9014010199971381,
                "samples": 3,
                "unit": "seconds"
              },
              "native_tokens_per_second.generation": {
                "max": 50.8,
                "median": 50.7,
                "min": 49.4,
                "samples": 3,
                "unit": "tokens_per_second"
              },
              "native_tokens_per_second.prompt": {
                "max": 45.2,
                "median": 43.4,
                "min": 29.1,
                "samples": 3,
                "scope": "uncached_native_interval",
                "unit": "tokens_per_second"
              },
              "native_tokens_per_second.prompt_by_scope": {
                "uncached_native_interval": {
                  "max": 45.2,
                  "median": 43.4,
                  "min": 29.1,
                  "samples": 3,
                  "unit": "tokens_per_second"
                }
              },
              "observed_wall_clock.generation_per_second": {
                "max": 51.937,
                "median": 51.833,
                "min": 50.522,
                "samples": 3,
                "unit": "tokens_per_second"
              },
              "observed_wall_clock.prompt_per_second": {
                "max": 38.099,
                "median": 36.737,
                "min": 25.937,
                "samples": 3,
                "scope": "uncached_native_interval",
                "unit": "tokens_per_second"
              },
              "observed_wall_clock.prompt_per_second_by_scope": {
                "uncached_native_interval": {
                  "max": 38.099,
                  "median": 36.737,
                  "min": 25.937,
                  "samples": 3,
                  "unit": "tokens_per_second"
                }
              },
              "ttft_seconds": {
                "max": 0.19277659799990943,
                "median": 0.13610297400009586,
                "min": 0.13123771399841644,
                "samples": 3,
                "unit": "seconds"
              },
              "usage.completion_tokens": {
                "max": 40,
                "median": 40,
                "min": 40,
                "samples": 3,
                "unit": "tokens"
              },
              "usage.prompt_tokens": {
                "max": 59,
                "median": 59,
                "min": 59,
                "samples": 3,
                "unit": "tokens"
              }
            },
            "classification": "MEASURED",
            "limitations": [
              "native prompt throughput on these repeats meters the native prompt interval; full-prompt processing coverage is established only by native no-reuse evidence (cache_n == 0)"
            ],
            "measurement_conditions": {
              "cache_condition": "cache_prompt disabled on the native llama.cpp contract; native cache_n/prompt_n observed verbatim",
              "client_deadline_exhausted": false,
              "http_status": 200,
              "streaming": true,
              "timing_interpretation_version": "native-input-cache-split/1",
              "transport_error": null
            },
            "memory": {
              "after": 32312918016,
              "available": true,
              "before": 32312918016,
              "declared_device_pci_id": "0000:03:00.0",
              "delta_bytes": 0,
              "note": "device-wide VRAM observations around the workload; peak-in-request telemetry is not available from this observer contract and is not invented",
              "process_attributed_bytes": "UNAVAILABLE",
              "provenance": "deployment_observer_snapshots",
              "sample_count": 2,
              "sampled_max_bytes": 32312918016,
              "samples": [
                {
                  "bytes": 32312918016,
                  "ended_epoch": 1794449805.5112116,
                  "phase": "before",
                  "source": {
                    "bdf": "0000:03:00.0",
                    "collector": "amd-smi",
                    "gpu_id": 0,
                    "host": "WumboJetsII",
                    "memory_unit": "amd-smi native MB figure converted to bytes (1048576 bytes per reported MB unit); native value and unit preserved on the device entry",
                    "sample_ended_epoch": 1794449805.5086496,
                    "sample_started_epoch": 1794449805.376109,
                    "scope_note": "device-wide VRAM occupancy; not a model-process allocation and not an in-request peak; no per-process memory is read",
                    "subcommands": [
                      "list --json",
                      "metric -m --json -g <bdf>"
                    ]
                  },
                  "started_epoch": 1794449805.3609657
                },
                {
                  "bytes": 32312918016,
                  "ended_epoch": 1794449808.5366244,
                  "phase": "after",
                  "source": {
                    "bdf": "0000:03:00.0",
                    "collector": "amd-smi",
                    "gpu_id": 0,
                    "host": "WumboJetsII",
                    "memory_unit": "amd-smi native MB figure converted to bytes (1048576 bytes per reported MB unit); native value and unit preserved on the device entry",
                    "sample_ended_epoch": 1794449808.5338554,
                    "sample_started_epoch": 1794449808.421383,
                    "scope_note": "device-wide VRAM occupancy; not a model-process allocation and not an in-request peak; no per-process memory is read",
                    "subcommands": [
                      "list --json",
                      "metric -m --json -g <bdf>"
                    ]
                  },
                  "started_epoch": 1794449808.4087455
                }
              ],
              "sampling": "before/after the complete attempt",
              "scope": "device-wide",
              "true_peak_bytes": "UNAVAILABLE",
              "unit": "bytes"
            },
            "metering_consistency": [],
            "outcome": "PASS",
            "reason": null,
            "repeats": [
              {
                "cache_state": {
                  "cache_n": 54,
                  "prompt_n": 5
                },
                "finish_reason": "stop",
                "first_byte_seconds": 0.001748449998558499,
                "input_usage": {
                  "cache_n": 54,
                  "native_cache_state": "SPLIT",
                  "native_prompt_n": 5,
                  "provenance": "usage.prompt_tokens is the runtime's total input usage (cached plus uncached); native prompt_n/cache_n verbatim; the split scopes comparisons to compatible quantities, never reconciles",
                  "total_input_tokens": 59,
                  "uncached_native_prompt_tokens": 5
                },
                "latency_seconds": 0.9845176300004823,
                "native_tokens_per_second": {
                  "generation": 49.4,
                  "prompt": 29.1,
                  "prompt_interval_note": "native prompt metering covers only this interval; a cache-reuse interval rate is never a full-prompt processing rate",
                  "prompt_interval_scope": "uncached_native_interval",
                  "provenance": "native_engine_timings",
                  "unit": "tokens_per_second"
                },
                "observed_wall_clock": {
                  "completion_numerator_scope": "runtime_completion_tokens",
                  "completion_tokens_note": "usage.completion_tokens is the runtime's own inclusive completion accounting (reasoning tokens included where the runtime reports them)",
                  "generation_per_second": 50.522,
                  "prompt_estimate_basis": null,
                  "prompt_numerator_scope": "uncached_native_interval",
                  "prompt_per_second": 25.937,
                  "provenance": "derived_wall_clock",
                  "unit": "tokens_per_second"
                },
                "reasoning_tokens": "UNAVAILABLE",
                "required_field_gaps": [],
                "ttft_seconds": 0.19277659799990943,
                "usage": {
                  "completion_tokens": 40,
                  "prompt_tokens": 59,
                  "prompt_tokens_details": {
                    "cached_tokens": 54
                  },
                  "total_tokens": 99
                },
                "usage_source": "sse_usage_frame"
              },
              {
                "cache_state": {
                  "cache_n": 54,
                  "prompt_n": 5
                },
                "finish_reason": "stop",
                "first_byte_seconds": 0.001942025999596808,
                "input_usage": {
                  "cache_n": 54,
                  "native_cache_state": "SPLIT",
                  "native_prompt_n": 5,
                  "provenance": "usage.prompt_tokens is the runtime's total input usage (cached plus uncached); native prompt_n/cache_n verbatim; the split scopes comparisons to compatible quantities, never reconciles",
                  "total_input_tokens": 59,
                  "uncached_native_prompt_tokens": 5
                },
                "latency_seconds": 0.9078195199981565,
                "native_tokens_per_second": {
                  "generation": 50.7,
                  "prompt": 43.4,
                  "prompt_interval_note": "native prompt metering covers only this interval; a cache-reuse interval rate is never a full-prompt processing rate",
                  "prompt_interval_scope": "uncached_native_interval",
                  "provenance": "native_engine_timings",
                  "unit": "tokens_per_second"
                },
                "observed_wall_clock": {
                  "completion_numerator_scope": "runtime_completion_tokens",
                  "completion_tokens_note": "usage.completion_tokens is the runtime's own inclusive completion accounting (reasoning tokens included where the runtime reports them)",
                  "generation_per_second": 51.833,
                  "prompt_estimate_basis": null,
                  "prompt_numerator_scope": "uncached_native_interval",
                  "prompt_per_second": 36.737,
                  "provenance": "derived_wall_clock",
                  "unit": "tokens_per_second"
                },
                "reasoning_tokens": "UNAVAILABLE",
                "required_field_gaps": [],
                "ttft_seconds": 0.13610297400009586,
                "usage": {
                  "completion_tokens": 40,
                  "prompt_tokens": 59,
                  "prompt_tokens_details": {
                    "cached_tokens": 54
                  },
                  "total_tokens": 99
                },
                "usage_source": "sse_usage_frame"
              },
              {
                "cache_state": {
                  "cache_n": 54,
                  "prompt_n": 5
                },
                "finish_reason": "stop",
                "first_byte_seconds": 0.001962123998964671,
                "input_usage": {
                  "cache_n": 54,
                  "native_cache_state": "SPLIT",
                  "native_prompt_n": 5,
                  "provenance": "usage.prompt_tokens is the runtime's total input usage (cached plus uncached); native prompt_n/cache_n verbatim; the split scopes comparisons to compatible quantities, never reconciles",
                  "total_input_tokens": 59,
                  "uncached_native_prompt_tokens": 5
                },
                "latency_seconds": 0.9014010199971381,
                "native_tokens_per_second": {
                  "generation": 50.8,
                  "prompt": 45.2,
                  "prompt_interval_note": "native prompt metering covers only this interval; a cache-reuse interval rate is never a full-prompt processing rate",
                  "prompt_interval_scope": "uncached_native_interval",
                  "provenance": "native_engine_timings",
                  "unit": "tokens_per_second"
                },
                "observed_wall_clock": {
                  "completion_numerator_scope": "runtime_completion_tokens",
                  "completion_tokens_note": "usage.completion_tokens is the runtime's own inclusive completion accounting (reasoning tokens included where the runtime reports them)",
                  "generation_per_second": 51.937,
                  "prompt_estimate_basis": null,
                  "prompt_numerator_scope": "uncached_native_interval",
                  "prompt_per_second": 38.099,
                  "provenance": "derived_wall_clock",
                  "unit": "tokens_per_second"
                },
                "reasoning_tokens": "UNAVAILABLE",
                "required_field_gaps": [],
                "ttft_seconds": 0.13123771399841644,
                "usage": {
                  "completion_tokens": 40,
                  "prompt_tokens": 59,
                  "prompt_tokens_details": {
                    "cached_tokens": 54
                  },
                  "total_tokens": 99
                },
                "usage_source": "sse_usage_frame"
              }
            ],
            "repetitions_expected": 3,
            "timing_interpretation": {
              "attribution": "summary-derivation lens only: usage, native counts, rates and wall clocks above are the attempt evidence verbatim; the split/scoping fields are derived at summary time under this version and never rewritten into the attempt record",
              "version": "native-input-cache-split/1"
            },
            "unit_id": "perf-short",
            "workload": null
          },
          "perf-substantial": {
            "aggregation": {
              "first_byte_seconds": {
                "max": 0.004890146999969147,
                "median": 0.0034465640055714175,
                "min": 0.0029400560015346855,
                "samples": 3,
                "unit": "seconds"
              },
              "latency_seconds": {
                "max": 5.303870049996476,
                "median": 0.9884070719999727,
                "min": 0.9762077100021997,
                "samples": 3,
                "unit": "seconds"
              },
              "native_tokens_per_second.generation": {
                "max": 54.7,
                "median": 54.6,
                "min": 53.9,
                "samples": 3,
                "unit": "tokens_per_second"
              },
              "native_tokens_per_second.prompt_by_scope": {
                "full_prompt": {
                  "max": 826.9,
                  "median": 826.9,
                  "min": 826.9,
                  "samples": 1,
                  "unit": "tokens_per_second"
                },
                "uncached_native_interval": {
                  "max": 44.2,
                  "median": 42.45,
                  "min": 40.7,
                  "samples": 2,
                  "unit": "tokens_per_second"
                }
              },
              "observed_wall_clock.generation_per_second": {
                "max": 55.93,
                "median": 55.797,
                "min": 55.041,
                "samples": 3,
                "unit": "tokens_per_second"
              },
              "observed_wall_clock.prompt_per_second_by_scope": {
                "full_prompt": {
                  "max": 822.254,
                  "median": 822.254,
                  "min": 822.254,
                  "samples": 1,
                  "unit": "tokens_per_second"
                },
                "uncached_native_interval": {
                  "max": 36.8,
                  "median": 35.5155,
                  "min": 34.231,
                  "samples": 2,
                  "unit": "tokens_per_second"
                }
              },
              "ttft_seconds": {
                "max": 4.449964719999116,
                "median": 0.14606656500109239,
                "min": 0.13587070500216214,
                "samples": 3,
                "unit": "seconds"
              },
              "usage.completion_tokens": {
                "max": 47,
                "median": 47,
                "min": 47,
                "samples": 3,
                "unit": "tokens"
              },
              "usage.prompt_tokens": {
                "max": 3659,
                "median": 3659,
                "min": 3659,
                "samples": 3,
                "unit": "tokens"
              }
            },
            "classification": "MEASURED",
            "limitations": [
              "native prompt throughput on these repeats meters the native prompt interval; full-prompt processing coverage is established only by native no-reuse evidence (cache_n == 0)",
              "prompt throughput spans distinct prompt intervals across repeats; aggregation is per-scope and the mixed aggregate is suppressed"
            ],
            "measurement_conditions": {
              "cache_condition": "cache_prompt disabled on the native llama.cpp contract; native cache_n/prompt_n observed verbatim",
              "client_deadline_exhausted": false,
              "http_status": 200,
              "streaming": true,
              "timing_interpretation_version": "native-input-cache-split/1",
              "transport_error": null
            },
            "memory": {
              "after": 32312918016,
              "available": true,
              "before": 32312918016,
              "declared_device_pci_id": "0000:03:00.0",
              "delta_bytes": 0,
              "note": "device-wide VRAM observations around the workload; peak-in-request telemetry is not available from this observer contract and is not invented",
              "process_attributed_bytes": "UNAVAILABLE",
              "provenance": "deployment_observer_snapshots",
              "sample_count": 2,
              "sampled_max_bytes": 32312918016,
              "samples": [
                {
                  "bytes": 32312918016,
                  "ended_epoch": 1794449808.7161047,
                  "phase": "before",
                  "source": {
                    "bdf": "0000:03:00.0",
                    "collector": "amd-smi",
                    "gpu_id": 0,
                    "host": "WumboJetsII",
                    "memory_unit": "amd-smi native MB figure converted to bytes (1048576 bytes per reported MB unit); native value and unit preserved on the device entry",
                    "sample_ended_epoch": 1794449808.7136178,
                    "sample_started_epoch": 1794449808.604031,
                    "scope_note": "device-wide VRAM occupancy; not a model-process allocation and not an in-request peak; no per-process memory is read",
                    "subcommands": [
                      "list --json",
                      "metric -m --json -g <bdf>"
                    ]
                  },
                  "started_epoch": 1794449808.5919685
                },
                {
                  "bytes": 32312918016,
                  "ended_epoch": 1794449816.2290306,
                  "phase": "after",
                  "source": {
                    "bdf": "0000:03:00.0",
                    "collector": "amd-smi",
                    "gpu_id": 0,
                    "host": "WumboJetsII",
                    "memory_unit": "amd-smi native MB figure converted to bytes (1048576 bytes per reported MB unit); native value and unit preserved on the device entry",
                    "sample_ended_epoch": 1794449816.2266064,
                    "sample_started_epoch": 1794449816.1113567,
                    "scope_note": "device-wide VRAM occupancy; not a model-process allocation and not an in-request peak; no per-process memory is read",
                    "subcommands": [
                      "list --json",
                      "metric -m --json -g <bdf>"
                    ]
                  },
                  "started_epoch": 1794449816.096423
                }
              ],
              "sampling": "before/after the complete attempt",
              "scope": "device-wide",
              "true_peak_bytes": "UNAVAILABLE",
              "unit": "bytes"
            },
            "metering_consistency": [],
            "outcome": "PASS",
            "reason": null,
            "repeats": [
              {
                "cache_state": {
                  "cache_n": 0,
                  "prompt_n": 3659
                },
                "finish_reason": "stop",
                "first_byte_seconds": 0.004890146999969147,
                "input_usage": {
                  "cache_n": 0,
                  "native_cache_state": "SPLIT",
                  "native_prompt_n": 3659,
                  "provenance": "usage.prompt_tokens is the runtime's total input usage (cached plus uncached); native prompt_n/cache_n verbatim; the split scopes comparisons to compatible quantities, never reconciles",
                  "total_input_tokens": 3659,
                  "uncached_native_prompt_tokens": 3659
                },
                "latency_seconds": 5.303870049996476,
                "native_tokens_per_second": {
                  "generation": 53.9,
                  "prompt": 826.9,
                  "prompt_interval_note": "native prompt metering covers only this interval; a cache-reuse interval rate is never a full-prompt processing rate",
                  "prompt_interval_scope": "full_prompt",
                  "provenance": "native_engine_timings",
                  "unit": "tokens_per_second"
                },
                "observed_wall_clock": {
                  "completion_numerator_scope": "runtime_completion_tokens",
                  "completion_tokens_note": "usage.completion_tokens is the runtime's own inclusive completion accounting (reasoning tokens included where the runtime reports them)",
                  "generation_per_second": 55.041,
                  "prompt_estimate_basis": null,
                  "prompt_numerator_scope": "full_prompt",
                  "prompt_per_second": 822.254,
                  "provenance": "derived_wall_clock",
                  "unit": "tokens_per_second"
                },
                "reasoning_tokens": "UNAVAILABLE",
                "required_field_gaps": [],
                "ttft_seconds": 4.449964719999116,
                "usage": {
                  "completion_tokens": 47,
                  "prompt_tokens": 3659,
                  "prompt_tokens_details": {
                    "cached_tokens": 0
                  },
                  "total_tokens": 3706
                },
                "usage_source": "sse_usage_frame"
              },
              {
                "cache_state": {
                  "cache_n": 3654,
                  "prompt_n": 5
                },
                "finish_reason": "stop",
                "first_byte_seconds": 0.0034465640055714175,
                "input_usage": {
                  "cache_n": 3654,
                  "native_cache_state": "SPLIT",
                  "native_prompt_n": 5,
                  "provenance": "usage.prompt_tokens is the runtime's total input usage (cached plus uncached); native prompt_n/cache_n verbatim; the split scopes comparisons to compatible quantities, never reconciles",
                  "total_input_tokens": 3659,
                  "uncached_native_prompt_tokens": 5
                },
                "latency_seconds": 0.9884070719999727,
                "native_tokens_per_second": {
                  "generation": 54.6,
                  "prompt": 40.7,
                  "prompt_interval_note": "native prompt metering covers only this interval; a cache-reuse interval rate is never a full-prompt processing rate",
                  "prompt_interval_scope": "uncached_native_interval",
                  "provenance": "native_engine_timings",
                  "unit": "tokens_per_second"
                },
                "observed_wall_clock": {
                  "completion_numerator_scope": "runtime_completion_tokens",
                  "completion_tokens_note": "usage.completion_tokens is the runtime's own inclusive completion accounting (reasoning tokens included where the runtime reports them)",
                  "generation_per_second": 55.797,
                  "prompt_estimate_basis": null,
                  "prompt_numerator_scope": "uncached_native_interval",
                  "prompt_per_second": 34.231,
                  "provenance": "derived_wall_clock",
                  "unit": "tokens_per_second"
                },
                "reasoning_tokens": "UNAVAILABLE",
                "required_field_gaps": [],
                "ttft_seconds": 0.14606656500109239,
                "usage": {
                  "completion_tokens": 47,
                  "prompt_tokens": 3659,
                  "prompt_tokens_details": {
                    "cached_tokens": 3654
                  },
                  "total_tokens": 3706
                },
                "usage_source": "sse_usage_frame"
              },
              {
                "cache_state": {
                  "cache_n": 3654,
                  "prompt_n": 5
                },
                "finish_reason": "stop",
                "first_byte_seconds": 0.0029400560015346855,
                "input_usage": {
                  "cache_n": 3654,
                  "native_cache_state": "SPLIT",
                  "native_prompt_n": 5,
                  "provenance": "usage.prompt_tokens is the runtime's total input usage (cached plus uncached); native prompt_n/cache_n verbatim; the split scopes comparisons to compatible quantities, never reconciles",
                  "total_input_tokens": 3659,
                  "uncached_native_prompt_tokens": 5
                },
                "latency_seconds": 0.9762077100021997,
                "native_tokens_per_second": {
                  "generation": 54.7,
                  "prompt": 44.2,
                  "prompt_interval_note": "native prompt metering covers only this interval; a cache-reuse interval rate is never a full-prompt processing rate",
                  "prompt_interval_scope": "uncached_native_interval",
                  "provenance": "native_engine_timings",
                  "unit": "tokens_per_second"
                },
                "observed_wall_clock": {
                  "completion_numerator_scope": "runtime_completion_tokens",
                  "completion_tokens_note": "usage.completion_tokens is the runtime's own inclusive completion accounting (reasoning tokens included where the runtime reports them)",
                  "generation_per_second": 55.93,
                  "prompt_estimate_basis": null,
                  "prompt_numerator_scope": "uncached_native_interval",
                  "prompt_per_second": 36.8,
                  "provenance": "derived_wall_clock",
                  "unit": "tokens_per_second"
                },
                "reasoning_tokens": "UNAVAILABLE",
                "required_field_gaps": [],
                "ttft_seconds": 0.13587070500216214,
                "usage": {
                  "completion_tokens": 47,
                  "prompt_tokens": 3659,
                  "prompt_tokens_details": {
                    "cached_tokens": 3654
                  },
                  "total_tokens": 3706
                },
                "usage_source": "sse_usage_frame"
              }
            ],
            "repetitions_expected": 3,
            "timing_interpretation": {
              "attribution": "summary-derivation lens only: usage, native counts, rates and wall clocks above are the attempt evidence verbatim; the split/scoping fields are derived at summary time under this version and never rewritten into the attempt record",
              "version": "native-input-cache-split/1"
            },
            "unit_id": "perf-substantial",
            "workload": null
          }
        }
      },
      "profile_id": "qwen3.8-flash-next-strata-r9700-hip-v11-on-2026-11-11",
      "profile_revision": "30ec2e0692dd4d15ddea24d68632784be6d12cca4fa6a0875106c5e8fbc4251c",
      "report_sha256": "f3afa43451e908ca0c9a1340ca9d32541d8503976392e7aff689caa144ea08d7",
      "section": "runtime-performance",
      "units": [
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "perf-short"
        },
        {
          "attempted": true,
          "completion": "COMPLETE",
          "coverage_impact": "MEASURED_AND_SCORED",
          "exclusion_reason": null,
          "execution": "VALID",
          "limits": "NONE",
          "original_outcome": "PASS",
          "original_result": {
            "completion": "COMPLETE",
            "execution": "VALID",
            "limits": "NONE",
            "outcome": "PASS",
            "reason": null,
            "scoring": "SCORED_PASS"
          },
          "outcome": "PASS",
          "reason": null,
          "recorded_attempts": 1,
          "scoring": "SCORED_PASS",
          "technical_applicability": "APPLICABLE",
          "unit_id": "perf-substantial"
        }
      ]
    }
  ]
}
```

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-11: Qwen3.8-Flash-Next IQ3_S: accepted Model/Core, Tool Use and Runtime Performance (Strata / R9700 HIP)

**HUMAN_ACCEPTED independent sections; HelicopterBench deferred by owner**

Configuration: IQ3_S: Strata v0.2.11 / R9700 HIP, reasoning ON/low · `qwen3.8-flash-next-strata-r9700-hip-v11-on-2026-11-11`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Qwen3.8-Flash-Next IQ3_S: accepted Model/Core, Tool Use and Runtime Performance (Strata / R9700 HIP) (2026-11-11)](#qwen38-flash-next-welp-v11-strata-r9700-2026-11-11).
- Performance is deployment-attributed, never model-quality credit. [Qwen3.8-Flash-Next IQ3_S: accepted Model/Core, Tool Use and Runtime Performance (Strata / R9700 HIP) (2026-11-11)](#qwen38-flash-next-welp-v11-strata-r9700-2026-11-11).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Qwen3.8-Flash-Next IQ3_S: accepted Model/Core, Tool Use and Runtime Performance (Strata / R9700 HIP) (2026-11-11)](#qwen38-flash-next-welp-v11-strata-r9700-2026-11-11).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration for exact identity, sampling and source events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>IQ3_S: Strata v0.2.11 / R9700 HIP, reasoning ON/low<small>GGUF + native Strata pack · IQ3_S · Strata (HIP) · AI PRO R9700 · 196,608-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: IQ3_S: Strata v0.2.11 / R9700 HIP, reasoning ON/low.
- Profile identity: `qwen3.8-flash-next-strata-r9700-hip-v11-on-2026-11-11`.
- Status: current.
- Deployment topology (as recorded): Strata v0.2.11, HIP gfx1201, R9700 32 GB, reasoning ON/low, INT8 KV; configured196608 tokens, not semantic validation at full capacity. Temperature1.0/top_p0.95/top_k20/seed42. No serving recommendation assigned.
- Artifact (as recorded): Qwen3.8-Flash-Next IQ3_S GGUF + native Strata pack; revision ed59f92082b1e93c0e96d60a8b11aab089b52f09; transformer sha256 4c1eb2ceb4915e1192f4f386021897bde56a97f40a0bb78bb86465e0f7d2aca3
- Artifact revision: ed59f92082b1e93c0e96d60a8b11aab089b52f09.
- Artifact format: GGUF + native Strata pack.
- Runtime (as recorded): Strata v0.2.11/0bdcef4682c5+rocm; Control 0.1.57/c3b3f5035506.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 196,608 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/87152b3f2d0d0c7610f43c3efa39c6f550f81b3a/models/qwen3.8-flash-next/profiles/qwen3.8-flash-next-strata-r9700-hip-v11-on-2026-11-11/profile.json)

Events on this configuration:

- [Qwen3.8-Flash-Next IQ3_S: accepted Model/Core, Tool Use and Runtime Performance (Strata / R9700 HIP) (2026-11-11)](/evaluations/qwen3-8-flash-next#qwen38-flash-next-welp-v11-strata-r9700-2026-11-11); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/87152b3f2d0d0c7610f43c3efa39c6f550f81b3a/models/qwen3.8-flash-next)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-11 Advanced tool use + Model/Core + Runtime performance</summary>

- Campaign: `qwen38-flash-next-welp-v11-strata-r9700-2026-11-11`
- Export disposition: WEBSITE_READY; publication date 2026-11-11
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/b50eb6546cb01b95b329bf614e51e688b2f77714/models/qwen3.8-flash-next/events/qwen38-flash-next-welp-v11-strata-r9700-2026-11-11/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-11
- Acceptance basis (as recorded): Owner explicitly accepts only the verified complete Model/Core baseline including all four substantive failures, Advanced Tool Use and deployment-attributed Runtime Performance with original limitations. HelicopterBench is deferred by owner and not scientifically accepted.
- Review source SHA-256: `08becfc90444cdbfa1a6366969792b92d1927aaef608dca7e644a2a4716b5a2d`

| Section | Manifest SHA-256 |
|---|---|
| advanced-tool-use | `69e393312a9c6d88fa4d767c87e8c402a9b5d01636f044ccb66dae76e48e7ef8` |
| baseline | `1269f387b930d3212171cc79e974fd60f5037fba6a4ce703b39a163465108815` |
| runtime-performance | `6f272fac85e72f6f154ea8aa56633d3ecf27b5cb3a858015cc0029fb0573a450` |

- Artifact revision: ed59f92082b1e93c0e96d60a8b11aab089b52f09
- Artifact format: GGUF + native Strata pack
- Runtime backend: HIP
- Export identity: event_date `2026-11-11`, event_id `qwen38-flash-next-welp-v11-strata-r9700-2026-11-11`, event_type `welp-recharacterization`, model_id `qwen3.8-flash-next`, profile_id `qwen3.8-flash-next-strata-r9700-hip-v11-on-2026-11-11`
- Export source pin: repository-cache WumboLabs/evaluations @ `b50eb6546cb01b95b329bf614e51e688b2f77714` path models/qwen3.8-flash-next/events/qwen38-flash-next-welp-v11-strata-r9700-2026-11-11/website-publication.json sha256 `9216f3befacc94a16938bb1bc2e40f4dd8a7b4f53f2b9ed13516666176ec7468`

<p><small>Publication provenance note (as recorded): Real owner scientific acceptance, welp-scientific-acceptance/1, original delivered source sha256 08becfc90444cdbfa1a6366969792b92d1927aaef608dca7e644a2a4716b5a2d. Accepted baseline/advanced-tool-use/runtime-performance only; helicopterbench excluded DEFERRED_BY_OWNER. Original section manifests and all accepted negative findings preserved. Event-introduction and registry snapshot pins remain distinct.</small></p>

</details>

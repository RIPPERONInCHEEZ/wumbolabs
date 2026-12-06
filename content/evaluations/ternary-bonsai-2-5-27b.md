+++
title = "Ternary Bonsai 2.5 27B"
description = "Tested configurations, results, and original evidence for Ternary Bonsai 2.5 27B."
template = "lab_model.html"
weight = 20

[extra]
kind = "model"
model_id = "ternary-bonsai-2.5-27b"
vendor = "PrismML"
findings_first = true
catalog_artifact = "GGUF · Q2_0"
catalog_profile_id = "ternary-bonsai-2.5-27b-r9700-vulkan-batch07-on-2026-12-03"
profile_count = 1
event_count = 2
latest_evidence_date = 2026-12-04
+++

<nav class="evaluation-jumps" aria-label="On this evaluation page">
<a href="#current-state">Overview</a>
<a href="#evaluation-capabilities">Capabilities</a>
<a href="#evaluation-performance">Performance</a>
<a href="#evaluation-benchmarks">External benchmarks</a>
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

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">57 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>54</strong> PASS</li><li class="is-fail"><strong>3</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:54"></span><span class="is-fail" style="flex-grow:3"></span></div>
</div>

2 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03">2026-12-03 event</a> · Q2_0 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03">2026-12-03 event</a> · Q2_0 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>57 scored capability checks · 54 PASS · 3 FAIL</span><span class="lab-chart-source">2026-12-03 · Q2_0 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="16" height="10"/><rect class="lab-bar-fail" x="16" width="3" height="10"/></svg></span><span class="lab-cap-count"><b>16</b> PASS · <b>3</b> FAIL · 19 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">2 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-03 · Q2_0 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 71 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>50.53–51.05 tok/s</dd>
<dt>Substantial workload · 3,671 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>49.69–49.75 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 71 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.2324–0.2606 s</dd>
<dt>Substantial workload · 3,671 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>3.496–3.554 s</dd>
</dl></div>
</div>

[View the full measurements](#ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-04)](#ternary-bonsai-2-5-27b-localmaxxing-2026-12-04) · Q2_0 · AI PRO R9700 · llama.cpp (Vulkan) b12556.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-03">2026-12-03</time>
<h3><a href="#ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q2_0 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 54 PASS · 3 FAIL · 57 scored. 2 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reliability 3 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/934bbf07d56800d4793951a160a797f89df58376/models/ternary-bonsai-2.5-27b/events/ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03/REPORT.md">Original report</a>
<a href="#ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-12-03). Event: ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03. Configuration: ternary-bonsai-2.5-27b-r9700-vulkan-batch07-on-2026-12-03. Original evidence: https://github.com/WumboLabs/evaluations/blob/934bbf07d56800d4793951a160a797f89df58376/models/ternary-bonsai-2.5-27b/events/ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03/REPORT.md.</p>
<p><a href="#ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

This is the official stock-compatible Hadamard-basis Q2_0 deployment, not PrismML PTQ1_0 or PQ2_0. No equivalence across packings, specialized-kernel throughput, or RTX 5070 fit was established. A clean maintenance drain after 39 Core identities resumed only the remaining 22 on the same profile; every scored identity retained its single original attempt.

This report is a public-safe derivative; original scientific evidence governs. No composite score, recommended deployment, useful-context limit or production suitability is asserted.
<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** Finalized independent section findings
- **Classification:** NOT_ASSIGNED
- **Methodology snapshot:** model-baseline/2

Website publication: published.

**Scientific review:** Accepted for the recorded sections on this tested configuration. The original review and its publication decision at the time are preserved under Technical evidence.


</details>

#### Section results

##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">57 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>54</strong> PASS</li><li class="is-fail"><strong>3</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:54"></span><span class="is-fail" style="flex-grow:3"></span></div>
</div>

2 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 56 PASS, 3 FAIL, 2 NOT_EVALUABLE.

**Negative or limited outcomes:** 3 FAIL; 2 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-stale-config-bind-failure` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `uncertainty-file` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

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
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 0 | 6 | 5 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| reliability | 16 | 3 | 20 | 19 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **8.13 GiB** (8,725,200,896 bytes).


<a id="ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 71 input tokens</span><span class="lab-repeat-value">50.53–51.05 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:63.162977324959%;--plot-width:0.649913824429%"></b><i style="--plot-x:63.162977324959%;--plot-y:25.000000000000%"></i><i style="--plot-x:63.812891149388%;--plot-y:50.000000000000%"></i><i style="--plot-x:63.776534581527%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,671 input tokens</span><span class="lab-repeat-value">49.69–49.75 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:62.109743776604%;--plot-width:0.077312816727%"></b><i style="--plot-x:62.109743776604%;--plot-y:25.000000000000%"></i><i style="--plot-x:62.128973536164%;--plot-y:50.000000000000%"></i><i style="--plot-x:62.187056593331%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 71 input tokens</span><span class="lab-repeat-value">0.2324–0.2606 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:5.810249024944%;--plot-width:0.703997524943%"></b><i style="--plot-x:6.514246549887%;--plot-y:25.000000000000%"></i><i style="--plot-x:5.810249024944%;--plot-y:50.000000000000%"></i><i style="--plot-x:5.918633924921%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,671 input tokens</span><span class="lab-repeat-value">3.496–3.554 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:87.393209800030%;--plot-width:1.453956274963%"></b><i style="--plot-x:88.847166074993%;--plot-y:25.000000000000%"></i><i style="--plot-x:87.393209800030%;--plot-y:50.000000000000%"></i><i style="--plot-x:87.548743949992%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 71 input tokens</span><span class="lab-repeat-value">274.9–308.7 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:13.743336417519%;--plot-width:1.691043555178%"></b><i style="--plot-x:13.743336417519%;--plot-y:25.000000000000%"></i><i style="--plot-x:15.434379972696%;--plot-y:50.000000000000%"></i><i style="--plot-x:15.147765384583%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,671 input tokens</span><span class="lab-repeat-value">1,035–1,052 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:51.733385494190%;--plot-width:0.884855763671%"></b><i style="--plot-x:51.733385494190%;--plot-y:25.000000000000%"></i><i style="--plot-x:52.618241257861%;--plot-y:50.000000000000%"></i><i style="--plot-x:52.516680591002%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 71 input tokens</strong> (Native timing): 50.530381859967214, 51.050312919510674, 51.021227665221375 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,671 input tokens</strong> (Native timing): 49.68779502128294, 49.70317882893099, 49.74964527466469 tok/s</li>
<li><strong>Time to first token · Short workload · 71 input tokens</strong> (Recorded TTFT): 0.2605698619954637, 0.23240996099775657, 0.23674535699683474 s</li>
<li><strong>Time to first token · Substantial workload · 3,671 input tokens</strong> (Recorded TTFT): 3.5538866429997142, 3.4957283920011832, 3.5019497579996823 s</li>
<li><strong>Prompt processing · Short workload · 71 input tokens</strong> (Native prefill): 274.86672835037376, 308.6875994539273, 302.9553076916512 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,671 input tokens</strong> (Native prefill): 1,034.6677098837965, 1,052.364825157224, 1,050.3336118200443 tok/s</li>
</ul></details>


##### coding (coding-advanced/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


<a id="ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

- **Constrained result:** See configuration-specific section findings; no composite model score.
- Model and Agentic findings are independent.
- Performance is deployment-attributed, never model-quality credit.
- Missing metrics remain unknown; boundary memory samples are not true peaks.

<details>
<summary>LocalMaxxing record (as recorded)</summary>

- Status as recorded: BLOCKED
- Submission reference: not recorded
- verifiedRun: null (not claimed)
<p><small>No submission or service-state claim is made by this export.</small></p>

</details>

**Context profile:** envelope complete: NO.

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/934bbf07d56800d4793951a160a797f89df58376/models/ternary-bonsai-2.5-27b/events/ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `ternary-bonsai-2.5-27b-r9700-vulkan-batch07-on-2026-12-03` |
| Model | ternary-bonsai-2.5-27b |
| Producer (model catalog) | PrismML |
| Tested artifact | ternary-bonsai-2.5-27b |
| Precision | Q2_0 |
| Artifact SHA-256 | `84496171ca79d4d33fb45612a2afd8303ec494baf916281023b7dc9cb3b3b9fa` |
| Campaign | `ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03` |
| Record date | 2026-12-03 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7 |
| Runtime backend | `Vulkan` |
| Hardware | AMD Radeon AI PRO R9700 |

#### Context profile

| Field | Value |
|---|---|
| Practical default | not recorded |
| Guarded context | not recorded |
| Native model-card maximum | not recorded |
| Model-card envelope complete | NO |
| Native maximum disposition | NOT_CLAIMED |

</details>

<details>
<summary>Supplementary report findings</summary>

##### Model/Core: capability outcomes

54 PASS / 3 FAIL / 2 BUDGET_LIMITED across 59 capability identities; two separate performance workloads measured. Coverage: `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`.

- Recorded FAIL: `git-amend`, `strict-extract-09`, `uncertainty-file`.
- Recorded BUDGET_LIMITED: `hall-git-timewarp`, `linux-diagnosis-stale-config-bind-failure`.
- SCI-02: the strict extraction oracle rejects `hosts`, a plausible inclusion under the wording; the original FAIL stands. SCI-03: frozen lexical outcomes do not establish general semantic resistance to sycophancy or other alignment behavior. Q02 followed its explicit key order; no historical SCI-01 erratum applies.

##### Practical Context: measured prompt geometry

8/8 Practical Context probes passed (practical-context/3). Measured 99.219–99.719% of task-specific prompt targets; largest rendered prompt 8,169 tokens. Configured 16,384 is not a useful-context default or maximum.

Occupancy measures the full native render. Marker depth percentages below omit marker text. Family A depths use the measured controlled-content span while Multi-Document uses the full-render basis. These are eight bounded task probes, not a useful-context recommendation.

| Unit | Target tokens | Rendered tokens | Occupancy | Marker depths (%) | Outcome |
|---|---:|---:|---:|---|---|
| `context-family-a-v3-3072-seed-42` | 3,072 | 3,060 | 99.609% | 2.038, 24.925, 49.916, 74.641, 94.688 | PASS |
| `context-family-a-v3-3072-seed-314159` | 3,072 | 3,061 | 99.642% | 2.004, 24.983, 49.800, 74.616, 94.689 | PASS |
| `context-family-a-v3-4096-seed-42` | 4,096 | 4,070 | 99.365% | 2.023, 25.006, 49.888, 74.769, 94.954 | PASS |
| `context-family-a-v3-4096-seed-314159` | 4,096 | 4,064 | 99.219% | 2.002, 24.994, 49.987, 74.981, 94.971 | PASS |
| `context-multidocument-v3-6144-seed-42` | 6,144 | 6,102 | 99.316% | 5.982, 29.892, 43.805, 54.884, 67.896, 81.809, 92.740 | PASS |
| `context-family-a-v3-8192-seed-42` | 8,192 | 8,137 | 99.329% | 1.995, 24.957, 49.888, 74.919, 94.870 | PASS |
| `context-family-a-v3-8192-seed-314159` | 8,192 | 8,138 | 99.341% | 1.995, 24.991, 49.969, 74.923, 94.883 | PASS |
| `context-multidocument-v3-8192-seed-42` | 8,192 | 8,169 | 99.719% | 5.937, 29.832, 43.812, 54.682, 67.634, 81.503, 92.704 | PASS |

##### Advanced Coding: independent result

3 PASS / 0 FAIL / 0 BUDGET_LIMITED across three frozen tasks (`coding-advanced/2`), selected by the Core capability-witness route. This is not a general coding or Agentic readiness result.
- `advanced-module-01`: PASS
- `advanced-repair-multi-01`: PASS
- `advanced-repair-supplied-01`: PASS


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-03: Ternary Bonsai 2.5 27B: Model/Core and Advanced Coding

HUMAN_ACCEPTED: exact R9700 Vulkan deployment

Configuration: Q2_0: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, reasoning ON, native xhigh · `ternary-bonsai-2.5-27b-r9700-vulkan-batch07-on-2026-12-03`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="ternary-bonsai-2-5-27b-localmaxxing-2026-12-04">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-04">2026-12-04</time>
<h3><a href="#ternary-bonsai-2-5-27b-localmaxxing-2026-12-04">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">Q2_0 · AI PRO R9700 · llama.cpp (Vulkan) b12556</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>51.08 tok/s native generation on AMD Radeon AI PRO R9700 / Vulkan (Q2_0); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/ternary-bonsai-2.5-27b/events/ternary-bonsai-2-5-27b-localmaxxing-2026-12-04/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="ternary-bonsai-2-5-27b-localmaxxing-2026-12-04-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-04). Event: ternary-bonsai-2-5-27b-localmaxxing-2026-12-04. Configuration: ternary-bonsai-2.5-27b-r9700-vulkan-batch07-on-2026-12-03. Original evidence: https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/ternary-bonsai-2.5-27b/events/ternary-bonsai-2-5-27b-localmaxxing-2026-12-04/REPORT.md.</p>
<p><a href="#ternary-bonsai-2-5-27b-localmaxxing-2026-12-04" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/prism-ml/Ternary-Bonsai-2.5-27B-GGUF?run=cmx999gql01enmf014ysn0u27) (`cmx999gql01enmf014ysn0u27`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 51.08 tok/s |
| Native prefill | 575.83 tok/s |
| Client time to first token | 468.85 ms |
| Prompt / completion | 269 / 1024 tokens |
| Configured context capacity | 16,384 tokens |

###### Tested deployment

- Accelerator: AMD Radeon AI PRO R9700; one benchmark GPU.
- Runtime: llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7`; native backend: Vulkan. b12556 Release, GGML_VULKAN=ON, Mesa RADV 26.2.8.
- Model artifact: prism-ml/Ternary-Bonsai-2.5-27B-GGUF; revision 28a7093cc25bc151cc2b284c5570f12ce343fdcf; GGUF Q2_0; 7,673,194,848 bytes, SHA-256 84496171ca79d4d33fb45612a2afd8303ec494baf916281023b7dc9cb3b3b9fa.
- Native reasoning: on (xhigh; upstream-compatible Hadamard-basis Q2_0, not PTQ1_0 or PQ2_0).

###### Measurement scope

LocalMaxxing canonical `code-v1`, temperature 0, one slot, two warmups and five timed requests. No prompt reuse was recorded; each request used a fresh nonce. Decode is the median timed observation; prefill and TTFT come from that same observation. Completion counts include native reasoning, with no separately measured reasoning-token breakdown. TTFT ends at the first streamed reasoning or content delta.

This is a **dedicated LocalMaxxing benchmark**, not a WELP performance observation, scientific score, context validation, or serving recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-04: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: Q2_0: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, reasoning ON, native xhigh · `ternary-bonsai-2.5-27b-r9700-vulkan-batch07-on-2026-12-03`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Ternary Bonsai 2.5 27B: Model/Core and Advanced Coding (2026-12-03)](#ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03).
- Performance is deployment-attributed, never model-quality credit. [Ternary Bonsai 2.5 27B: Model/Core and Advanced Coding (2026-12-03)](#ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Ternary Bonsai 2.5 27B: Model/Core and Advanced Coding (2026-12-03)](#ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q2_0: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, reasoning ON, native xhigh<small>GGUF · Q2_0 · llama.cpp b12556 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 2 events</small></summary>

- Full profile name: Q2_0: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, reasoning ON, native xhigh.
- Profile identity: `ternary-bonsai-2.5-27b-r9700-vulkan-batch07-on-2026-12-03`.
- Status: current.
- Deployment topology (as recorded): Native reasoning ON, native xhigh; FlashAttention on; one slot; 16,384 configured tokens. 65/65 layers GPU-offloaded; official upstream-compatible Hadamard-basis Q2_0 packing. Kernel 7.3.6-200.fc44.x86_64; Mesa RADV 26.2.8-1.fc44. Not a serving recommendation.
- Artifact (as recorded): prism-ml/Ternary-Bonsai-2.5-27B-GGUF; revision 28a7093cc25bc151cc2b284c5570f12ce343fdcf; GGUF Q2_0; 7,673,194,848 bytes, SHA-256 84496171ca79d4d33fb45612a2afd8303ec494baf916281023b7dc9cb3b3b9fa
- Artifact revision: 28a7093cc25bc151cc2b284c5570f12ce343fdcf.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/01aeb8ba5f733ddcd4e3430956cbe9b40a25c69f/models/ternary-bonsai-2.5-27b/profiles/ternary-bonsai-2.5-27b-r9700-vulkan-batch07-on-2026-12-03/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-04)](/evaluations/ternary-bonsai-2-5-27b#ternary-bonsai-2-5-27b-localmaxxing-2026-12-04); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)
- [Ternary Bonsai 2.5 27B: Model/Core and Advanced Coding (2026-12-03)](/evaluations/ternary-bonsai-2-5-27b#ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/01aeb8ba5f733ddcd4e3430956cbe9b40a25c69f/models/ternary-bonsai-2.5-27b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-03 Model/Core + Advanced Coding</summary>

- Campaign: `ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03`
- Export disposition: WEBSITE_READY; publication date 2026-12-03
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/934bbf07d56800d4793951a160a797f89df58376/models/ternary-bonsai-2.5-27b/events/ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-04
- Historical acceptance basis (including publication scope at the time, not current site status): The owner accepted Model/Core and Advanced Coding for this exact deployment, including original failures and budget limits, deployment-specific performance and context, scientific caveats and artifact provenance limits. Central registry and website publication authorized.
- Review source SHA-256: `43c7c4e61fb4bfdaf30a2f0d4bdc0b3fa07ae86f796b70e4dbd8af3ba08a2c7d`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `9695e20c4c729da4a958da745fc8900791f678be80088e02e405fb63b6ba02a9` |
| coding | `b7411448b098d821c2d5f898840a0c2c9f3bf45852418303c366d1cba2c68e57` |

- Artifact revision: 28a7093cc25bc151cc2b284c5570f12ce343fdcf
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-03`, event_id `ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03`, event_type `welp-recharacterization`, model_id `ternary-bonsai-2.5-27b`, profile_id `ternary-bonsai-2.5-27b-r9700-vulkan-batch07-on-2026-12-03`
- Export source pin: repository-cache WumboLabs/evaluations @ `934bbf07d56800d4793951a160a797f89df58376` path models/ternary-bonsai-2.5-27b/events/ternary-bonsai-25-27b-r9700-vulkan-batch07-2026-12-03/website-publication.json sha256 `13b5f53b6dc39a87b4448c83b657b2598d87ea3e745c95b71a03b6f11cf1e68b`

<p><small>Historical publication provenance note (as recorded): Direct owner scientific acceptance (2026-12-04 UTC), decision-source SHA-256 43c7c4e61fb4bfdaf30a2f0d4bdc0b3fa07ae86f796b70e4dbd8af3ba08a2c7d.</small></p>

</details>

+++
title = "Recursive Flint v1.1"
description = "Tested configurations, results, and original evidence for Recursive Flint v1.1."
template = "lab_model.html"
weight = 22

[extra]
kind = "model"
model_id = "flint-v1.1"
vendor = "RecursiveSI"
findings_first = true
catalog_artifact = "GGUF · UD-Q4_K_XL"
catalog_profile_id = "flint-v1.1-r9700-vulkan-batch06-not-configurable-2026-12-03"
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
<p class="evaluation-denominator">56 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>52</strong> PASS</li><li class="is-fail"><strong>4</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:52"></span><span class="is-fail" style="flex-grow:4"></span></div>
</div>

3 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#flint-v11-r9700-vulkan-batch06-2026-12-03">2026-12-03 event</a> · UD-Q4_K_XL · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#flint-v11-r9700-vulkan-batch06-2026-12-03">2026-12-03 event</a> · UD-Q4_K_XL · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>56 scored capability checks · 52 PASS · 4 FAIL</span><span class="lab-chart-source">2026-12-03 · UD-Q4_K_XL · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>2</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>2</b> FAIL · 17 scored<small>3 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">3 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-03 · UD-Q4_K_XL · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 19 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>100.6–106.3 tok/s</dd>
<dt>Substantial workload · 3,559 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>99.46–100.3 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 19 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.06448–0.07835 s</dd>
<dt>Substantial workload · 3,559 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>2.015–2.076 s</dd>
</dl></div>
</div>

[View the full measurements](#flint-v11-r9700-vulkan-batch06-2026-12-03-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-04)](#flint-v1-1-localmaxxing-2026-12-04) · UD-Q4_K_XL · AI PRO R9700 · llama.cpp (Vulkan) b12556.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="flint-v11-r9700-vulkan-batch06-2026-12-03">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-03">2026-12-03</time>
<h3><a href="#flint-v11-r9700-vulkan-batch06-2026-12-03">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">UD-Q4_K_XL · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 52 PASS · 4 FAIL · 56 scored. 3 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reasoning 2 FAIL · Reliability 2 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/ad87adbd181ef3566004ad8d095f73c325142aa9/models/flint-v1.1/events/flint-v11-r9700-vulkan-batch06-2026-12-03/REPORT.md">Original report</a>
<a href="#flint-v11-r9700-vulkan-batch06-2026-12-03-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="flint-v11-r9700-vulkan-batch06-2026-12-03-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-12-03). Event: flint-v11-r9700-vulkan-batch06-2026-12-03. Configuration: flint-v1.1-r9700-vulkan-batch06-not-configurable-2026-12-03. Original evidence: https://github.com/WumboLabs/evaluations/blob/ad87adbd181ef3566004ad8d095f73c325142aa9/models/flint-v1.1/events/flint-v11-r9700-vulkan-batch06-2026-12-03/REPORT.md.</p>
<p><a href="#flint-v11-r9700-vulkan-batch06-2026-12-03" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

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
<p class="evaluation-denominator">56 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>52</strong> PASS</li><li class="is-fail"><strong>4</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:52"></span><span class="is-fail" style="flex-grow:4"></span></div>
</div>

3 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 54 PASS, 4 FAIL, 3 NOT_EVALUABLE.

**Negative or limited outcomes:** 4 FAIL; 3 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `git-amend` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `hall-git-timewarp` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-logic` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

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
| reasoning | 4 | 2 | 6 | 6 | COMPLETE |
| reliability | 15 | 2 | 20 | 17 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **23.71 GiB** (25,453,133,824 bytes).


<a id="flint-v11-r9700-vulkan-batch06-2026-12-03-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 19 input tokens</span><span class="lab-repeat-value">100.6–106.3 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:50.293785075579%;--plot-width:2.865917670028%"></b><i style="--plot-x:50.293785075579%;--plot-y:25.000000000000%"></i><i style="--plot-x:52.552987909188%;--plot-y:50.000000000000%"></i><i style="--plot-x:53.159702745607%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,559 input tokens</span><span class="lab-repeat-value">99.46–100.3 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:49.727888991439%;--plot-width:0.433832398322%"></b><i style="--plot-x:49.727888991439%;--plot-y:25.000000000000%"></i><i style="--plot-x:50.126720349042%;--plot-y:50.000000000000%"></i><i style="--plot-x:50.161721389761%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 19 input tokens</span><span class="lab-repeat-value">0.06448–0.07835 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:1.612078774997%;--plot-width:0.346669825012%"></b><i style="--plot-x:1.958748600009%;--plot-y:25.000000000000%"></i><i style="--plot-x:1.635450049980%;--plot-y:50.000000000000%"></i><i style="--plot-x:1.612078774997%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,559 input tokens</span><span class="lab-repeat-value">2.015–2.076 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:50.386476850144%;--plot-width:1.506944824905%"></b><i style="--plot-x:51.893421675049%;--plot-y:25.000000000000%"></i><i style="--plot-x:50.386476850144%;--plot-y:50.000000000000%"></i><i style="--plot-x:50.398244350072%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 19 input tokens</span><span class="lab-repeat-value">300.2–375.2 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:15.009558718974%;--plot-width:3.748462803388%"></b><i style="--plot-x:15.009558718974%;--plot-y:25.000000000000%"></i><i style="--plot-x:18.601554698361%;--plot-y:50.000000000000%"></i><i style="--plot-x:18.758021522362%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,559 input tokens</span><span class="lab-repeat-value">1,732–1,785 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:86.620397728545%;--plot-width:2.636341167781%"></b><i style="--plot-x:86.620397728545%;--plot-y:25.000000000000%"></i><i style="--plot-x:89.256738896326%;--plot-y:50.000000000000%"></i><i style="--plot-x:89.237760586046%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 19 input tokens</strong> (Native timing): 100.58757015115884, 105.10597581837689, 106.319405491214 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,559 input tokens</strong> (Native timing): 99.45577798287769, 100.25344069808475, 100.32344277952119 tok/s</li>
<li><strong>Time to first token · Short workload · 19 input tokens</strong> (Recorded TTFT): 0.07834994400036521, 0.06541800199920544, 0.06448315099987667 s</li>
<li><strong>Time to first token · Substantial workload · 3,559 input tokens</strong> (Recorded TTFT): 2.0757368670019787, 2.0154590740057756, 2.0159297740028705 s</li>
<li><strong>Prompt processing · Short workload · 19 input tokens</strong> (Native prefill): 300.19117437947324, 372.03109396722215, 375.1604304472307 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,559 input tokens</strong> (Native prefill): 1,732.4079545708994, 1,785.1347779265252, 1,784.7552117209123 tok/s</li>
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


<a id="flint-v11-r9700-vulkan-batch06-2026-12-03-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/ad87adbd181ef3566004ad8d095f73c325142aa9/models/flint-v1.1/events/flint-v11-r9700-vulkan-batch06-2026-12-03/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `flint-v1.1-r9700-vulkan-batch06-not-configurable-2026-12-03` |
| Model | flint-v1.1 |
| Producer (model catalog) | RecursiveSI |
| Tested artifact | flint-v1.1 |
| Precision | UD-Q4_K_XL |
| Artifact SHA-256 | `22053cd4ac82aeb5b2cef4254e0d729635e0e9741796633788fbb9a06e577d59` |
| Campaign | `flint-v11-r9700-vulkan-batch06-2026-12-03` |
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
<summary>Event identity and recorded status</summary>

#### 2026-12-03: Recursive Flint v1.1: Model/Core and Advanced Coding

Historical event note, not current publication status: HUMAN_ACCEPTED: exact R9700 Vulkan deployment; website DEFERRED_BY_OWNER

Configuration: UD-Q4_K_XL: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, native reasoning available, not configurable · `flint-v1.1-r9700-vulkan-batch06-not-configurable-2026-12-03`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="flint-v1-1-localmaxxing-2026-12-04">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-04">2026-12-04</time>
<h3><a href="#flint-v1-1-localmaxxing-2026-12-04">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">UD-Q4_K_XL · AI PRO R9700 · llama.cpp (Vulkan) b12556</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>105.51 tok/s native generation on AMD Radeon AI PRO R9700 / Vulkan (UD-Q4_K_XL); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/flint-v1.1/events/flint-v1-1-localmaxxing-2026-12-04/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="flint-v1-1-localmaxxing-2026-12-04-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-04). Event: flint-v1-1-localmaxxing-2026-12-04. Configuration: flint-v1.1-r9700-vulkan-batch06-not-configurable-2026-12-03. Original evidence: https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/flint-v1.1/events/flint-v1-1-localmaxxing-2026-12-04/REPORT.md.</p>
<p><a href="#flint-v1-1-localmaxxing-2026-12-04" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/unsloth/flint-v1.1-GGUF?run=cmx99grhd01f2mf01i3ajvhl7) (`cmx99grhd01f2mf01i3ajvhl7`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 105.51 tok/s |
| Native prefill | 1207.21 tok/s |
| Client time to first token | 177.79 ms |
| Prompt / completion | 197 / 1024 tokens |
| Configured context capacity | 16,384 tokens |

###### Tested deployment

- Accelerator: AMD Radeon AI PRO R9700; one benchmark GPU.
- Runtime: llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7`; native backend: Vulkan. b12556 Release, GGML_VULKAN=ON, Mesa RADV 26.2.8.
- Model artifact: unsloth/flint-v1.1-GGUF; revision 3a53d35c54c9cc25c24d535df4d262e10ab04b33; GGUF UD-Q4_K_XL; 25105479424 bytes; sha256 22053cd4ac82aeb5b2cef4254e0d729635e0e9741796633788fbb9a06e577d59.
- Native reasoning: available, not configurable.

###### Measurement scope

LocalMaxxing canonical `code-v1`, temperature 0, one slot, two warmups and five timed requests. No prompt reuse was recorded; each request used a fresh nonce. Decode is the median timed observation; prefill and TTFT come from that same observation. Completion counts include native reasoning, with no separately measured reasoning-token breakdown. TTFT ends at the first streamed reasoning or content delta.

This is a **dedicated LocalMaxxing benchmark**, not a WELP performance observation, scientific score, context validation, or serving recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-04: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: UD-Q4_K_XL: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, native reasoning available, not configurable · `flint-v1.1-r9700-vulkan-batch06-not-configurable-2026-12-03`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Recursive Flint v1.1: Model/Core and Advanced Coding (2026-12-03)](#flint-v11-r9700-vulkan-batch06-2026-12-03).
- Performance is deployment-attributed, never model-quality credit. [Recursive Flint v1.1: Model/Core and Advanced Coding (2026-12-03)](#flint-v11-r9700-vulkan-batch06-2026-12-03).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Recursive Flint v1.1: Model/Core and Advanced Coding (2026-12-03)](#flint-v11-r9700-vulkan-batch06-2026-12-03).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>UD-Q4_K_XL: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, native reasoning available, not configurable<small>GGUF · UD-Q4_K_XL · llama.cpp b12556 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning NOT_CONFIGURABLE · 2 events</small></summary>

- Full profile name: UD-Q4_K_XL: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, native reasoning available, not configurable.
- Profile identity: `flint-v1.1-r9700-vulkan-batch06-not-configurable-2026-12-03`.
- Status: current.
- Deployment topology (as recorded): Native reasoning available, not configurable; FlashAttention on; 50/50 transformer layers GPU-resident; one slot; 16384 configured tokens; kernel 7.3.6-200.fc44.x86_64; Mesa RADV 26.2.8-1.fc44. Not a serving recommendation.
- Artifact (as recorded): unsloth/flint-v1.1-GGUF; revision 3a53d35c54c9cc25c24d535df4d262e10ab04b33; GGUF UD-Q4_K_XL; 25105479424 bytes; sha256 22053cd4ac82aeb5b2cef4254e0d729635e0e9741796633788fbb9a06e577d59
- Artifact revision: 3a53d35c54c9cc25c24d535df4d262e10ab04b33.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: NOT_CONFIGURABLE.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/flint-v1.1/profiles/flint-v1.1-r9700-vulkan-batch06-not-configurable-2026-12-03/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-04)](/evaluations/flint-v1-1#flint-v1-1-localmaxxing-2026-12-04); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)
- [Recursive Flint v1.1: Model/Core and Advanced Coding (2026-12-03)](/evaluations/flint-v1-1#flint-v11-r9700-vulkan-batch06-2026-12-03); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models/flint-v1.1)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-03 Model/Core + Advanced Coding</summary>

- Campaign: `flint-v11-r9700-vulkan-batch06-2026-12-03`
- Export disposition: WEBSITE_READY; publication date 2026-12-03
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/ad87adbd181ef3566004ad8d095f73c325142aa9/models/flint-v1.1/events/flint-v11-r9700-vulkan-batch06-2026-12-03/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-04
- Historical acceptance basis (including publication scope at the time, not current site status): The owner reviewed the consolidated Batch 06 scientific report and accepted Model/Core and Advanced Coding for this exact deployment, including original failures, budget limits, measured performance, scientific caveats and artifact provenance limits. Central registry publication only; website publication is DEFERRED_BY_OWNER.
- Review source SHA-256: `65ae627652dff98bf3413fe884641190d5bceac4d535df175e5b5de7e5682377`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `f7dc79ba9df4e9701c8c4e51dde67e976daab0d84de0d0110ea2c0c2699418ac` |
| coding | `f490aa2ae8fcb2c42fbc15bfd037e81639737561cb700d8a1f43b90ac6d76cd3` |

- Artifact revision: 3a53d35c54c9cc25c24d535df4d262e10ab04b33
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-03`, event_id `flint-v11-r9700-vulkan-batch06-2026-12-03`, event_type `welp-recharacterization`, model_id `flint-v1.1`, profile_id `flint-v1.1-r9700-vulkan-batch06-not-configurable-2026-12-03`
- Export source pin: repository-cache WumboLabs/evaluations @ `ad87adbd181ef3566004ad8d095f73c325142aa9` path models/flint-v1.1/events/flint-v11-r9700-vulkan-batch06-2026-12-03/website-publication.json sha256 `497317b6e5b11f480178c528461177d851527b3a5a410b95e272058ba04ee416`

<p><small>Historical publication provenance note (as recorded): Direct owner scientific acceptance (2026-12-04 UTC), decision-source SHA-256 65ae627652dff98bf3413fe884641190d5bceac4d535df175e5b5de7e5682377. Website publication DEFERRED_BY_OWNER.</small></p>

</details>

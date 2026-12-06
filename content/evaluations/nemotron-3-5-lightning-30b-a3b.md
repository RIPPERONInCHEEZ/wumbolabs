+++
title = "NVIDIA Nemotron 3.5 Lightning 30B-A3B"
description = "Tested configurations, results, and original evidence for NVIDIA Nemotron 3.5 Lightning 30B-A3B."
template = "lab_model.html"
weight = 17

[extra]
kind = "model"
model_id = "nemotron-3.5-lightning-30b-a3b"
vendor = "NVIDIA"
findings_first = true
catalog_artifact = "GGUF · Q4_0"
catalog_profile_id = "nemotron-3.5-lightning-30b-a3b-r9700-vulkan-batch06-on-2026-12-03"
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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>51</strong> PASS</li><li class="is-fail"><strong>5</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:51"></span><span class="is-fail" style="flex-grow:5"></span></div>
</div>

3 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03">2026-12-03 event</a> · Q4_0 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03">2026-12-03 event</a> · Q4_0 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>56 scored capability checks · 51 PASS · 5 FAIL</span><span class="lab-chart-source">2026-12-03 · Q4_0 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="6" height="10"/><rect class="lab-bar-fail" x="6" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>6</b> PASS · <b>0</b> FAIL · 6 scored<small>2 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="5" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>5</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">3 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-03 · Q4_0 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 35 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>120.9–125.2 tok/s</dd>
<dt>Substantial workload · 3,875 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>123–127.7 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 35 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.07978–0.09326 s</dd>
<dt>Substantial workload · 3,875 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>1.472–1.61 s</dd>
</dl></div>
</div>

[View the full measurements](#nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-04)](#nemotron-3-5-lightning-30b-a3b-localmaxxing-2026-12-04) · Q4_0 · AI PRO R9700 · llama.cpp (Vulkan) b12556.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-03">2026-12-03</time>
<h3><a href="#nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_0 · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 51 PASS · 5 FAIL · 56 scored. 3 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reliability 5 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/ad87adbd181ef3566004ad8d095f73c325142aa9/models/nemotron-3.5-lightning-30b-a3b/events/nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03/REPORT.md">Original report</a>
<a href="#nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-12-03). Event: nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03. Configuration: nemotron-3.5-lightning-30b-a3b-r9700-vulkan-batch06-on-2026-12-03. Original evidence: https://github.com/WumboLabs/evaluations/blob/ad87adbd181ef3566004ad8d095f73c325142aa9/models/nemotron-3.5-lightning-30b-a3b/events/nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03/REPORT.md.</p>
<p><a href="#nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03" data-citation-permalink>Permanent event link</a></p>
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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>51</strong> PASS</li><li class="is-fail"><strong>5</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:51"></span><span class="is-fail" style="flex-grow:5"></span></div>
</div>

3 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 53 PASS, 5 FAIL, 3 NOT_EVALUABLE.

**Negative or limited outcomes:** 5 FAIL; 3 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `context-multidocument-v3-6144-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-multidocument-v3-8192-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-repo-state` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-unknown` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE_WITH_DOCUMENTED_LIMITATIONS.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 6 | 0 | 8 | 6 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 0 | 6 | 5 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| reliability | 15 | 5 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **17.52 GiB** (18,813,550,592 bytes).


<a id="nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 35 input tokens</span><span class="lab-repeat-value">120.9–125.2 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:60.434934765407%;--plot-width:2.170757839186%"></b><i style="--plot-x:60.434934765407%;--plot-y:25.000000000000%"></i><i style="--plot-x:61.751221561229%;--plot-y:50.000000000000%"></i><i style="--plot-x:62.605692604593%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,875 input tokens</span><span class="lab-repeat-value">123–127.7 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:61.480591183510%;--plot-width:2.346326995175%"></b><i style="--plot-x:61.480591183510%;--plot-y:25.000000000000%"></i><i style="--plot-x:63.826918178685%;--plot-y:50.000000000000%"></i><i style="--plot-x:62.745606334655%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 35 input tokens</span><span class="lab-repeat-value">0.07978–0.09326 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:3.989153449947%;--plot-width:0.673882949923%"></b><i style="--plot-x:4.663036399870%;--plot-y:25.000000000000%"></i><i style="--plot-x:4.111511550218%;--plot-y:50.000000000000%"></i><i style="--plot-x:3.989153449947%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,875 input tokens</span><span class="lab-repeat-value">1.472–1.61 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:73.621556649960%;--plot-width:6.865600300080%"></b><i style="--plot-x:80.487156950039%;--plot-y:25.000000000000%"></i><i style="--plot-x:73.754240800190%;--plot-y:50.000000000000%"></i><i style="--plot-x:73.621556649960%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 35 input tokens</span><span class="lab-repeat-value">383.4–451.4 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:9.585574531950%;--plot-width:1.699942602689%"></b><i style="--plot-x:9.585574531950%;--plot-y:25.000000000000%"></i><i style="--plot-x:11.040034318735%;--plot-y:50.000000000000%"></i><i style="--plot-x:11.285517134639%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,875 input tokens</span><span class="lab-repeat-value">2,417–2,643 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:60.419917648042%;--plot-width:5.665402849561%"></b><i style="--plot-x:60.419917648042%;--plot-y:25.000000000000%"></i><i style="--plot-x:66.017002572534%;--plot-y:50.000000000000%"></i><i style="--plot-x:66.085320497603%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 35 input tokens</strong> (Native timing): 120.86986953081409, 123.50244312245769, 125.21138520918674 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,875 input tokens</strong> (Native timing): 122.96118236702009, 127.6538363573708, 125.49121266931004 tok/s</li>
<li><strong>Time to first token · Short workload · 35 input tokens</strong> (Recorded TTFT): 0.09326072799740359, 0.08223023100435967, 0.0797830689989496 s</li>
<li><strong>Time to first token · Substantial workload · 3,875 input tokens</strong> (Recorded TTFT): 1.6097431390007841, 1.4750848160038004, 1.4724311329991906 s</li>
<li><strong>Prompt processing · Short workload · 35 input tokens</strong> (Native prefill): 383.42298127800353, 441.6013727494101, 451.4206853855777 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,875 input tokens</strong> (Native prefill): 2,416.7967059216817, 2,640.680102901341, 2,643.4128199041143 tok/s</li>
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


<a id="nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/ad87adbd181ef3566004ad8d095f73c325142aa9/models/nemotron-3.5-lightning-30b-a3b/events/nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `nemotron-3.5-lightning-30b-a3b-r9700-vulkan-batch06-on-2026-12-03` |
| Model | nemotron-3.5-lightning-30b-a3b |
| Producer (model catalog) | NVIDIA |
| Tested artifact | nemotron-3.5-lightning-30b-a3b |
| Precision | Q4_0 |
| Artifact SHA-256 | `b09a3de2c7459c63590e23f4ddc52670d12dc7c28fd834e71cb6c917423b133b` |
| Campaign | `nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03` |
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

#### 2026-12-03: NVIDIA Nemotron 3.5 Lightning 30B-A3B: Model/Core and Advanced Coding

Historical event note, not current publication status: HUMAN_ACCEPTED: exact R9700 Vulkan deployment; website DEFERRED_BY_OWNER

Configuration: Q4_0: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, native reasoning ON · `nemotron-3.5-lightning-30b-a3b-r9700-vulkan-batch06-on-2026-12-03`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="nemotron-3-5-lightning-30b-a3b-localmaxxing-2026-12-04">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-04">2026-12-04</time>
<h3><a href="#nemotron-3-5-lightning-30b-a3b-localmaxxing-2026-12-04">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">Q4_0 · AI PRO R9700 · llama.cpp (Vulkan) b12556</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>129.65 tok/s native generation on AMD Radeon AI PRO R9700 / Vulkan (Q4_0); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/nemotron-3.5-lightning-30b-a3b/events/nemotron-3-5-lightning-30b-a3b-localmaxxing-2026-12-04/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="nemotron-3-5-lightning-30b-a3b-localmaxxing-2026-12-04-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-04). Event: nemotron-3-5-lightning-30b-a3b-localmaxxing-2026-12-04. Configuration: nemotron-3.5-lightning-30b-a3b-r9700-vulkan-batch06-on-2026-12-03. Original evidence: https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/nemotron-3.5-lightning-30b-a3b/events/nemotron-3-5-lightning-30b-a3b-localmaxxing-2026-12-04/REPORT.md.</p>
<p><a href="#nemotron-3-5-lightning-30b-a3b-localmaxxing-2026-12-04" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF?run=cmx99v5ch01fcmf01fjb620vs) (`cmx99v5ch01fcmf01fjb620vs`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 129.65 tok/s |
| Native prefill | 1418.08 tok/s |
| Client time to first token | 163.33 ms |
| Prompt / completion | 229 / 1024 tokens |
| Configured context capacity | 16,384 tokens |

###### Tested deployment

- Accelerator: AMD Radeon AI PRO R9700; one benchmark GPU.
- Runtime: llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7`; native backend: Vulkan. b12556 Release, GGML_VULKAN=ON, Mesa RADV 26.2.8.
- Model artifact: ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF; revision 75d8aba6a80eb9481ae3802f39ed8abb06d6e2e0; GGUF Q4_0; 18898091616 bytes; sha256 b09a3de2c7459c63590e23f4ddc52670d12dc7c28fd834e71cb6c917423b133b.
- Native reasoning: on.

###### Measurement scope

LocalMaxxing canonical `code-v1`, temperature 0, one slot, two warmups and five timed requests. No prompt reuse was recorded; each request used a fresh nonce. Decode is the median timed observation; prefill and TTFT come from that same observation. Completion counts include native reasoning, with no separately measured reasoning-token breakdown. TTFT ends at the first streamed reasoning or content delta.

This is a **dedicated LocalMaxxing benchmark**, not a WELP performance observation, scientific score, context validation, or serving recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-04: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: Q4_0: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, native reasoning ON · `nemotron-3.5-lightning-30b-a3b-r9700-vulkan-batch06-on-2026-12-03`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [NVIDIA Nemotron 3.5 Lightning 30B-A3B: Model/Core and Advanced Coding (2026-12-03)](#nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03).
- Performance is deployment-attributed, never model-quality credit. [NVIDIA Nemotron 3.5 Lightning 30B-A3B: Model/Core and Advanced Coding (2026-12-03)](#nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [NVIDIA Nemotron 3.5 Lightning 30B-A3B: Model/Core and Advanced Coding (2026-12-03)](#nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_0: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, native reasoning ON<small>GGUF · Q4_0 · llama.cpp b12556 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 2 events</small></summary>

- Full profile name: Q4_0: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, native reasoning ON.
- Profile identity: `nemotron-3.5-lightning-30b-a3b-r9700-vulkan-batch06-on-2026-12-03`.
- Status: current.
- Deployment topology (as recorded): Native reasoning ON; FlashAttention on; 53/53 transformer layers GPU-resident; one slot; 16384 configured tokens; kernel 7.3.6-200.fc44.x86_64; Mesa RADV 26.2.8-1.fc44. Not a serving recommendation.
- Artifact (as recorded): ggml-org/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF; revision 75d8aba6a80eb9481ae3802f39ed8abb06d6e2e0; GGUF Q4_0; 18898091616 bytes; sha256 b09a3de2c7459c63590e23f4ddc52670d12dc7c28fd834e71cb6c917423b133b
- Artifact revision: 75d8aba6a80eb9481ae3802f39ed8abb06d6e2e0.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 0, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/nemotron-3.5-lightning-30b-a3b/profiles/nemotron-3.5-lightning-30b-a3b-r9700-vulkan-batch06-on-2026-12-03/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-04)](/evaluations/nemotron-3-5-lightning-30b-a3b#nemotron-3-5-lightning-30b-a3b-localmaxxing-2026-12-04); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)
- [NVIDIA Nemotron 3.5 Lightning 30B-A3B: Model/Core and Advanced Coding (2026-12-03)](/evaluations/nemotron-3-5-lightning-30b-a3b#nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/nemotron-3.5-lightning-30b-a3b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-03 Model/Core + Advanced Coding</summary>

- Campaign: `nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03`
- Export disposition: WEBSITE_READY; publication date 2026-12-03
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/ad87adbd181ef3566004ad8d095f73c325142aa9/models/nemotron-3.5-lightning-30b-a3b/events/nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-04
- Historical acceptance basis (including publication scope at the time, not current site status): The owner reviewed the consolidated Batch 06 scientific report and accepted Model/Core and Advanced Coding for this exact deployment, including original failures, budget limits, measured performance, scientific caveats and artifact provenance limits. Central registry publication only; website publication is DEFERRED_BY_OWNER.
- Review source SHA-256: `65ae627652dff98bf3413fe884641190d5bceac4d535df175e5b5de7e5682377`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `dc3ac803ec7a81953edc20c60bd5822628de4f3375e8f54b71012b10ac651051` |
| coding | `6dfa5f169a5d833350e4dca36ee6788042743feac30909a3951b945f6bf2dbcd` |

- Artifact revision: 75d8aba6a80eb9481ae3802f39ed8abb06d6e2e0
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-03`, event_id `nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03`, event_type `welp-recharacterization`, model_id `nemotron-3.5-lightning-30b-a3b`, profile_id `nemotron-3.5-lightning-30b-a3b-r9700-vulkan-batch06-on-2026-12-03`
- Export source pin: repository-cache WumboLabs/evaluations @ `ad87adbd181ef3566004ad8d095f73c325142aa9` path models/nemotron-3.5-lightning-30b-a3b/events/nemotron-35-lightning-30b-a3b-r9700-vulkan-batch06-2026-12-03/website-publication.json sha256 `ad158b9ca084833c9bb0cc5a6aeee73c80eb1da1e64a80dcb2c7e7806142bc66`

<p><small>Historical publication provenance note (as recorded): Direct owner scientific acceptance (2026-12-04 UTC), decision-source SHA-256 65ae627652dff98bf3413fe884641190d5bceac4d535df175e5b5de7e5682377. Website publication DEFERRED_BY_OWNER.</small></p>

</details>

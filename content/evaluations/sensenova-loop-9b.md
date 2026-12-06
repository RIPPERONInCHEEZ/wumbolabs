+++
title = "SenseNova-Loop-9B"
description = "Tested configurations, results, and original evidence for SenseNova-Loop-9B."
template = "lab_model.html"
weight = 11

[extra]
kind = "model"
model_id = "sensenova-loop-9b"
vendor = "SenseNova"
findings_first = true
catalog_artifact = "GGUF · Q5_K_M"
catalog_profile_id = "sensenova-loop-9b-rtx5070-cuda-batch08-on-2026-12-05"
profile_count = 1
event_count = 2
latest_evidence_date = 2026-12-05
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

### Advanced Long Context {#advanced-long-context-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05">2026-12-05 event</a> · Q5_K_M · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>49</strong> PASS</li><li class="is-fail"><strong>9</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:49"></span><span class="is-fail" style="flex-grow:9"></span></div>
</div>

1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05">2026-12-05 event</a> · Q5_K_M · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>58 scored capability checks · 49 PASS · 9 FAIL</span><span class="lab-chart-source">2026-12-05 · Q5_K_M · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>2</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>4</b> FAIL · 19 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>1</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>1</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-05 · Q5_K_M · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 29 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>43.18–44.04 tok/s</dd>
<dt>Substantial workload · 3,629 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>42.34–42.96 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 29 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.1351–0.2127 s</dd>
<dt>Substantial workload · 3,629 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>2.087–2.096 s</dd>
</dl></div>
</div>

[View the full measurements](#sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-05)](#sensenova-loop-9b-localmaxxing-2026-12-05) · Q5_K_M · RTX 5070 · llama.cpp (CUDA) b0.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-05">2026-12-05</time>
<h3><a href="#sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05">Advanced Long Context + Model/Core</a></h3>
<p class="evaluation-condition">Q5_K_M · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Long Context:</strong> 3 PASS · 3 recorded</li>
<li><strong>Model/Core:</strong> 49 PASS · 9 FAIL · 58 scored. 1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Instruction following 1 FAIL · Reasoning 2 FAIL · Reliability 4 FAIL · Structured output 1 FAIL · Tool use 1 FAIL</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/sensenova-loop-9b/events/sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05/REPORT.md">Original report</a>
<a href="#sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Long Context + Model/Core (2026-12-05). Event: sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05. Configuration: sensenova-loop-9b-rtx5070-cuda-batch08-on-2026-12-05. Original evidence: https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/sensenova-loop-9b/events/sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05/REPORT.md.</p>
<p><a href="#sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

The isolated loop port uses base `7258196bf3df9cd7d78e8a00111f5412cf8c55da` plus [PR #32588](https://github.com/ggml-org/llama.cpp/pull/32588) diff SHA-256 `014f15d0a3241b078c8c791f7c6786571d7c78a98339959f73f580abb2d441e4`. Full-checkpoint numerical parity was not demonstrated. No MTP, speculative decoding, or vision. Actual Advanced input lengths were 6,939 / 6,968 / 10,358 tokens, below the nominal 8,192 / 8,192 / 12,288 labels. Neither 16,384 configured nor 524,288 advertised is a demonstrated useful-context frontier.

The independent reviewers used supplied evidence projections, without disk inspection or independent replay. Canonical offline replay is a separate verification.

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

##### advanced-long-context (long-context-advanced/1)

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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>49</strong> PASS</li><li class="is-fail"><strong>9</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:49"></span><span class="is-fail" style="flex-grow:9"></span></div>
</div>

1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 51 PASS, 9 FAIL, 1 NOT_EVALUABLE.

**Negative or limited outcomes:** 9 FAIL; 1 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `document-synthesis-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `hall-fake-cuda` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `multi-turn-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-schema-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-permission-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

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
| reasoning | 4 | 2 | 6 | 6 | COMPLETE |
| reliability | 15 | 4 | 20 | 19 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| structured_output | 1 | 1 | 2 | 2 | COMPLETE |
| tool_use | 2 | 1 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **6.84 GiB** (7,342,129,152 bytes).


<a id="sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">43.18–44.04 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:53.970437599752%;--plot-width:1.075907626629%"></b><i style="--plot-x:53.970437599752%;--plot-y:25.000000000000%"></i><i style="--plot-x:55.046345226381%;--plot-y:50.000000000000%"></i><i style="--plot-x:55.022699709632%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">42.34–42.96 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:52.921770225072%;--plot-width:0.778154595033%"></b><i style="--plot-x:52.921770225072%;--plot-y:25.000000000000%"></i><i style="--plot-x:53.644438062132%;--plot-y:50.000000000000%"></i><i style="--plot-x:53.699924820105%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">0.1351–0.2127 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:3.376376300002%;--plot-width:1.940291624487%"></b><i style="--plot-x:5.316667924490%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.695054849959%;--plot-y:50.000000000000%"></i><i style="--plot-x:3.376376300002%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">2.087–2.096 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:52.184434799710%;--plot-width:0.214041350409%"></b><i style="--plot-x:52.184434799710%;--plot-y:25.000000000000%"></i><i style="--plot-x:52.398476150120%;--plot-y:50.000000000000%"></i><i style="--plot-x:52.348767775402%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">138.7–220.2 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:6.936073321470%;--plot-width:4.071540910995%"></b><i style="--plot-x:6.936073321470%;--plot-y:25.000000000000%"></i><i style="--plot-x:10.058408135518%;--plot-y:50.000000000000%"></i><i style="--plot-x:11.007614232466%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">1,741–1,750 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:87.048965702851%;--plot-width:0.447417747819%"></b><i style="--plot-x:87.496383450670%;--plot-y:25.000000000000%"></i><i style="--plot-x:87.098689607535%;--plot-y:50.000000000000%"></i><i style="--plot-x:87.048965702851%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 29 input tokens</strong> (Native timing): 43.17635007980181, 44.03707618110476, 44.01815976770555 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,629 input tokens</strong> (Native timing): 42.33741618005777, 42.91555044970545, 42.959939856084205 tok/s</li>
<li><strong>Time to first token · Short workload · 29 input tokens</strong> (Recorded TTFT): 0.21266671697958373, 0.14780219399835914, 0.13505505200009793 s</li>
<li><strong>Time to first token · Substantial workload · 3,629 input tokens</strong> (Recorded TTFT): 2.0873773919884115, 2.095939046004787, 2.0939507110160775 s</li>
<li><strong>Prompt processing · Short workload · 29 input tokens</strong> (Native prefill): 138.72146642940513, 201.1681627103595, 220.15228464931258 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,629 input tokens</strong> (Native prefill): 1,749.9276690134052, 1,741.9737921507017, 1,740.979314057029 tok/s</li>
</ul></details>


<a id="sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/sensenova-loop-9b/events/sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `sensenova-loop-9b-rtx5070-cuda-batch08-on-2026-12-05` |
| Model | sensenova-loop-9b |
| Producer (model catalog) | SenseNova |
| Tested artifact | sensenova-loop-9b |
| Precision | Q5_K_M |
| Artifact SHA-256 | `515b9b32e61dcb1d894a9baf4abd602ba54acb503ccd6b4c44ea7028f3ff81a6` |
| Campaign | `sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05` |
| Record date | 2026-12-05 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b0-7258196bf3df9cd7d78e8a00111f5412cf8c55da-sensenova-pr32588 |
| Runtime backend | `CUDA` |
| Hardware | NVIDIA GeForce RTX 5070 |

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

49 PASS / 9 FAIL / 1 BUDGET_LIMITED across 59 capability identities; both separate performance workloads measured. Coverage: `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`.

- `coding`: `DEFERRED`.
- `long-context`: `ADVANCE`.
- `reasoning`: `DEFERRED`.
- `tool-use`: `NOT_ELIGIBLE`.

##### Practical Context: measured prompt geometry

8/8 Practical Context cases passed. Measured 99.268–99.707% of task-specific targets; largest rendered prompt 8,168 tokens. Configured 16,384 is not a useful-context default or maximum.

Occupancy is the full native render against each frozen target. Depths use the controlled span for family A and full render for Multi-Document.

| Unit | Target tokens | Rendered tokens | Occupancy | Marker depths (%) | Outcome |
|---|---:|---:|---:|---|---|
| `context-family-a-v3-3072-seed-314159` | 3,072 | 3,055 | 99.447% | 1.983, 25.017, 49.802, 74.719, 94.746 | PASS |
| `context-family-a-v3-3072-seed-42` | 3,072 | 3,054 | 99.414% | 2.017, 24.959, 49.917, 74.744, 94.744 | PASS |
| `context-family-a-v3-4096-seed-314159` | 4,096 | 4,080 | 99.609% | 2.000, 24.907, 49.815, 74.599, 94.545 | PASS |
| `context-family-a-v3-4096-seed-42` | 4,096 | 4,067 | 99.292% | 2.006, 24.988, 49.901, 74.839, 94.948 | PASS |
| `context-family-a-v3-8192-seed-314159` | 8,192 | 8,134 | 99.292% | 1.999, 24.985, 49.994, 74.941, 94.880 | PASS |
| `context-family-a-v3-8192-seed-42` | 8,192 | 8,135 | 99.304% | 1.999, 24.957, 49.877, 74.907, 94.856 | PASS |
| `context-multidocument-v3-6144-seed-42` | 6,144 | 6,099 | 99.268% | 5.903, 29.890, 44.089, 54.829, 67.847, 81.768, 92.786 | PASS |
| `context-multidocument-v3-8192-seed-42` | 8,192 | 8,168 | 99.707% | 5.877, 29.811, 43.805, 54.652, 67.605, 81.721, 92.703 | PASS |

##### Advanced Long Context: independent result

3 PASS / 0 FAIL / 0 BUDGET_LIMITED over three witness-selected tasks, `long-context-advanced/1`.

- `advanced-lc-retention-01`: PASS (10,358 native prompt tokens).
- `advanced-lc-retrieval-01`: PASS (6,939 native prompt tokens).
- `advanced-lc-synthesis-01`: PASS (6,968 native prompt tokens).


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-05: SenseNova-Loop-9B: Model/Core and Advanced Long Context

HUMAN_ACCEPTED: exact RTX 5070 CUDA deployment

Configuration: Q5_K_M: llama.cpp / RTX 5070 CUDA, reasoning ON · `sensenova-loop-9b-rtx5070-cuda-batch08-on-2026-12-05`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="sensenova-loop-9b-localmaxxing-2026-12-05">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-05">2026-12-05</time>
<h3><a href="#sensenova-loop-9b-localmaxxing-2026-12-05">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">Q5_K_M · RTX 5070 · llama.cpp (CUDA) b0</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>44.81 tok/s native generation on RTX 5070 CUDA (Q5_K_M); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/sensenova-loop-9b/events/sensenova-loop-9b-localmaxxing-2026-12-05/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="sensenova-loop-9b-localmaxxing-2026-12-05-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-05). Event: sensenova-loop-9b-localmaxxing-2026-12-05. Configuration: sensenova-loop-9b-rtx5070-cuda-batch08-on-2026-12-05. Original evidence: https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/sensenova-loop-9b/events/sensenova-loop-9b-localmaxxing-2026-12-05/REPORT.md.</p>
<p><a href="#sensenova-loop-9b-localmaxxing-2026-12-05" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/sensenova/SenseNova-Loop-9B-GGUF?run=cmxb952yb000xnx019pcawipf) (`cmxb952yb000xnx019pcawipf`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 44.81 tok/s |
| Native prefill | 745.46 tok/s |
| Client time to first token | 295.48 ms |
| Prompt / completion | 218 / 1024 tokens |
| Configured context capacity | 16,384 tokens |
| Sampled peak VRAM | 6,938 MiB |

###### Tested deployment

- Accelerator: NVIDIA GeForce RTX 5070 / CUDA; one GPU.
- Runtime: llama.cpp `b0-7258196bf3df9cd7d78e8a00111f5412cf8c55da-sensenova-pr32588`; native SM120a, CUDA 12.8.1; NVIDIA driver 595.112.07.
- Model artifact: sensenova/SenseNova-Loop-9B-GGUF; revision 921744aac9f0f2d4b55908b2e06def8056236867; GGUF Q5_K_M; 6668502016 bytes; SHA-256 515b9b32e61dcb1d894a9baf4abd602ba54acb503ccd6b4c44ea7028f3ff81a6.
- Native reasoning: ON. FlashAttention off. No MTP or speculative decoding.

###### Measurement scope

LocalMaxxing canonical `code-v1`, greedy, one slot, two warmups and five timed requests. No reported prompt reuse. Decode is the median timed observation (timed-3); prefill and TTFT are from that same observation, not separately selected medians. TTFT ends at the first streamed reasoning or content delta. Native token counts are inclusive.

This is a **dedicated LocalMaxxing benchmark**, not WELP science, context validation, or a deployment recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-05: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: Q5_K_M: llama.cpp / RTX 5070 CUDA, reasoning ON · `sensenova-loop-9b-rtx5070-cuda-batch08-on-2026-12-05`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [SenseNova-Loop-9B: Model/Core and Advanced Long Context (2026-12-05)](#sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05).
- Performance is deployment-attributed, never model-quality credit. [SenseNova-Loop-9B: Model/Core and Advanced Long Context (2026-12-05)](#sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [SenseNova-Loop-9B: Model/Core and Advanced Long Context (2026-12-05)](#sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q5_K_M: llama.cpp / RTX 5070 CUDA, reasoning ON<small>GGUF · Q5_K_M · llama.cpp b0 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning ON · 2 events</small></summary>

- Full profile name: Q5_K_M: llama.cpp / RTX 5070 CUDA, reasoning ON.
- Profile identity: `sensenova-loop-9b-rtx5070-cuda-batch08-on-2026-12-05`.
- Status: current.
- Deployment topology (as recorded): Native reasoning ON; FlashAttention off; one slot; 16,384 configured tokens; NVIDIA 595.112.07; CUDA 12.8.1 native SM120a. Not a serving recommendation. 32 physical trunk layers; two visits to zero-based [4, 28), 56 logical layer executions with shared weights and separate per-visit state. llama.cpp reports 58/58 offload bookkeeping, not 58 distinct trunk weight sets.
- Artifact (as recorded): sensenova/SenseNova-Loop-9B-GGUF; revision 921744aac9f0f2d4b55908b2e06def8056236867; GGUF Q5_K_M; 6668502016 bytes; SHA-256 515b9b32e61dcb1d894a9baf4abd602ba54acb503ccd6b4c44ea7028f3ff81a6
- Artifact revision: 921744aac9f0f2d4b55908b2e06def8056236867.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b0-7258196bf3df9cd7d78e8a00111f5412cf8c55da-sensenova-pr32588.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.2, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/sensenova-loop-9b/profiles/sensenova-loop-9b-rtx5070-cuda-batch08-on-2026-12-05/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-05)](/evaluations/sensenova-loop-9b#sensenova-loop-9b-localmaxxing-2026-12-05); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)
- [SenseNova-Loop-9B: Model/Core and Advanced Long Context (2026-12-05)](/evaluations/sensenova-loop-9b#sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/sensenova-loop-9b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-05 Advanced Long Context + Model/Core</summary>

- Campaign: `sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05`
- Export disposition: WEBSITE_READY; publication date 2026-12-05
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/sensenova-loop-9b/events/sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-05
- Historical acceptance basis (including publication scope at the time, not current site status): Accepted exact SenseNova Loop Q5_K_M deployment, original Model/Core and Advanced Long Context. All eight Practical Context cases and three Advanced cases passed; native Advanced prompts were 6939, 6968 and 10358 tokens. Configured 16384 and advertised 524288 tokens are not demonstrated frontiers. The isolated loop port lacks demonstrated full-model numeric parity.
- Review source SHA-256: `b7100f2442d883f8a2fecff6b45fffc43a3a4bcf99e28d3ebc196eff056fb091`

| Section | Manifest SHA-256 |
|---|---|
| advanced-long-context | `f639cffc6892a75e1a28fcb8dbf093996186392f314e26d36dbff00dec6a7279` |
| baseline | `db0f3f1dec442e782b4f415fa762d2c148bcb762edbc4a4d4d1a49e4056c83ab` |

- Artifact revision: 921744aac9f0f2d4b55908b2e06def8056236867
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-05`, event_id `sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05`, event_type `welp-recharacterization`, model_id `sensenova-loop-9b`, profile_id `sensenova-loop-9b-rtx5070-cuda-batch08-on-2026-12-05`
- Export source pin: repository-cache WumboLabs/evaluations @ `e42dc20822734031384b13dfc209ddfee691e97c` path models/sensenova-loop-9b/events/sensenova-loop-9b-rtx5070-cuda-batch08-2026-12-05/website-publication.json sha256 `fef67d968e3a920c509db84c6460dd7fc3da8f4160aa7bc53de11ab72c6f4d40`

<p><small>Historical publication provenance note (as recorded): Owner-dated acceptance 2026-12-05; decision-source SHA-256 b7100f2442d883f8a2fecff6b45fffc43a3a4bcf99e28d3ebc196eff056fb091.</small></p>

</details>

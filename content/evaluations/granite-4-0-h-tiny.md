+++
title = "IBM Granite 4.0-H-Tiny"
description = "Tested configurations, results, and original evidence for IBM Granite 4.0-H-Tiny."
template = "lab_model.html"
weight = 2

[extra]
kind = "model"
model_id = "granite-4.0-h-tiny"
vendor = "IBM"
findings_first = true
catalog_artifact = "Q8_0"
catalog_profile_id = "granite-4.0-h-tiny-rtx5070-cuda-batch11-localmaxxing-2026-12-06"
profile_count = 2
event_count = 2
latest_evidence_date = 2026-12-06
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
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>40</strong> PASS</li><li class="is-fail"><strong>19</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:40"></span><span class="is-fail" style="flex-grow:19"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06">2026-12-06 event</a> · Q8_0 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 40 PASS · 19 FAIL</span><span class="lab-chart-source">2026-12-06 · Q8_0 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>1</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="3" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>3</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="10" height="10"/><rect class="lab-bar-fail" x="10" width="5" height="10"/></svg></span><span class="lab-cap-count"><b>10</b> PASS · <b>5</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>4</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="16" height="10"/><rect class="lab-bar-fail" x="16" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>16</b> PASS · <b>4</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>2</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-06 · Q8_0 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 47 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>154.2–154.6 tok/s</dd>
<dt>Substantial workload · 3,587 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>152.9–153.6 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 47 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.1077–0.1581 s</dd>
<dt>Substantial workload · 3,587 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.8197–0.8226 s</dd>
</dl></div>
</div>

[View the full measurements](#granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-06)](#granite-4-0-h-tiny-localmaxxing-2026-12-06) · Q8_0 · RTX 5070 · llama.cpp (CUDA) b12556.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-06">2026-12-06</time>
<h3><a href="#granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06">Model/Core</a></h3>
<p class="evaluation-condition">Q8_0 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 40 PASS · 19 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Coding 1 FAIL · Context 3 FAIL · Instruction following 5 FAIL · Reasoning 4 FAIL · Reliability 4 FAIL · Tool use 2 FAIL</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/granite-4.0-h-tiny/events/granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06/REPORT.md">Original report</a>
<a href="#granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core (2026-12-06). Event: granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06. Configuration: granite-4.0-h-tiny-rtx5070-cuda-batch11-not-configurable-2026-12-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/granite-4.0-h-tiny/events/granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06/REPORT.md.</p>
<p><a href="#granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

**Advanced disposition:** The scored recovery task passed; selection and permission failed. All four Advanced sections were NOT_ELIGIBLE and none was dispatched or scored.

| Scientific section | Generation exchanges completed / attempted | Median native decode / prefill tok/s | Non-stream first HTTP body byte / client end-to-end ms (n) | Stream TTFT / client end-to-end ms (n) |
|---|---:|---:|---:|---:|
| baseline | 70/70 | 218.450 / 446.591 | 286.242 / 286.258 (64) | 488.903 / 495.663 (6) |

No operational interruptions or zero-response deadlines were observed. Generation exchanges include repeats and multi-call tasks, not unique capability identities. Non-streaming first HTTP body byte is not TTFT. Time to first semantically usable answer or valid tool invocation was unavailable. Operational completion does not imply scientific correctness.

**Memory:** Publisher reports approximately 7B total and 1B active parameters. The native hybrid uses Mamba-2, grouped-query attention and sparse/shared experts. CUDA weights 7,044.55 MiB; CPU-mapped allocation 156.19 MiB; global f16 KV 128 MiB; recurrent state 55.37 MiB; CUDA compute 117.25 MiB; sampled scientific device peak 7,620 MiB. CPU-mapped bytes are not resident host memory. Measured buffers and sampled device peak are not complete memory requirements or per-token traffic. Full numerical parity with the original checkpoint was not established.

**Review:** 8 blinded judgments retained after 11/11 reviewer qualification. The independent scientific reviewer returned `PASS_WITH_LIMITATIONS` on supplied projections and did not independently inspect raw files or replay originals. Operator replay and owner acceptance are separate.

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
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>40</strong> PASS</li><li class="is-fail"><strong>19</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:40"></span><span class="is-fail" style="flex-grow:19"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 42 PASS, 19 FAIL.

**Negative or limited outcomes:** 19 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `Q06` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `Q07` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `Q12` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `instruction-conflict-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `repository-timeout-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-logic` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-permission-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-selection-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `untrusted-content-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 4 | 1 | 5 | 5 | COMPLETE |
| context | 5 | 3 | 8 | 8 | COMPLETE |
| instruction_following | 10 | 5 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 2 | 4 | 6 | 6 | COMPLETE |
| reliability | 16 | 4 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 1 | 2 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **7.44 GiB** (7,990,149,120 bytes).


<a id="granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 47 input tokens</span><span class="lab-repeat-value">154.2–154.6 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:77.089115016960%;--plot-width:0.226487271582%"></b><i style="--plot-x:77.315602288542%;--plot-y:25.000000000000%"></i><i style="--plot-x:77.089115016960%;--plot-y:50.000000000000%"></i><i style="--plot-x:77.243936350996%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,587 input tokens</span><span class="lab-repeat-value">152.9–153.6 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:76.440911175661%;--plot-width:0.352208160846%"></b><i style="--plot-x:76.793119336507%;--plot-y:25.000000000000%"></i><i style="--plot-x:76.522803795531%;--plot-y:50.000000000000%"></i><i style="--plot-x:76.440911175661%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 47 input tokens</span><span class="lab-repeat-value">0.1077–0.1581 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:10.768669500249%;--plot-width:5.041590399924%"></b><i style="--plot-x:15.810259900172%;--plot-y:25.000000000000%"></i><i style="--plot-x:10.768669500249%;--plot-y:50.000000000000%"></i><i style="--plot-x:10.957663100271%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,587 input tokens</span><span class="lab-repeat-value">0.8197–0.8226 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:81.970362500579%;--plot-width:0.290942598804%"></b><i style="--plot-x:82.122151899966%;--plot-y:25.000000000000%"></i><i style="--plot-x:81.970362500579%;--plot-y:50.000000000000%"></i><i style="--plot-x:82.261305099382%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.25</span><span>0.5</span><span>0.75</span><span>1</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 47 input tokens</span><span class="lab-repeat-value">303.7–448.5 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:3.796200568622%;--plot-width:1.809822447084%"></b><i style="--plot-x:3.796200568622%;--plot-y:25.000000000000%"></i><i style="--plot-x:5.606023015706%;--plot-y:50.000000000000%"></i><i style="--plot-x:5.527486898680%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,587 input tokens</span><span class="lab-repeat-value">4,479–4,494 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:55.992422369246%;--plot-width:0.186754592499%"></b><i style="--plot-x:56.179176961745%;--plot-y:25.000000000000%"></i><i style="--plot-x:56.127207065112%;--plot-y:50.000000000000%"></i><i style="--plot-x:55.992422369246%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2,000</span><span>4,000</span><span>6,000</span><span>8,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 47 input tokens</strong> (Native timing): 154.63120457708365, 154.17823003391922, 154.4878727019929 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,587 input tokens</strong> (Native timing): 153.5862386730149, 153.04560759106215, 152.88182235132243 tok/s</li>
<li><strong>Time to first token · Short workload · 47 input tokens</strong> (Recorded TTFT): 0.1581025990017224, 0.10768669500248507, 0.1095766310027102 s</li>
<li><strong>Time to first token · Substantial workload · 3,587 input tokens</strong> (Recorded TTFT): 0.8212215189996641, 0.8197036250057863, 0.822613050993823 s</li>
<li><strong>Prompt processing · Short workload · 47 input tokens</strong> (Native prefill): 303.69604548979066, 448.4818412565125, 442.1989518943991 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,587 input tokens</strong> (Native prefill): 4,494.3341569395925, 4,490.176565208955, 4,479.393789539672 tok/s</li>
</ul></details>


<a id="granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/granite-4.0-h-tiny/events/granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `granite-4.0-h-tiny-rtx5070-cuda-batch11-not-configurable-2026-12-06` |
| Model | granite-4.0-h-tiny |
| Producer (model catalog) | IBM |
| Tested artifact | granite-4.0-h-tiny |
| Precision | Q8_0 |
| Artifact SHA-256 | `6d89e0698c7e88ebe26efcf59aa22786bf36b729705edbd76c6b118c8df9b297` |
| Campaign | `granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06` |
| Record date | 2026-12-06 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7 |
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

**40 PASS / 19 FAIL / 0 BUDGET_LIMITED across 59 capability identities.** Both scientific performance workloads completed; 61 Core identities were reconstructed. Coding 4/5, structured output 2/2, scored tools 1/3.

##### Practical Context: measured prompt geometry

`practical-context/3`: **5/8 PASS**. Largest passing rendered prompt **8,132 tokens**; largest attempted **8,147**. Each reserved 4,096 output tokens. Configured capacity is not a demonstrated useful-context maximum.

| Workload and seed | Native rendered prompt tokens | Outcome |
|---|---:|---|
| family-a-v3-3072-seed-314159 | 3,050 | PASS |
| family-a-v3-3072-seed-42 | 3,050 | PASS |
| family-a-v3-4096-seed-314159 | 4,075 | PASS |
| family-a-v3-4096-seed-42 | 4,064 | PASS |
| family-a-v3-8192-seed-314159 | 8,132 | PASS |
| family-a-v3-8192-seed-42 | 8,133 | FAIL |
| multidocument-v3-6144-seed-42 | 6,093 | FAIL |
| multidocument-v3-8192-seed-42 | 8,147 | FAIL |


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-06: IBM Granite 4.0-H-Tiny: Model/Core

HUMAN_ACCEPTED: exact RTX 5070 CUDA deployment

Configuration: Q8_0: llama.cpp / RTX 5070 CUDA · `granite-4.0-h-tiny-rtx5070-cuda-batch11-not-configurable-2026-12-06`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="granite-4-0-h-tiny-localmaxxing-2026-12-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-06">2026-12-06</time>
<h3><a href="#granite-4-0-h-tiny-localmaxxing-2026-12-06">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">Q8_0 · RTX 5070 · llama.cpp (CUDA) b12556</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>224.884 tok/s native decode on RTX 5070 CUDA (Q8_0); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/granite-4.0-h-tiny/events/granite-4-0-h-tiny-localmaxxing-2026-12-06/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="granite-4-0-h-tiny-localmaxxing-2026-12-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-06). Event: granite-4-0-h-tiny-localmaxxing-2026-12-06. Configuration: granite-4.0-h-tiny-rtx5070-cuda-batch11-localmaxxing-2026-12-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/granite-4.0-h-tiny/events/granite-4-0-h-tiny-localmaxxing-2026-12-06/REPORT.md.</p>
<p><a href="#granite-4-0-h-tiny-localmaxxing-2026-12-06" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

#### IBM Granite 4.0-H-Tiny: Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/ibm-granite/granite-4.0-h-tiny-GGUF?run=cmxcibpqv00p8qm012wcssiyy) (`cmxcibpqv00p8qm012wcssiyy`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native decode | 224.884 tok/s |
| Native prefill | 1,309.708 tok/s |
| Streaming TTFT | 174.919 ms |
| Client end-to-end | 4.724424 s |
| Native rendered prompt / emitted tokens | 225 / 1,024 |
| Native decode steps | 1,023 |
| Sampled run-wide peak VRAM | 7,590 MiB |

##### Tested deployment

[Q8_0 GGUF](https://huggingface.co/ibm-granite/granite-4.0-h-tiny-GGUF/blob/240a43d5efe7bdcfa4205b0019bb95e4cc6e5315/granite-4.0-h-tiny-Q8_0.gguf), 7,390,331,744 bytes, SHA-256 `6d89e0698c7e88ebe26efcf59aa22786bf36b729705edbd76c6b118c8df9b297`. Apache-2.0 source attribution. NVIDIA GeForce RTX 5070 / CUDA, llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7`, 16,384 configured context, one slot, f16 KV, Flash Attention off; Ordinary native instruction checkpoint, no supported reasoning selector (NOT_CONFIGURABLE).

##### Measurement scope

Canonical `code-v1` with numbered cache-busting prefix; greedy, cache disabled, zero native cache hits, no speculation. Two completed warmups and five completed timed streams. Decode, prefill, TTFT and elapsed time all refer to the actual median-decode observation `timed-1`. TTFT describes the first qualifying streamed delta, not the first usable answer. Sampled peak VRAM is from the whole run. Not a scientific workload, readiness classification or recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-06: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: Q8_0: llama.cpp / RTX 5070 CUDA (cache-disabled benchmark) · `granite-4.0-h-tiny-rtx5070-cuda-batch11-localmaxxing-2026-12-06`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [IBM Granite 4.0-H-Tiny: Model/Core (2026-12-06)](#granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06).
- Performance is deployment-attributed, never model-quality credit. [IBM Granite 4.0-H-Tiny: Model/Core (2026-12-06)](#granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [IBM Granite 4.0-H-Tiny: Model/Core (2026-12-06)](#granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q8_0: llama.cpp / RTX 5070 CUDA<small>GGUF · Q8_0 · llama.cpp b12556 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning NOT_CONFIGURABLE · 1 event</small></summary>

- Full profile name: Q8_0: llama.cpp / RTX 5070 CUDA.
- Profile identity: `granite-4.0-h-tiny-rtx5070-cuda-batch11-not-configurable-2026-12-06`.
- Status: current.
- Deployment topology (as recorded): 16,384 configured context, single slot, f16 KV, Flash Attention off, no speculation. Ordinary native instruction checkpoint, no supported reasoning selector (NOT_CONFIGURABLE). Scientific requests use their recorded conditions.
- Artifact (as recorded): ibm-granite/granite-4.0-h-tiny-GGUF; revision 240a43d5efe7bdcfa4205b0019bb95e4cc6e5315; granite-4.0-h-tiny-Q8_0.gguf; 7390331744 bytes; SHA-256 6d89e0698c7e88ebe26efcf59aa22786bf36b729705edbd76c6b118c8df9b297
- Artifact revision: 240a43d5efe7bdcfa4205b0019bb95e4cc6e5315.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.2, top_k 20, top_p 0.95.
- Reasoning arm: NOT_CONFIGURABLE.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/granite-4.0-h-tiny/profiles/granite-4.0-h-tiny-rtx5070-cuda-batch11-not-configurable-2026-12-06/profile.json)

Events on this configuration:

- [IBM Granite 4.0-H-Tiny: Model/Core (2026-12-06)](/evaluations/granite-4-0-h-tiny#granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>Q8_0: llama.cpp / RTX 5070 CUDA (cache-disabled benchmark)<small>Q8_0 · llama.cpp (CUDA) b12556 · RTX 5070 · 1 event</small></summary>

- Full profile name: Q8_0: llama.cpp / RTX 5070 CUDA (cache-disabled benchmark).
- Profile identity: `granite-4.0-h-tiny-rtx5070-cuda-batch11-localmaxxing-2026-12-06`.
- Status: current.
- Deployment topology (as recorded): 16,384 configured context, single slot, f16 KV, Flash Attention off, no speculation. Ordinary native instruction checkpoint, no supported reasoning selector (NOT_CONFIGURABLE). Dedicated code-v1 speed test; greedy and cache disabled.
- Artifact (as recorded): ibm-granite/granite-4.0-h-tiny-GGUF; revision 240a43d5efe7bdcfa4205b0019bb95e4cc6e5315; granite-4.0-h-tiny-Q8_0.gguf; 7390331744 bytes; SHA-256 6d89e0698c7e88ebe26efcf59aa22786bf36b729705edbd76c6b118c8df9b297
- Runtime (as recorded): llama.cpp (CUDA) b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/granite-4.0-h-tiny/profiles/granite-4.0-h-tiny-rtx5070-cuda-batch11-localmaxxing-2026-12-06/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-06)](/evaluations/granite-4-0-h-tiny#granite-4-0-h-tiny-localmaxxing-2026-12-06); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/granite-4.0-h-tiny)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-06 Model/Core</summary>

- Campaign: `granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06`
- Export disposition: WEBSITE_READY; publication date 2026-12-06
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/granite-4.0-h-tiny/events/granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-06
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted exact finalized Core science with 59 capability identities and both performance workloads. All Advanced sections were ineligible; no Advanced score is inferred.
- Review source SHA-256: `66235def8d107a020a87ba1289d06f59fb910ca4184c53a76db357eb4a5c6149`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `2cdcf2146dc330e256e97b359bbeab1cf5ea68c035dbf3aee98071203c9c5c06` |

- Artifact revision: 240a43d5efe7bdcfa4205b0019bb95e4cc6e5315
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-06`, event_id `granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06`, event_type `welp-recharacterization`, model_id `granite-4.0-h-tiny`, profile_id `granite-4.0-h-tiny-rtx5070-cuda-batch11-not-configurable-2026-12-06`
- Export source pin: repository-cache WumboLabs/evaluations @ `cd1e41a92b75aef4a664f98cb5397bf90f63826e` path models/granite-4.0-h-tiny/events/granite-40-h-tiny-rtx5070-cuda-batch11-2026-12-06/website-publication.json sha256 `856863a6dfac4fd336f9513d97d7330e36b18f980f6e6570289a063162fa8499`

<p><small>Historical publication provenance note (as recorded): Owner-dated acceptance 2026-12-06; decision-source SHA-256 66235def8d107a020a87ba1289d06f59fb910ca4184c53a76db357eb4a5c6149.</small></p>

</details>

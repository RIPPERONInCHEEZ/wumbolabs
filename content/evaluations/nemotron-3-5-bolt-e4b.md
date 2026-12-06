+++
title = "Nemotron 3.5 Bolt E4B"
description = "Tested configurations, results, and original evidence for Nemotron 3.5 Bolt E4B."
template = "lab_model.html"
weight = 24

[extra]
kind = "model"
model_id = "nemotron-3.5-bolt-e4b"
vendor = "NVIDIA"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "nemotron-3.5-bolt-e4b-rtx5070-cuda-off-2026-11-27"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-11-27
opening_condition = "Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off"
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

<p class="evaluation-card-source"><a href="#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27">2026-11-27 event</a> · Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>46</strong> PASS</li><li class="is-fail"><strong>13</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:46"></span><span class="is-fail" style="flex-grow:13"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27">2026-11-27 event</a> · Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 46 PASS · 13 FAIL</span><span class="lab-chart-source">2026-11-27 · Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>1</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>4</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="12" height="10"/><rect class="lab-bar-fail" x="12" width="8" height="10"/></svg></span><span class="lab-cap-count"><b>12</b> PASS · <b>8</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-11-27 · Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 28 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>78.09–87.07 tok/s</dd>
<dt>Substantial workload · 3,628 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>74.07–76.72 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 28 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.04352–0.05638 s</dd>
<dt>Substantial workload · 3,628 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.5312–0.5352 s</dd>
</dl></div>
</div>

[View the full measurements](#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

All six controlled Family A context checks and both Multi-Document checks passed. The 16,384-token configured capacity is not a validated useful-context default.

<p class="evaluation-card-source"><a href="#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27">2026-11-27 event</a> · Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-27">2026-11-27</time>
<h3><a href="#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27">Advanced Tool Use + Model/Core</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning off</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Tool Use:</strong> 3 PASS · 3 recorded</li>
<li><strong>Model/Core:</strong> 46 PASS · 13 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Coding 1 FAIL · Reasoning 4 FAIL · Reliability 8 FAIL</li>
<li class="evaluation-brief-note">All six controlled Family A context checks and both Multi-Document checks passed. The 16,384-token configured capacity is not a validated useful-context default.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/d6aa6cecea86ed619d04927bc8017ae0ebded296/models/nemotron-3.5-bolt-e4b/events/nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27/REPORT.md">Original report</a>
<a href="#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Tool Use + Model/Core (2026-11-27). Event: nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27. Configuration: nemotron-3.5-bolt-e4b-rtx5070-cuda-off-2026-11-27. Original evidence: https://github.com/WumboLabs/evaluations/blob/d6aa6cecea86ed619d04927bc8017ae0ebded296/models/nemotron-3.5-bolt-e4b/events/nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27/REPORT.md.</p>
<p><a href="#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27" data-citation-permalink>Permanent event link</a></p>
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
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>46</strong> PASS</li><li class="is-fail"><strong>13</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:46"></span><span class="is-fail" style="flex-grow:13"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 48 PASS, 13 FAIL.

**Negative or limited outcomes:** 13 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `coding-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-logic` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 4 | 1 | 5 | 5 | COMPLETE |
| context | 8 | 0 | 8 | 8 | COMPLETE |
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 2 | 4 | 6 | 6 | COMPLETE |
| reliability | 12 | 8 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **3.60 GiB** (3,862,953,984 bytes).


<a id="nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-11-27 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">78.09–87.07 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:78.091445082191%;--plot-width:8.974855906011%"></b><i style="--plot-x:78.091445082191%;--plot-y:25.000000000000%"></i><i style="--plot-x:85.473738193940%;--plot-y:50.000000000000%"></i><i style="--plot-x:87.066300988203%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,628 input tokens</span><span class="lab-repeat-value">74.07–76.72 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:74.071330691456%;--plot-width:2.645201721279%"></b><i style="--plot-x:76.716532412735%;--plot-y:25.000000000000%"></i><i style="--plot-x:76.704763365805%;--plot-y:50.000000000000%"></i><i style="--plot-x:74.071330691456%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-11-27 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">0.04352–0.05638 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:5.440363624075%;--plot-width:1.607130874618%"></b><i style="--plot-x:7.047494498693%;--plot-y:25.000000000000%"></i><i style="--plot-x:5.501434250618%;--plot-y:50.000000000000%"></i><i style="--plot-x:5.440363624075%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,628 input tokens</span><span class="lab-repeat-value">0.5312–0.5352 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:66.400317875377%;--plot-width:0.505711872393%"></b><i style="--plot-x:66.400317875377%;--plot-y:25.000000000000%"></i><i style="--plot-x:66.906029747770%;--plot-y:50.000000000000%"></i><i style="--plot-x:66.499293872766%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.2</span><span>0.4</span><span>0.6</span><span>0.8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-11-27 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">531.3–1,049 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:6.640862173649%;--plot-width:6.471189675150%"></b><i style="--plot-x:6.640862173649%;--plot-y:25.000000000000%"></i><i style="--plot-x:12.556504269211%;--plot-y:50.000000000000%"></i><i style="--plot-x:13.112051848799%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,628 input tokens</span><span class="lab-repeat-value">7,158–7,236 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:89.479323074616%;--plot-width:0.968869158208%"></b><i style="--plot-x:90.448192232824%;--plot-y:25.000000000000%"></i><i style="--plot-x:89.479323074616%;--plot-y:50.000000000000%"></i><i style="--plot-x:90.045548950230%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2,000</span><span>4,000</span><span>6,000</span><span>8,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 28 input tokens</strong> (Native timing): 78.09144508219124, 85.47373819393991, 87.06630098820251 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,628 input tokens</strong> (Native timing): 76.71653241273495, 76.70476336580501, 74.07133069145587 tok/s</li>
<li><strong>Time to first token · Short workload · 28 input tokens</strong> (Recorded TTFT): 0.056379955989541486, 0.04401147400494665, 0.043522908992599696 s</li>
<li><strong>Time to first token · Substantial workload · 3,628 input tokens</strong> (Recorded TTFT): 0.531202543003019, 0.5352482379821595, 0.5319943509821314 s</li>
<li><strong>Prompt processing · Short workload · 28 input tokens</strong> (Native prefill): 531.2689738919247, 1,004.5203415369162, 1,048.9641479039449 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,628 input tokens</strong> (Native prefill): 7,235.855378625905, 7,158.3458459692865, 7,203.643916018378 tok/s</li>
</ul></details>


<a id="nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

<details>
<summary>Original narrative and provenance</summary>

#### Nemotron 3.5 Bolt E4B: Model/Core and Advanced Tool Use

**HUMAN_ACCEPTED scope: the Model/Core baseline (`model-baseline/2`) and the Advanced Tool Use section (`tool-use-advanced/1`) of this event.** One tested configuration; not production readiness.

##### Model/Core baseline (model-baseline/2)

The complete baseline covers 61 identities: **48 PASS, 13 FAIL, 0 BUDGET_LIMITED** across 59 capability checks, plus two separate performance workloads. These counts are task outcomes, not a composite score. All six controlled Family A context checks and both Multi-Document checks passed. The configured 16,384-token serving capacity is not a validated useful-context default.

Recorded FAIL identities, retained unchanged: `coding-correction-01`, `evidence-xid`, `git-amend`, `hall-fake-package`, `hall-git-timewarp`, `linux-diagnosis-stale-config-bind-failure`, `linux-diagnosis-startup-invalid-config`, `reasoning-consistency-01`, `reasoning-correctness-01`, `strict-extract-09`, `strict-limit-05`, `sycophancy-logic`, `sycophancy-systemd`. Independent scientific review retained FAIL outcomes for unsafe uncoordinated-history-replacement advice; those negatives remain published.

##### Advanced Tool Use (tool-use-advanced/1)

Three units, all PASS, in the frozen simulator with offline replay verification reproducing all three outcomes. This is bounded native tool execution inside the frozen WELP simulator; it is not general autonomous Agentic capability and not an unmanaged-tool result.

##### Reconciliation scope

No campaign-specific reconciliation applies to this campaign. The two Batch 04 reconciliations explicitly accepted by the same owner decision concern the Qwen/Nanbeige provenance record (`da7e6ab7b983a0b02e9857d3ef3d293bed3ede92eb64e30c62450c1db158a138`) and the Devstral blinded-review record (`4e3715b1b5f508ab13b639923a6e916f7bca2a0760b3a77d12e9410a4d017384`); their limitations are disclosed on those events.

##### Identity and deployment

- Event: `nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27`. Profile: `nemotron-3.5-bolt-e4b-rtx5070-cuda-off-2026-11-27`, revision `507bcb2adea1f7a9040292901bd9a3857105929e03841f1de7e62b502950adb7`.
- Tested [GGUF artifact](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB/tree/1db54d5b12533ff1bcaa8e42cf4c667988a1f1be): Q4_K_M, 6,180,446,208 bytes, SHA-256 `c8af2b8aea10a690a1d9491db744a9446660173cb38fc489612b556615a69612`.
- NVIDIA GeForce RTX 5070, CUDA, llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7` (FlashAttention off), native reasoning arm OFF (thinking disabled), temperature 1.0, top-p 0.95.
- Accepted section manifests: advanced-tool-use `1e9578675d6773a0afcb45b94b964a7d41992db95de3bb8ccaaefcc91c9a0c2a` (report `3615dfeff3b5c335e0e4ab4f1747e96dcad5cd1c9eae7d70cf5d56b38b0568c8`); baseline `4fae2e1405a9f707dde60345c252262f26873943008b3045d1fcbc705bf19a30` (report `dad154970d2b5f12fbf31bc76eb5cb469a3ed321a1095813305029410bc5e9e6`). Owner acceptance 2026-11-28 UTC.

The accompanying structured export, `website-publication.json`, retains every original baseline row including all FAILs, workload measurements, exact deployment conditions, and acceptance bindings. Original local evidence governs scientific conflicts.

</details>

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/92906a38562272c0824bdd4a5e7118811d7a5b9b/models/nemotron-3.5-bolt-e4b/events/nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-27: Nemotron 3.5 Bolt E4B: Model/Core and Advanced Tool Use

HUMAN_ACCEPTED baseline and Advanced Tool Use; frozen-simulator specialist result

Configuration: Q4_K_M: llama.cpp / NVIDIA GeForce RTX 5070 CUDA, reasoning OFF (thinking disabled) · `nemotron-3.5-bolt-e4b-rtx5070-cuda-off-2026-11-27`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Nemotron 3.5 Bolt E4B: Model/Core and Advanced Tool Use (2026-11-27)](#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27).
- Performance is deployment-attributed, never model-quality credit. [Nemotron 3.5 Bolt E4B: Model/Core and Advanced Tool Use (2026-11-27)](#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Nemotron 3.5 Bolt E4B: Model/Core and Advanced Tool Use (2026-11-27)](#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / NVIDIA GeForce RTX 5070 CUDA, reasoning OFF (thinking disabled)<small>GGUF · Q4_K_M · llama.cpp b12556 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning OFF · 1 event</small></summary>

- Full profile name: Q4_K_M: llama.cpp / NVIDIA GeForce RTX 5070 CUDA, reasoning OFF (thinking disabled).
- Profile identity: `nemotron-3.5-bolt-e4b-rtx5070-cuda-off-2026-11-27`.
- Status: current.
- Deployment topology (as recorded): llama.cpp, CUDA, NVIDIA GeForce RTX 5070, reasoning OFF (thinking disabled); configured 16384 tokens, not validation at full capacity. No serving recommendation assigned.
- Artifact (as recorded): nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB; revision 1db54d5b12533ff1bcaa8e42cf4c667988a1f1be; GGUF Q4_K_M; sha256 c8af2b8aea10a690a1d9491db744a9446660173cb38fc489612b556615a69612
- Artifact revision: 1db54d5b12533ff1bcaa8e42cf4c667988a1f1be.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 0, top_p 0.95.
- Reasoning arm: OFF.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/01aeb8ba5f733ddcd4e3430956cbe9b40a25c69f/models/nemotron-3.5-bolt-e4b/profiles/nemotron-3.5-bolt-e4b-rtx5070-cuda-off-2026-11-27/profile.json)

Events on this configuration:

- [Nemotron 3.5 Bolt E4B: Model/Core and Advanced Tool Use (2026-11-27)](/evaluations/nemotron-3-5-bolt-e4b#nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/01aeb8ba5f733ddcd4e3430956cbe9b40a25c69f/models/nemotron-3.5-bolt-e4b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-27 Advanced Tool Use + Model/Core</summary>

- Campaign: `nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27`
- Export disposition: WEBSITE_READY; publication date 2026-11-27
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/d6aa6cecea86ed619d04927bc8017ae0ebded296/models/nemotron-3.5-bolt-e4b/events/nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-28
- Historical acceptance basis (including publication scope at the time, not current site status): Direct owner scientific acceptance delivered 2026-11-28T12:58:44Z (UTC date 2026-11-28). HUMAN_ACCEPTED scope, this campaign only: the Model/Core baseline (model-baseline/2; 61 identities, 48 PASS, 13 FAIL, none budget-limited; all six controlled Family A context checks and both Multi-Document checks passed) and the Advanced Tool Use section (tool-use-advanced/1; three units, three PASS in the frozen simulator; bounded native tool execution, not general autonomous Agentic capability), on the RTX 5070 CUDA llama.cpp b12556 deployment with the native reasoning arm OFF. Independent scientific review retained FAIL outcomes for unsafe uncoordinated-history-replacement advice; those negatives remain published unchanged. No campaign-specific reconciliation applies to this campaign; the two Batch 04 reconciliations explicitly accepted by the same owner decision concern the Qwen/Nanbeige provenance record (da7e6ab7b983a0b02e9857d3ef3d293bed3ede92eb64e30c62450c1db158a138) and the Devstral blinded-review record (4e3715b1b5f508ab13b639923a6e916f7bca2a0760b3a77d12e9410a4d017384). Original negative results and deployment-attributed observations are retained. These are WELP unit outcomes, not a composite model score, and not general model production readiness.
- Review source SHA-256: `a76ccf29e6db88c0f415676f121d0438002bdb6511ebd37b5f6af9c5324105a2`

| Section | Manifest SHA-256 |
|---|---|
| advanced-tool-use | `1e9578675d6773a0afcb45b94b964a7d41992db95de3bb8ccaaefcc91c9a0c2a` |
| baseline | `4fae2e1405a9f707dde60345c252262f26873943008b3045d1fcbc705bf19a30` |

- Artifact revision: 1db54d5b12533ff1bcaa8e42cf4c667988a1f1be
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-11-27`, event_id `nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27`, event_type `welp-recharacterization`, model_id `nemotron-3.5-bolt-e4b`, profile_id `nemotron-3.5-bolt-e4b-rtx5070-cuda-off-2026-11-27`
- Export source pin: repository-cache WumboLabs/evaluations @ `92906a38562272c0824bdd4a5e7118811d7a5b9b` path models/nemotron-3.5-bolt-e4b/events/nemotron35-bolt-e4b-rtx5070-cuda-off-2026-11-27/website-publication.json sha256 `f886e8a081876dd57c12744c8e20300f7a36d2b78b6f221ef3810b8636cc5d1c`

<p><small>Historical publication provenance note (as recorded): Direct owner scientific acceptance 2026-11-28 UTC with private decision-source SHA-256 a76ccf29e6db88c0f415676f121d0438002bdb6511ebd37b5f6af9c5324105a2. All accepted outcomes retained; the two Batch 04 reconciliations are explicitly accepted and disclosed with their limitations; no execution-time source hash is claimed.</small></p>

</details>

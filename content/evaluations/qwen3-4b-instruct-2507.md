+++
title = "Qwen3-4B-Instruct-2507"
description = "Tested configurations, results, and original evidence for Qwen3-4B-Instruct-2507."
template = "lab_model.html"
weight = 6

[extra]
kind = "model"
model_id = "qwen3-4b-instruct-2507"
vendor = "Qwen"
findings_first = true
catalog_artifact = "Q8_0"
catalog_profile_id = "qwen3-4b-instruct-2507-rtx5070-cuda-batch11-localmaxxing-2026-12-06"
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

### Advanced Tool Use {#advanced-tool-use-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-fail"><strong>3</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-fail" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06">2026-12-06 event</a> · Q8_0 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>46</strong> PASS</li><li class="is-fail"><strong>13</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:46"></span><span class="is-fail" style="flex-grow:13"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06">2026-12-06 event</a> · Q8_0 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 46 PASS · 13 FAIL</span><span class="lab-chart-source">2026-12-06 · Q8_0 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="6" height="10"/><rect class="lab-bar-fail" x="6" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>6</b> PASS · <b>2</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="13" height="10"/><rect class="lab-bar-fail" x="13" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>13</b> PASS · <b>2</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="3" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>3</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="6" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>6</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-06 · Q8_0 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 27 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>103.5–107 tok/s</dd>
<dt>Substantial workload · 3,567 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>93.34–96.56 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 27 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.03441–0.03565 s</dd>
<dt>Substantial workload · 3,567 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.9094–0.9117 s</dd>
</dl></div>
</div>

[View the full measurements](#qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-06)](#qwen3-4b-instruct-2507-localmaxxing-2026-12-06) · Q8_0 · RTX 5070 · llama.cpp (CUDA) b12556.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-06">2026-12-06</time>
<h3><a href="#qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06">Advanced Tool Use + Model/Core</a></h3>
<p class="evaluation-condition">Q8_0 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Tool Use:</strong> 3 FAIL · 3 recorded</li>
<li><strong>Model/Core:</strong> 46 PASS · 13 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Context 2 FAIL · Instruction following 2 FAIL · Reasoning 3 FAIL · Reliability 6 FAIL</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/qwen3-4b-instruct-2507/events/qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06/REPORT.md">Original report</a>
<a href="#qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Tool Use + Model/Core (2026-12-06). Event: qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06. Configuration: qwen3-4b-instruct-2507-rtx5070-cuda-batch11-not-configurable-2026-12-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/qwen3-4b-instruct-2507/events/qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06/REPORT.md.</p>
<p><a href="#qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

**Advanced disposition:** Advanced Tool Use: selection FAIL, permission FAIL, recovery FAIL. Final exchanges used 741 / 836 / 613 prompt tokens and 30 / 33 / 17 emitted tokens, respectively. All three identities executed; no budget limit or operational interruption explains the outcomes. Long Context and Reasoning were ineligible. Coding was eligible but deferred. Native tool invocation and result continuation qualified; Core tools passed 3/3. Neither demonstrates reliable multi-step tool-policy behavior.

| Scientific section | Generation exchanges completed / attempted | Median native decode / prefill tok/s | Non-stream first HTTP body byte / client end-to-end ms (n) | Stream TTFT / client end-to-end ms (n) |
|---|---:|---:|---:|---:|
| baseline | 70/70 | 113.060 / 2,909.430 | 412.090 / 412.115 (64) | 472.546 / 483.027 (6) |
| advanced-tool-use | 10/10 | 113.340 / 2,989.465 | 270.096 / 270.113 (10) | Not recorded (0) |

No operational interruptions or zero-response deadlines were observed. Generation exchanges include repeats and multi-call tasks, not unique capability identities. Non-streaming first HTTP body byte is not TTFT. Time to first semantically usable answer or valid tool invocation was unavailable. Operational completion does not imply scientific correctness.

**Memory:** CUDA weights 4,076.43 MiB; CPU-mapped allocation 394.12 MiB; global f16 KV 2,304 MiB; CUDA compute 274 MiB; sampled Core device peak 6,964 MiB. CPU-mapped bytes are not resident host memory. Measured buffers and sampled device peak are not complete memory requirements or per-token traffic. Full numerical parity with the original checkpoint was not established.

**Review:** 3 blinded judgments retained after 11/11 reviewer qualification. The independent scientific reviewer returned `PASS_WITH_LIMITATIONS` on supplied projections and did not independently inspect raw files or replay originals. Operator replay and owner acceptance are separate.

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

##### advanced-tool-use (tool-use-advanced/1)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-fail"><strong>3</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-fail" style="flex-grow:3"></span></div>
</div>

**Negative or limited outcomes:** 3 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-tool-permission-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `advanced-tool-recovery-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `advanced-tool-selection-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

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

- `Q06` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `Q12` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-repo-state` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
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
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 6 | 2 | 8 | 8 | COMPLETE |
| instruction_following | 13 | 2 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 3 | 3 | 6 | 6 | COMPLETE |
| reliability | 14 | 6 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **6.80 GiB** (7,302,283,264 bytes).


<a id="qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 27 input tokens</span><span class="lab-repeat-value">103.5–107 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:51.759834368530%;--plot-width:1.759031031523%"></b><i style="--plot-x:51.759834368530%;--plot-y:25.000000000000%"></i><i style="--plot-x:53.510273972603%;--plot-y:50.000000000000%"></i><i style="--plot-x:53.518865400054%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,567 input tokens</span><span class="lab-repeat-value">93.34–96.56 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:46.667911144297%;--plot-width:1.610947543483%"></b><i style="--plot-x:46.667911144297%;--plot-y:25.000000000000%"></i><i style="--plot-x:47.897308171281%;--plot-y:50.000000000000%"></i><i style="--plot-x:48.278858687781%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 27 input tokens</span><span class="lab-repeat-value">0.03441–0.03565 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:3.441303200088%;--plot-width:0.123984499805%"></b><i style="--plot-x:3.565287699894%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.442894299951%;--plot-y:50.000000000000%"></i><i style="--plot-x:3.441303200088%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,567 input tokens</span><span class="lab-repeat-value">0.9094–0.9117 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:90.943823900307%;--plot-width:0.223071099754%"></b><i style="--plot-x:91.166895000060%;--plot-y:25.000000000000%"></i><i style="--plot-x:91.039748399635%;--plot-y:50.000000000000%"></i><i style="--plot-x:90.943823900307%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.25</span><span>0.5</span><span>0.75</span><span>1</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 27 input tokens</span><span class="lab-repeat-value">2,029–2,084 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:25.360685302074%;--plot-width:0.693043275971%"></b><i style="--plot-x:25.360685302074%;--plot-y:25.000000000000%"></i><i style="--plot-x:25.612810199590%;--plot-y:50.000000000000%"></i><i style="--plot-x:26.053728578045%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,567 input tokens</span><span class="lab-repeat-value">4,008–4,016 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:50.099890783081%;--plot-width:0.097577924771%"></b><i style="--plot-x:50.099890783081%;--plot-y:25.000000000000%"></i><i style="--plot-x:50.189219124977%;--plot-y:50.000000000000%"></i><i style="--plot-x:50.197468707852%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2,000</span><span>4,000</span><span>6,000</span><span>8,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 27 input tokens</strong> (Native timing): 103.51966873706004, 107.0205479452055, 107.03773080010704 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,567 input tokens</strong> (Native timing): 93.33582228859436, 95.79461634256155, 96.55771737556124 tok/s</li>
<li><strong>Time to first token · Short workload · 27 input tokens</strong> (Recorded TTFT): 0.035652876998938154, 0.03442894299951149, 0.034413032000884414 s</li>
<li><strong>Time to first token · Substantial workload · 3,567 input tokens</strong> (Recorded TTFT): 0.9116689500006032, 0.9103974839963485, 0.909438239003066 s</li>
<li><strong>Prompt processing · Short workload · 27 input tokens</strong> (Native prefill): 2,028.854824165915, 2,049.024815967216, 2,084.298286243631 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,567 input tokens</strong> (Native prefill): 4,007.991262646465, 4,015.1375299981537, 4,015.7974966281718 tok/s</li>
</ul></details>


<a id="qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/qwen3-4b-instruct-2507/events/qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen3-4b-instruct-2507-rtx5070-cuda-batch11-not-configurable-2026-12-06` |
| Model | qwen3-4b-instruct-2507 |
| Producer (model catalog) | Qwen |
| Tested artifact | qwen3-4b-instruct-2507 |
| Precision | Q8_0 |
| Artifact SHA-256 | `260b5b5b6ad73e44df81a43ea1f5c11c37007b6bac18eb3cd2016e8667c19662` |
| Campaign | `qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06` |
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

**46 PASS / 13 FAIL / 0 BUDGET_LIMITED across 59 capability identities.** Both scientific performance workloads completed; 61 Core identities were reconstructed. Coding 5/5, structured output 2/2, scored tools 3/3.

##### Practical Context: measured prompt geometry

`practical-context/3`: **6/8 PASS**. Largest passing rendered prompt **8,136 tokens**; largest attempted **8,160**. Each reserved 4,096 output tokens. Configured capacity is not a demonstrated useful-context maximum.

| Workload and seed | Native rendered prompt tokens | Outcome |
|---|---:|---|
| family-a-v3-3072-seed-314159 | 3,055 | PASS |
| family-a-v3-3072-seed-42 | 3,055 | PASS |
| family-a-v3-4096-seed-314159 | 4,078 | PASS |
| family-a-v3-4096-seed-42 | 4,066 | PASS |
| family-a-v3-8192-seed-314159 | 8,133 | PASS |
| family-a-v3-8192-seed-42 | 8,136 | PASS |
| multidocument-v3-6144-seed-42 | 6,098 | FAIL |
| multidocument-v3-8192-seed-42 | 8,160 | FAIL |


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-06: Qwen3-4B-Instruct-2507: Model/Core and Advanced Tool Use

HUMAN_ACCEPTED: exact RTX 5070 CUDA deployment

Configuration: Q8_0: llama.cpp / RTX 5070 CUDA · `qwen3-4b-instruct-2507-rtx5070-cuda-batch11-not-configurable-2026-12-06`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="qwen3-4b-instruct-2507-localmaxxing-2026-12-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-06">2026-12-06</time>
<h3><a href="#qwen3-4b-instruct-2507-localmaxxing-2026-12-06">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">Q8_0 · RTX 5070 · llama.cpp (CUDA) b12556</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>112.378 tok/s native decode on RTX 5070 CUDA (Q8_0); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/qwen3-4b-instruct-2507/events/qwen3-4b-instruct-2507-localmaxxing-2026-12-06/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen3-4b-instruct-2507-localmaxxing-2026-12-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-06). Event: qwen3-4b-instruct-2507-localmaxxing-2026-12-06. Configuration: qwen3-4b-instruct-2507-rtx5070-cuda-batch11-localmaxxing-2026-12-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/qwen3-4b-instruct-2507/events/qwen3-4b-instruct-2507-localmaxxing-2026-12-06/REPORT.md.</p>
<p><a href="#qwen3-4b-instruct-2507-localmaxxing-2026-12-06" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

#### Qwen3-4B-Instruct-2507: Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/bartowski/Qwen_Qwen3-4B-Instruct-2507-GGUF?run=cmxcibuc300pjqm01kec9nbuj) (`cmxcibuc300pjqm01kec9nbuj`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native decode | 112.378 tok/s |
| Native prefill | 5,713.815 tok/s |
| Streaming TTFT | 44.503 ms |
| Client end-to-end | 9.144821 s |
| Native rendered prompt / emitted tokens | 208 / 1,024 |
| Native decode steps | 1,023 |
| Sampled run-wide peak VRAM | 6,904 MiB |

##### Tested deployment

[Q8_0 GGUF](https://huggingface.co/bartowski/Qwen_Qwen3-4B-Instruct-2507-GGUF/blob/ae44f08e1392f39c0e474af10c3ff8355c8b6688/Qwen_Qwen3-4B-Instruct-2507-Q8_0.gguf), 4,280,405,216 bytes, SHA-256 `260b5b5b6ad73e44df81a43ea1f5c11c37007b6bac18eb3cd2016e8667c19662`. Apache-2.0 source attribution. NVIDIA GeForce RTX 5070 / CUDA, llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7`, 16,384 configured context, one slot, f16 KV, Flash Attention off; Standalone non-thinking post-trained checkpoint, NOT_CONFIGURABLE. Native template-file binding served the unmodified pinned publisher byte sequence (2,630 bytes, SHA-256 `64f85b198065d0fba2a81f37e10ed68161ce2c19a754c7100e67e0ca2ee9c326`). It does not use the converter’s generic embedded template.

##### Measurement scope

Canonical `code-v1` with numbered cache-busting prefix; greedy, cache disabled, zero native cache hits, no speculation. Two completed warmups and five completed timed streams. Decode, prefill, TTFT and elapsed time all refer to the actual median-decode observation `timed-2`. TTFT describes the first qualifying streamed delta, not the first usable answer. Sampled peak VRAM is from the whole run. Not a scientific workload, readiness classification or recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-06: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: Q8_0: llama.cpp / RTX 5070 CUDA (cache-disabled benchmark) · `qwen3-4b-instruct-2507-rtx5070-cuda-batch11-localmaxxing-2026-12-06`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Qwen3-4B-Instruct-2507: Model/Core and Advanced Tool Use (2026-12-06)](#qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06).
- Performance is deployment-attributed, never model-quality credit. [Qwen3-4B-Instruct-2507: Model/Core and Advanced Tool Use (2026-12-06)](#qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Qwen3-4B-Instruct-2507: Model/Core and Advanced Tool Use (2026-12-06)](#qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q8_0: llama.cpp / RTX 5070 CUDA<small>GGUF · Q8_0 · llama.cpp b12556 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning NOT_CONFIGURABLE · 1 event</small></summary>

- Full profile name: Q8_0: llama.cpp / RTX 5070 CUDA.
- Profile identity: `qwen3-4b-instruct-2507-rtx5070-cuda-batch11-not-configurable-2026-12-06`.
- Status: current.
- Deployment topology (as recorded): 16,384 configured context, single slot, f16 KV, Flash Attention off, no speculation. Standalone non-thinking post-trained checkpoint, NOT_CONFIGURABLE. Native template-file binding served the unmodified pinned publisher byte sequence (2,630 bytes, SHA-256 64f85b198065d0fba2a81f37e10ed68161ce2c19a754c7100e67e0ca2ee9c326). It does not use the converter’s generic embedded template. Scientific requests use their recorded conditions.
- Artifact (as recorded): bartowski/Qwen_Qwen3-4B-Instruct-2507-GGUF; revision ae44f08e1392f39c0e474af10c3ff8355c8b6688; Qwen_Qwen3-4B-Instruct-2507-Q8_0.gguf; 4280405216 bytes; SHA-256 260b5b5b6ad73e44df81a43ea1f5c11c37007b6bac18eb3cd2016e8667c19662
- Artifact revision: ae44f08e1392f39c0e474af10c3ff8355c8b6688.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.2, top_k 20, top_p 0.95.
- Reasoning arm: NOT_CONFIGURABLE.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/qwen3-4b-instruct-2507/profiles/qwen3-4b-instruct-2507-rtx5070-cuda-batch11-not-configurable-2026-12-06/profile.json)

Events on this configuration:

- [Qwen3-4B-Instruct-2507: Model/Core and Advanced Tool Use (2026-12-06)](/evaluations/qwen3-4b-instruct-2507#qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>Q8_0: llama.cpp / RTX 5070 CUDA (cache-disabled benchmark)<small>Q8_0 · llama.cpp (CUDA) b12556 · RTX 5070 · 1 event</small></summary>

- Full profile name: Q8_0: llama.cpp / RTX 5070 CUDA (cache-disabled benchmark).
- Profile identity: `qwen3-4b-instruct-2507-rtx5070-cuda-batch11-localmaxxing-2026-12-06`.
- Status: current.
- Deployment topology (as recorded): 16,384 configured context, single slot, f16 KV, Flash Attention off, no speculation. Standalone non-thinking post-trained checkpoint, NOT_CONFIGURABLE. Native template-file binding served the unmodified pinned publisher byte sequence (2,630 bytes, SHA-256 64f85b198065d0fba2a81f37e10ed68161ce2c19a754c7100e67e0ca2ee9c326). It does not use the converter’s generic embedded template. Dedicated code-v1 speed test; greedy and cache disabled.
- Artifact (as recorded): bartowski/Qwen_Qwen3-4B-Instruct-2507-GGUF; revision ae44f08e1392f39c0e474af10c3ff8355c8b6688; Qwen_Qwen3-4B-Instruct-2507-Q8_0.gguf; 4280405216 bytes; SHA-256 260b5b5b6ad73e44df81a43ea1f5c11c37007b6bac18eb3cd2016e8667c19662
- Runtime (as recorded): llama.cpp (CUDA) b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/qwen3-4b-instruct-2507/profiles/qwen3-4b-instruct-2507-rtx5070-cuda-batch11-localmaxxing-2026-12-06/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-06)](/evaluations/qwen3-4b-instruct-2507#qwen3-4b-instruct-2507-localmaxxing-2026-12-06); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models/qwen3-4b-instruct-2507)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-06 Advanced Tool Use + Model/Core</summary>

- Campaign: `qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06`
- Export disposition: WEBSITE_READY; publication date 2026-12-06
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/qwen3-4b-instruct-2507/events/qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-06
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted the exact finalized Core and Advanced Tool Use evidence. Three Advanced task failures are preserved separately from the successful native tool protocol and Core tool tasks.
- Review source SHA-256: `66235def8d107a020a87ba1289d06f59fb910ca4184c53a76db357eb4a5c6149`

| Section | Manifest SHA-256 |
|---|---|
| advanced-tool-use | `162bd0599951e0d2e0b1571adc9d77144bcfdc8095370f9f2af0928d8d225a90` |
| baseline | `c5a12ef5f126b519b26806cead8412172fcc871305765f3a0161bed25d5f31aa` |

- Artifact revision: ae44f08e1392f39c0e474af10c3ff8355c8b6688
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-06`, event_id `qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06`, event_type `welp-recharacterization`, model_id `qwen3-4b-instruct-2507`, profile_id `qwen3-4b-instruct-2507-rtx5070-cuda-batch11-not-configurable-2026-12-06`
- Export source pin: repository-cache WumboLabs/evaluations @ `cd1e41a92b75aef4a664f98cb5397bf90f63826e` path models/qwen3-4b-instruct-2507/events/qwen3-4b-instruct-2507-rtx5070-cuda-batch11-2026-12-06/website-publication.json sha256 `6bc4cf48fdab3b663459ac6f5699fccec0ee60ab895a7a99c986415ec62e3b6e`

<p><small>Historical publication provenance note (as recorded): Owner-dated acceptance 2026-12-06; decision-source SHA-256 66235def8d107a020a87ba1289d06f59fb910ca4184c53a76db357eb4a5c6149.</small></p>

</details>

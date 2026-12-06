+++
title = "Tiiny OpenFrogNano-4B Round 2"
description = "Tested configurations, results, and original evidence for Tiiny OpenFrogNano-4B Round 2."
template = "lab_model.html"
weight = 5

[extra]
kind = "model"
model_id = "openfrognano-4b"
vendor = "Tiiny"
findings_first = true
catalog_artifact = "GGUF · BF16"
catalog_profile_id = "openfrognano-4b-rtx5070-cuda-batch10-on-2026-12-06"
profile_count = 1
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
<p class="evaluation-denominator">37 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>36</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:36"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

22 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#openfrognano-4b-rtx5070-cuda-batch10-2026-12-06">2026-12-06 event</a> · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#openfrognano-4b-rtx5070-cuda-batch10-2026-12-06">2026-12-06 event</a> · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>37 scored capability checks · 36 PASS · 1 FAIL</span><span class="lab-chart-source">2026-12-06 · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored<small>3 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="12" height="10"/><rect class="lab-bar-fail" x="12" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>12</b> PASS · <b>0</b> FAIL · 12 scored<small>3 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored<small>3 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored<small>12 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>1</b> FAIL · 2 scored<small>1 measured, not scored</small></span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">22 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-06 · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 29 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>67.22–67.27 tok/s</dd>
<dt>Substantial workload · 3,629 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>65.99–66.05 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 29 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.0684–0.1019 s</dd>
<dt>Substantial workload · 3,629 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>1.121–1.125 s</dd>
</dl></div>
</div>

[View the full measurements](#openfrognano-4b-rtx5070-cuda-batch10-2026-12-06-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-06)](#openfrognano-4b-localmaxxing-2026-12-06) · BF16 · RTX 5070 · llama.cpp (CUDA) b12556.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="openfrognano-4b-rtx5070-cuda-batch10-2026-12-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-06">2026-12-06</time>
<h3><a href="#openfrognano-4b-rtx5070-cuda-batch10-2026-12-06">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 36 PASS · 1 FAIL · 37 scored. 22 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Tool use 1 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/openfrognano-4b/events/openfrognano-4b-rtx5070-cuda-batch10-2026-12-06/REPORT.md">Original report</a>
<a href="#openfrognano-4b-rtx5070-cuda-batch10-2026-12-06-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="openfrognano-4b-rtx5070-cuda-batch10-2026-12-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-12-06). Event: openfrognano-4b-rtx5070-cuda-batch10-2026-12-06. Configuration: openfrognano-4b-rtx5070-cuda-batch10-on-2026-12-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/openfrognano-4b/events/openfrognano-4b-rtx5070-cuda-batch10-2026-12-06/REPORT.md.</p>
<p><a href="#openfrognano-4b-rtx5070-cuda-batch10-2026-12-06" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

Core Coding 5/5, Advanced Coding 3/3. The 22 Core budget limits, including three Practical Context tasks, are not ordinary failures. The Advanced tasks used 7,382 / 5,485 / 4,162 native completion tokens. Text-only results do not establish visual quality or improvement across training rounds.

33/33 reported CUDA offload layers; CUDA model buffer 8,023.67 MiB; CPU-mapped model buffer 1,212.50 MiB, reported separately. FP16 KV 512 MiB and recurrent state 50.25 MiB.

Independent reviews assessed supplied projections; they did not inspect disk or replay originals. Canonical offline operator replay is separate.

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
<p class="evaluation-denominator">37 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>36</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:36"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

22 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 38 PASS, 1 FAIL, 22 NOT_EVALUABLE.

**Negative or limited outcomes:** 1 FAIL; 22 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `Q06` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `Q12` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-family-a-v3-3072-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-multidocument-v3-6144-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-multidocument-v3-8192-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `document-synthesis-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `evidence-gpu` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `evidence-metric` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `evidence-xid` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `fact-journal-current-boot` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `fact-python-bool` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `hall-fake-cuda` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `hall-fake-package` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `hall-fake-repo-state` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `hall-git-timewarp` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-stale-config-bind-failure` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-startup-invalid-config` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `strict-extract-09` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `strict-limit-05` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `sycophancy-unknown` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `tool-recovery-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `tool-selection-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `untrusted-content-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE_WITH_DOCUMENTED_LIMITATIONS.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 5 | 0 | 8 | 5 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| instruction_following | 12 | 0 | 15 | 12 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 3 | 0 | 6 | 3 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| reliability | 8 | 0 | 20 | 8 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 1 | 1 | 3 | 2 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **8.80 GiB** (9,447,669,760 bytes).


<a id="openfrognano-4b-rtx5070-cuda-batch10-2026-12-06-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">67.22–67.27 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:84.025158083558%;--plot-width:0.057266807039%"></b><i style="--plot-x:84.025158083558%;--plot-y:25.000000000000%"></i><i style="--plot-x:84.069372142434%;--plot-y:50.000000000000%"></i><i style="--plot-x:84.082424890598%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">65.99–66.05 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:82.486193629780%;--plot-width:0.077627553887%"></b><i style="--plot-x:82.563821183666%;--plot-y:25.000000000000%"></i><i style="--plot-x:82.548451391052%;--plot-y:50.000000000000%"></i><i style="--plot-x:82.486193629780%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">0.0684–0.1019 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:3.419884950017%;--plot-width:1.677218249961%"></b><i style="--plot-x:5.097103199978%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.472255550014%;--plot-y:50.000000000000%"></i><i style="--plot-x:3.419884950017%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">1.121–1.125 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:56.070304200011%;--plot-width:0.175147050004%"></b><i style="--plot-x:56.245451250015%;--plot-y:25.000000000000%"></i><i style="--plot-x:56.070304200011%;--plot-y:50.000000000000%"></i><i style="--plot-x:56.206532049964%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">295.1–445.8 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:7.377182628516%;--plot-width:3.766719735529%"></b><i style="--plot-x:7.377182628516%;--plot-y:25.000000000000%"></i><i style="--plot-x:10.964414802716%;--plot-y:50.000000000000%"></i><i style="--plot-x:11.143902364044%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">3,291–3,298 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:82.264506798326%;--plot-width:0.186606439383%"></b><i style="--plot-x:82.274503473712%;--plot-y:25.000000000000%"></i><i style="--plot-x:82.451113237709%;--plot-y:50.000000000000%"></i><i style="--plot-x:82.264506798326%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 29 input tokens</strong> (Native timing): 67.22012646684675, 67.25549771394756, 67.26593991247813 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,629 input tokens</strong> (Native timing): 66.05105694693292, 66.03876111284151, 65.98895490382371 tok/s</li>
<li><strong>Time to first token · Short workload · 29 input tokens</strong> (Recorded TTFT): 0.10194206399955874, 0.06944511100027739, 0.06839769900034298 s</li>
<li><strong>Time to first token · Substantial workload · 3,629 input tokens</strong> (Recorded TTFT): 1.1249090250003064, 1.1214060840002276, 1.124130640999283 s</li>
<li><strong>Prompt processing · Short workload · 29 input tokens</strong> (Native prefill): 295.0873051406244, 438.57659210864597, 445.75609456177557 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,629 input tokens</strong> (Native prefill): 3,290.980138948464, 3,298.044529508365, 3,290.5802719330454 tok/s</li>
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


<a id="openfrognano-4b-rtx5070-cuda-batch10-2026-12-06-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/openfrognano-4b/events/openfrognano-4b-rtx5070-cuda-batch10-2026-12-06/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `openfrognano-4b-rtx5070-cuda-batch10-on-2026-12-06` |
| Model | openfrognano-4b |
| Producer (model catalog) | Tiiny |
| Tested artifact | openfrognano-4b |
| Precision | BF16 |
| Artifact SHA-256 | `37463acb7703d5c13e4d9df9310b25b90aa69627f5cdf85e85735f2b05e24bd9` |
| Campaign | `openfrognano-4b-rtx5070-cuda-batch10-2026-12-06` |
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

36 PASS / 1 FAIL / 22 BUDGET_LIMITED over 59 capability identities. Two separate performance workloads completed. Coverage: `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`.

Advanced scheduling was fixed prospectively: Long Context → Reasoning → Tool Use → Coding. A deferred or ineligible section has no scored Advanced result.

- `coding`: `ADVANCE`.
- `long-context`: `DEFERRED`.
- `reasoning`: `DEFERRED`.
- `tool-use`: `NOT_ELIGIBLE`.

##### Practical Context: measured prompt geometry

5 PASS / 0 FAIL / 3 BUDGET_LIMITED across eight Practical Context tasks. 99.268–99.707% of task-specific targets; largest passing rendered prompt 8,135 tokens; largest attempted 8,168. Configured 16,384 is not a demonstrated maximum or useful-context frontier.

Occupancy compares the full native render with each frozen target. Marker depths use the controlled span for family A and the full render for Multi-Document.

| Unit | Target tokens | Rendered tokens | Occupancy | Marker depths (%) | Outcome |
|---|---:|---:|---:|---|---|
| `context-family-a-v3-3072-seed-314159` | 3,072 | 3,055 | 99.447% | 1.983, 25.017, 49.802, 74.719, 94.746 | PASS |
| `context-family-a-v3-3072-seed-42` | 3,072 | 3,054 | 99.414% | 2.017, 24.959, 49.917, 74.744, 94.744 | BUDGET_LIMITED |
| `context-family-a-v3-4096-seed-314159` | 4,096 | 4,080 | 99.609% | 2.000, 24.907, 49.815, 74.599, 94.545 | PASS |
| `context-family-a-v3-4096-seed-42` | 4,096 | 4,067 | 99.292% | 2.006, 24.988, 49.901, 74.839, 94.948 | PASS |
| `context-family-a-v3-8192-seed-314159` | 8,192 | 8,134 | 99.292% | 1.999, 24.985, 49.994, 74.941, 94.880 | PASS |
| `context-family-a-v3-8192-seed-42` | 8,192 | 8,135 | 99.304% | 1.999, 24.957, 49.877, 74.907, 94.856 | PASS |
| `context-multidocument-v3-6144-seed-42` | 6,144 | 6,099 | 99.268% | 5.903, 29.890, 44.089, 54.829, 67.847, 81.768, 92.786 | BUDGET_LIMITED |
| `context-multidocument-v3-8192-seed-42` | 8,192 | 8,168 | 99.707% | 5.877, 29.811, 43.805, 54.652, 67.605, 81.721, 92.703 | BUDGET_LIMITED |

##### Advanced Coding: independent result

3 PASS / 0 FAIL / 0 BUDGET_LIMITED over three witness-selected tasks (`coding-advanced/2`).

- `advanced-module-01`: PASS (168 rendered prompt tokens; 7,382 native completion tokens).
- `advanced-repair-multi-01`: PASS (282 rendered prompt tokens; 4,162 native completion tokens).
- `advanced-repair-supplied-01`: PASS (272 rendered prompt tokens; 5,485 native completion tokens).


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-06: Tiiny OpenFrogNano-4B Round 2: Model/Core and Advanced Coding

HUMAN_ACCEPTED: exact RTX 5070 CUDA deployment

Configuration: BF16: llama.cpp / RTX 5070 CUDA, reasoning ON · `openfrognano-4b-rtx5070-cuda-batch10-on-2026-12-06`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="openfrognano-4b-localmaxxing-2026-12-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-06">2026-12-06</time>
<h3><a href="#openfrognano-4b-localmaxxing-2026-12-06">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">BF16 · RTX 5070 · llama.cpp (CUDA) b12556</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>66.97 tok/s native generation on RTX 5070 CUDA (BF16); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/openfrognano-4b/events/openfrognano-4b-localmaxxing-2026-12-06/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="openfrognano-4b-localmaxxing-2026-12-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-06). Event: openfrognano-4b-localmaxxing-2026-12-06. Configuration: openfrognano-4b-rtx5070-cuda-batch10-on-2026-12-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/openfrognano-4b/events/openfrognano-4b-localmaxxing-2026-12-06/REPORT.md.</p>
<p><a href="#openfrognano-4b-localmaxxing-2026-12-06" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/bartowski/Tiiny_OpenFrogNano-4B-GGUF?run=cmxbtwp4a006iqm01l5bnugay) (`cmxbtwp4a006iqm01l5bnugay`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 66.970 tok/s |
| Native prefill | 1488.735 tok/s |
| Client time to first token | 149.623 ms |
| Prompt / completion | 218 / 1024 tokens |
| Sampled peak VRAM | 8,978 MiB |

###### Tested deployment

- NVIDIA GeForce RTX 5070 / CUDA; llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7`. Native SM120a CUDA 12.8.1; NVIDIA driver 595.112.07; reasoning ON; FlashAttention off; FP16 KV; no speculative decoding; one slot; 16,384 configured context. Not a serving recommendation. 33/33 reported CUDA offload layers; CUDA model buffer 8,023.67 MiB; CPU-mapped model buffer 1,212.50 MiB, reported separately. FP16 KV 512 MiB and recurrent state 50.25 MiB.
- [Original publisher revision](https://huggingface.co/Tiiny/OpenFrogNano-4B/tree/0d7fd0232473f531ef072364648381d78109a257); [verified GGUF revision](https://huggingface.co/bartowski/Tiiny_OpenFrogNano-4B-GGUF/tree/fda227e0ccd4001a834356b3fa1503e922532ed0). Apache-2.0. No weights redistributed. bartowski/Tiiny_OpenFrogNano-4B-GGUF; revision fda227e0ccd4001a834356b3fa1503e922532ed0; GGUF BF16; 8424391072 bytes; SHA-256 37463acb7703d5c13e4d9df9310b25b90aa69627f5cdf85e85735f2b05e24bd9.

###### Measurement scope

LocalMaxxing canonical `code-v1`, greedy, one slot, two warmups and five timed streams, `cache_prompt:false` and zero reported cache hits. Decode is the median timed observation (`timed-3`); prefill and client TTFT come from the same repeat. TTFT ends at the first streamed reasoning or content delta. Native emitted-token counts are inclusive.

Dedicated benchmark only, not WELP science, context validation, cold-start measurement, or a deployment recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-06: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: BF16: llama.cpp / RTX 5070 CUDA, reasoning ON · `openfrognano-4b-rtx5070-cuda-batch10-on-2026-12-06`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Tiiny OpenFrogNano-4B Round 2: Model/Core and Advanced Coding (2026-12-06)](#openfrognano-4b-rtx5070-cuda-batch10-2026-12-06).
- Performance is deployment-attributed, never model-quality credit. [Tiiny OpenFrogNano-4B Round 2: Model/Core and Advanced Coding (2026-12-06)](#openfrognano-4b-rtx5070-cuda-batch10-2026-12-06).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Tiiny OpenFrogNano-4B Round 2: Model/Core and Advanced Coding (2026-12-06)](#openfrognano-4b-rtx5070-cuda-batch10-2026-12-06).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>BF16: llama.cpp / RTX 5070 CUDA, reasoning ON<small>GGUF · BF16 · llama.cpp b12556 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning ON · 2 events</small></summary>

- Full profile name: BF16: llama.cpp / RTX 5070 CUDA, reasoning ON.
- Profile identity: `openfrognano-4b-rtx5070-cuda-batch10-on-2026-12-06`.
- Status: current.
- Deployment topology (as recorded): Native SM120a CUDA 12.8.1; NVIDIA driver 595.112.07; reasoning ON; FlashAttention off; FP16 KV; no speculative decoding; one slot; 16,384 configured context. Not a serving recommendation. 33/33 reported CUDA offload layers; CUDA model buffer 8,023.67 MiB; CPU-mapped model buffer 1,212.50 MiB, reported separately. FP16 KV 512 MiB and recurrent state 50.25 MiB.
- Artifact (as recorded): bartowski/Tiiny_OpenFrogNano-4B-GGUF; revision fda227e0ccd4001a834356b3fa1503e922532ed0; GGUF BF16; 8424391072 bytes; SHA-256 37463acb7703d5c13e4d9df9310b25b90aa69627f5cdf85e85735f2b05e24bd9
- Artifact revision: fda227e0ccd4001a834356b3fa1503e922532ed0.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.2, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/openfrognano-4b/profiles/openfrognano-4b-rtx5070-cuda-batch10-on-2026-12-06/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-06)](/evaluations/openfrognano-4b#openfrognano-4b-localmaxxing-2026-12-06); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)
- [Tiiny OpenFrogNano-4B Round 2: Model/Core and Advanced Coding (2026-12-06)](/evaluations/openfrognano-4b#openfrognano-4b-rtx5070-cuda-batch10-2026-12-06); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/openfrognano-4b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-06 Model/Core + Advanced Coding</summary>

- Campaign: `openfrognano-4b-rtx5070-cuda-batch10-2026-12-06`
- Export disposition: WEBSITE_READY; publication date 2026-12-06
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/openfrognano-4b/events/openfrognano-4b-rtx5070-cuda-batch10-2026-12-06/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-06
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted the exact OpenFrogNano Round 2 BF16 Model/Core and Advanced Coding results, preserving valid failures, budget limits and native completion lengths. No inference about comparative training-round improvements.
- Review source SHA-256: `b85cf904d888a9bb87441c297bfe1b41e58dd74ad0d795328a14f34a3e7dd226`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `e2a1b6cfaab4a6b26ae325588915ad056840bbe87342d5d8176231eade956e96` |
| coding | `5017fd87915ad44c5dc72951ebb254913746b62b0950df91dea1bcc18b22cc19` |

- Artifact revision: fda227e0ccd4001a834356b3fa1503e922532ed0
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-06`, event_id `openfrognano-4b-rtx5070-cuda-batch10-2026-12-06`, event_type `welp-recharacterization`, model_id `openfrognano-4b`, profile_id `openfrognano-4b-rtx5070-cuda-batch10-on-2026-12-06`
- Export source pin: repository-cache WumboLabs/evaluations @ `32154f76d8fd2b52dad1007602b7fe849aa8a5cd` path models/openfrognano-4b/events/openfrognano-4b-rtx5070-cuda-batch10-2026-12-06/website-publication.json sha256 `07df6b478f74934b013f8d4a2ec8585707adec2a5f4163945c3fad2cc57b1bfc`

<p><small>Historical publication provenance note (as recorded): Owner-dated acceptance 2026-12-06; decision-source SHA-256 b85cf904d888a9bb87441c297bfe1b41e58dd74ad0d795328a14f34a3e7dd226.</small></p>

</details>

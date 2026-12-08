+++
title = "Google Gemma 4 E2B IT"
description = "Tested configurations, results, and original evidence for Google Gemma 4 E2B IT."
template = "lab_model.html"
weight = 1

[extra]
kind = "model"
model_id = "gemma-4-e2b-it"
vendor = "Google"
findings_first = true
catalog_artifact = "GGUF · BF16"
catalog_profile_id = "gemma-4-e2b-it-rtx5070-cuda-batch10-on-2026-12-06"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-06
opening_condition = "BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on"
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

<p class="evaluation-card-source"><a href="#gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06">2026-12-06 event</a> · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>44</strong> PASS</li><li class="is-fail"><strong>15</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:44"></span><span class="is-fail" style="flex-grow:15"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06">2026-12-06 event</a> · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 44 PASS · 15 FAIL</span><span class="lab-chart-source">2026-12-06 · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="6" height="10"/><rect class="lab-bar-fail" x="6" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>6</b> PASS · <b>2</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>2</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="5" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>5</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="0" height="10"/><rect class="lab-bar-fail" x="0" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>0</b> PASS · <b>2</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="0" height="10"/><rect class="lab-bar-fail" x="0" width="3" height="10"/></svg></span><span class="lab-cap-count"><b>0</b> PASS · <b>3</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-06 · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 35 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>110.5–110.6 tok/s</dd>
<dt>Substantial workload · 3,635 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>100.7–100.7 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 35 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.05267–0.05662 s</dd>
<dt>Substantial workload · 3,635 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.2689–0.2799 s</dd>
</dl></div>
</div>

[View the full measurements](#gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

6 PASS / 2 FAIL / 0 BUDGET_LIMITED across eight Practical Context tasks. 98.975–99.646% of task-specific targets; largest passing rendered prompt 8,111 tokens; largest attempted 8,163. Configured 16,384 is not a demonstrated maximum or useful-context frontier.

<p class="evaluation-card-source"><a href="#gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06">2026-12-06 event</a> · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-06">2026-12-06</time>
<h3><a href="#gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06">Advanced Reasoning + Model/Core</a></h3>
<p class="evaluation-condition">BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Reasoning:</strong> 3 PASS · 3 recorded</li>
<li><strong>Model/Core:</strong> 44 PASS · 15 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Context 2 FAIL · Instruction following 1 FAIL · Reasoning 2 FAIL · Reliability 5 FAIL · Structured output 2 FAIL · Tool use 3 FAIL</li>
<li class="evaluation-brief-note">6 PASS / 2 FAIL / 0 BUDGET_LIMITED across eight Practical Context tasks. 98.975–99.646% of task-specific targets; largest passing rendered prompt 8,111 tokens; largest attempted 8,163. Configured 16,384 is not a demonstrated maximum or useful-context frontier.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/gemma-4-e2b-it/events/gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06/REPORT.md">Original report</a>
<a href="#gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Reasoning + Model/Core (2026-12-06). Event: gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06. Configuration: gemma-4-e2b-it-rtx5070-cuda-batch10-on-2026-12-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/gemma-4-e2b-it/events/gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06/REPORT.md.</p>
<p><a href="#gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

Core Coding 5/5, structured output 0/2, scored tool use 0/3. Passing native tool transport does not erase scored failures. No controlled superiority claim against NVIDIA Bolt E2B, a distinct model/deployment.

36/36 reported CUDA offload layers; CUDA model buffer 4,384.87 MiB; CPU-mapped model buffers 5,248 MiB including a 4,480 MiB lazy-mapped PLE tensor. Shared FP16 KV allocated 96 MiB global and 13.50 MiB SWA. Mapped bytes are not measured resident host RAM; sampled VRAM is not the whole memory footprint.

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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>44</strong> PASS</li><li class="is-fail"><strong>15</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:44"></span><span class="is-fail" style="flex-grow:15"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 46 PASS, 15 FAIL.

**Negative or limited outcomes:** 15 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-repo-state` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `multi-turn-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-schema-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-semantics-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-permission-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-recovery-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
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
| context | 6 | 2 | 8 | 8 | COMPLETE |
| instruction_following | 14 | 1 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 4 | 2 | 6 | 6 | COMPLETE |
| reliability | 15 | 5 | 20 | 20 | COMPLETE |
| structured_output | 0 | 2 | 2 | 2 | COMPLETE |
| tool_use | 0 | 3 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **4.73 GiB** (5,077,204,992 bytes).


<a id="gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 35 input tokens</span><span class="lab-repeat-value">110.5–110.6 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:55.270197572533%;--plot-width:0.037823860432%"></b><i style="--plot-x:55.308021432964%;--plot-y:25.000000000000%"></i><i style="--plot-x:55.307328073484%;--plot-y:50.000000000000%"></i><i style="--plot-x:55.270197572533%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,635 input tokens</span><span class="lab-repeat-value">100.69607545345048–100.70688486491721 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:50.348037726725%;--plot-width:0.005404705733%"></b><i style="--plot-x:50.348037726725%;--plot-y:25.000000000000%"></i><i style="--plot-x:50.351993634623%;--plot-y:50.000000000000%"></i><i style="--plot-x:50.353442432459%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 35 input tokens</span><span class="lab-repeat-value">0.05267–0.05662 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:13.166691750030%;--plot-width:0.989442499758%"></b><i style="--plot-x:14.156134249788%;--plot-y:25.000000000000%"></i><i style="--plot-x:13.166691750030%;--plot-y:50.000000000000%"></i><i style="--plot-x:13.215869749729%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,635 input tokens</span><span class="lab-repeat-value">0.2689–0.2799 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:67.227569250008%;--plot-width:2.751410000201%"></b><i style="--plot-x:69.978979250209%;--plot-y:25.000000000000%"></i><i style="--plot-x:67.227569250008%;--plot-y:50.000000000000%"></i><i style="--plot-x:68.814209749689%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.1</span><span>0.2</span><span>0.3</span><span>0.4</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 35 input tokens</span><span class="lab-repeat-value">1,384–1,726 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:6.920552062325%;--plot-width:1.708639259174%"></b><i style="--plot-x:6.920552062325%;--plot-y:25.000000000000%"></i><i style="--plot-x:8.629191321499%;--plot-y:50.000000000000%"></i><i style="--plot-x:8.531175352216%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,635 input tokens</span><span class="lab-repeat-value">1.599e+04–1.655e+04 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:79.967089197953%;--plot-width:2.766510885805%"></b><i style="--plot-x:79.967089197953%;--plot-y:25.000000000000%"></i><i style="--plot-x:82.733600083758%;--plot-y:50.000000000000%"></i><i style="--plot-x:80.963814631843%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5,000</span><span>10,000</span><span>15,000</span><span>20,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 35 input tokens</strong> (Native timing): 110.61604286592893, 110.61465614696706, 110.54039514506584 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,635 input tokens</strong> (Native timing): 100.69607545345048, 100.70398726924539, 100.70688486491721 tok/s</li>
<li><strong>Time to first token · Short workload · 35 input tokens</strong> (Recorded TTFT): 0.05662453699915204, 0.05266676700011885, 0.052863478998915525 s</li>
<li><strong>Time to first token · Substantial workload · 3,635 input tokens</strong> (Recorded TTFT): 0.2799159170008352, 0.2689102770000318, 0.2752568389987573 s</li>
<li><strong>Prompt processing · Short workload · 35 input tokens</strong> (Native prefill): 1,384.1104124649028, 1,725.8382642998026, 1,706.2350704431335 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,635 input tokens</strong> (Native prefill): 15,993.417839590638, 16,546.72001675156, 16,192.76292636859 tok/s</li>
</ul></details>


<a id="gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/gemma-4-e2b-it/events/gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `gemma-4-e2b-it-rtx5070-cuda-batch10-on-2026-12-06` |
| Model | gemma-4-e2b-it |
| Producer (model catalog) | Google |
| Tested artifact | gemma-4-e2b-it |
| Precision | BF16 |
| Artifact SHA-256 | `64fd524bfc9d53be67c27a63ddd98df0930883a4bcb855f8bc60470f6c4ef5ee` |
| Campaign | `gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06` |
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

44 PASS / 15 FAIL / 0 BUDGET_LIMITED over 59 capability identities. Two separate performance workloads completed. Coverage: `COMPLETE`.

Advanced scheduling was fixed prospectively: Long Context → Reasoning → Tool Use → Coding. A deferred or ineligible section has no scored Advanced result.

- `coding`: `DEFERRED`.
- `long-context`: `NOT_ELIGIBLE`.
- `reasoning`: `ADVANCE`.
- `tool-use`: `NOT_ELIGIBLE`.

##### Practical Context: measured prompt geometry

6 PASS / 2 FAIL / 0 BUDGET_LIMITED across eight Practical Context tasks. 98.975–99.646% of task-specific targets; largest passing rendered prompt 8,111 tokens; largest attempted 8,163. Configured 16,384 is not a demonstrated maximum or useful-context frontier.

Occupancy compares the full native render with each frozen target. Marker depths use the controlled span for family A and the full render for Multi-Document.

| Unit | Target tokens | Rendered tokens | Occupancy | Marker depths (%) | Outcome |
|---|---:|---:|---:|---|---|
| `context-family-a-v3-3072-seed-314159` | 3,072 | 3,042 | 99.023% | 1.992, 24.967, 49.900, 74.867, 94.821 | PASS |
| `context-family-a-v3-3072-seed-42` | 3,072 | 3,042 | 99.023% | 1.992, 24.967, 49.900, 74.867, 94.821 | PASS |
| `context-family-a-v3-4096-seed-314159` | 4,096 | 4,054 | 98.975% | 1.988, 25.000, 49.975, 74.975, 94.955 | PASS |
| `context-family-a-v3-4096-seed-42` | 4,096 | 4,054 | 98.975% | 1.988, 25.000, 49.975, 74.975, 94.955 | PASS |
| `context-family-a-v3-8192-seed-314159` | 8,192 | 8,111 | 99.011% | 2.005, 25.009, 50.031, 75.040, 95.050 | PASS |
| `context-family-a-v3-8192-seed-42` | 8,192 | 8,111 | 99.011% | 1.992, 25.009, 50.031, 75.040, 95.050 | PASS |
| `context-multidocument-v3-6144-seed-42` | 6,144 | 6,086 | 99.056% | 6.014, 29.938, 43.838, 54.798, 67.795, 81.893, 92.967 | FAIL |
| `context-multidocument-v3-8192-seed-42` | 8,192 | 8,163 | 99.646% | 5.966, 29.732, 43.722, 54.723, 67.610, 81.698, 92.527 | FAIL |


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-06: Google Gemma 4 E2B IT: Model/Core and Advanced Reasoning

HUMAN_ACCEPTED: exact RTX 5070 CUDA deployment

Configuration: BF16: llama.cpp / RTX 5070 CUDA, reasoning ON · `gemma-4-e2b-it-rtx5070-cuda-batch10-on-2026-12-06`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Google Gemma 4 E2B IT: Model/Core and Advanced Reasoning (2026-12-06)](#gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06).
- Performance is deployment-attributed, never model-quality credit. [Google Gemma 4 E2B IT: Model/Core and Advanced Reasoning (2026-12-06)](#gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Google Gemma 4 E2B IT: Model/Core and Advanced Reasoning (2026-12-06)](#gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>BF16: llama.cpp / RTX 5070 CUDA, reasoning ON<small>GGUF · BF16 · llama.cpp b12556 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: BF16: llama.cpp / RTX 5070 CUDA, reasoning ON.
- Profile identity: `gemma-4-e2b-it-rtx5070-cuda-batch10-on-2026-12-06`.
- Status: current.
- Deployment topology (as recorded): Native SM120a CUDA 12.8.1; NVIDIA driver 595.112.07; reasoning ON; FlashAttention off; FP16 KV; no speculative decoding; one slot; 16,384 configured context. Not a serving recommendation. 36/36 reported CUDA offload layers; CUDA model buffer 4,384.87 MiB; CPU-mapped model buffers 5,248 MiB including a 4,480 MiB lazy-mapped PLE tensor. Shared FP16 KV allocated 96 MiB global and 13.50 MiB SWA. Mapped bytes are not measured resident host RAM; sampled VRAM is not the whole memory footprint.
- Artifact (as recorded): ggml-org/gemma-4-E2B-it-GGUF; revision 2a8538c2e2d4687953a86c422c7c623cfd022880; GGUF BF16; 9311299520 bytes; SHA-256 64fd524bfc9d53be67c27a63ddd98df0930883a4bcb855f8bc60470f6c4ef5ee
- Artifact revision: 2a8538c2e2d4687953a86c422c7c623cfd022880.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.2, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/gemma-4-e2b-it/profiles/gemma-4-e2b-it-rtx5070-cuda-batch10-on-2026-12-06/profile.json)

Events on this configuration:

- [Google Gemma 4 E2B IT: Model/Core and Advanced Reasoning (2026-12-06)](/evaluations/gemma-4-e2b-it#gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/gemma-4-e2b-it)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-06 Advanced Reasoning + Model/Core</summary>

- Campaign: `gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06`
- Export disposition: WEBSITE_READY; publication date 2026-12-06
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/gemma-4-e2b-it/events/gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-06
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted the exact Google Gemma 4 E2B IT text BF16 Model/Core and Advanced Reasoning results, including scored tool and schema failures. CPU-mapped PLE is separate from GPU memory; no controlled comparison with NVIDIA Bolt E2B.
- Review source SHA-256: `b85cf904d888a9bb87441c297bfe1b41e58dd74ad0d795328a14f34a3e7dd226`

| Section | Manifest SHA-256 |
|---|---|
| advanced-reasoning | `86924ff592670b7d24c68f8406085e3bebe036244130e1bfd7d11337ca2e2c01` |
| baseline | `c470347249cf58b4f7def560276423904341a2c90e2707866a9390b4ab512f42` |

- Artifact revision: 2a8538c2e2d4687953a86c422c7c623cfd022880
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-06`, event_id `gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06`, event_type `welp-recharacterization`, model_id `gemma-4-e2b-it`, profile_id `gemma-4-e2b-it-rtx5070-cuda-batch10-on-2026-12-06`
- Export source pin: repository-cache WumboLabs/evaluations @ `32154f76d8fd2b52dad1007602b7fe849aa8a5cd` path models/gemma-4-e2b-it/events/gemma-4-e2b-it-rtx5070-cuda-batch10-2026-12-06/website-publication.json sha256 `bba74af8aa26a51047c285d318dafeb56c2abb57a391996e2149903966a968f7`

<p><small>Historical publication provenance note (as recorded): Owner-dated acceptance 2026-12-06; decision-source SHA-256 b85cf904d888a9bb87441c297bfe1b41e58dd74ad0d795328a14f34a3e7dd226.</small></p>

</details>

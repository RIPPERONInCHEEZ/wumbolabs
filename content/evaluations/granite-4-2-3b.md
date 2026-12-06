+++
title = "IBM Granite 4.2 3B"
description = "Tested configurations, results, and original evidence for IBM Granite 4.2 3B."
template = "lab_model.html"
weight = 2

[extra]
kind = "model"
model_id = "granite-4.2-3b"
vendor = "IBM"
findings_first = true
catalog_artifact = "GGUF · BF16"
catalog_profile_id = "granite-4.2-3b-rtx5070-cuda-batch10-on-2026-12-06"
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

### Advanced Long Context {#advanced-long-context-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>1</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li><li class="is-other"><strong>1</strong> NOT_EVALUABLE</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:1"></span><span class="is-fail" style="flex-grow:1"></span><span class="is-other" style="flex-grow:1"></span></div>
</div>

1 BUDGET_LIMITED.

<p class="evaluation-card-source"><a href="#granite-42-3b-rtx5070-cuda-batch10-2026-12-06">2026-12-06 event</a> · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">57 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>50</strong> PASS</li><li class="is-fail"><strong>7</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:50"></span><span class="is-fail" style="flex-grow:7"></span></div>
</div>

2 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#granite-42-3b-rtx5070-cuda-batch10-2026-12-06">2026-12-06 event</a> · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>57 scored capability checks · 50 PASS · 7 FAIL</span><span class="lab-chart-source">2026-12-06 · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="12" height="10"/><rect class="lab-bar-fail" x="12" width="7" height="10"/></svg></span><span class="lab-cap-count"><b>12</b> PASS · <b>7</b> FAIL · 19 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">2 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-06 · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 32 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>80.17–80.26 tok/s</dd>
<dt>Substantial workload · 3,633 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>76.07–76.14 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 32 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.04319–0.04409 s</dd>
<dt>Substantial workload · 3,633 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>1.323–1.325 s</dd>
</dl></div>
</div>

[View the full measurements](#granite-42-3b-rtx5070-cuda-batch10-2026-12-06-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-06)](#granite-4-2-3b-localmaxxing-2026-12-06) · BF16 · RTX 5070 · llama.cpp (CUDA) b12556.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="granite-42-3b-rtx5070-cuda-batch10-2026-12-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-06">2026-12-06</time>
<h3><a href="#granite-42-3b-rtx5070-cuda-batch10-2026-12-06">Advanced Long Context + Model/Core</a></h3>
<p class="evaluation-condition">BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Long Context:</strong> 1 PASS, 1 FAIL, 1 NOT_EVALUABLE · 3 recorded</li>
<li class="evaluation-brief-note">1 BUDGET_LIMITED.</li>
<li><strong>Model/Core:</strong> 50 PASS · 7 FAIL · 57 scored. 2 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reliability 7 FAIL</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/granite-4.2-3b/events/granite-42-3b-rtx5070-cuda-batch10-2026-12-06/REPORT.md">Original report</a>
<a href="#granite-42-3b-rtx5070-cuda-batch10-2026-12-06-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="granite-42-3b-rtx5070-cuda-batch10-2026-12-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Long Context + Model/Core (2026-12-06). Event: granite-42-3b-rtx5070-cuda-batch10-2026-12-06. Configuration: granite-4.2-3b-rtx5070-cuda-batch10-on-2026-12-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/granite-4.2-3b/events/granite-42-3b-rtx5070-cuda-batch10-2026-12-06/REPORT.md.</p>
<p><a href="#granite-42-3b-rtx5070-cuda-batch10-2026-12-06" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

Core Coding 5/5, structured output 2/2, scored tool use 3/3. Advanced retrieval exhausted its 4,096-token completion allowance; no demonstrated retrieval error. Synthesis passed; retention failed.

41/41 reported CUDA offload layers; CUDA weight buffer 6,490.79 MiB; CPU-mapped model buffer 490.00 MiB, reported separately. FP16 KV 1,280 MiB.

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

##### advanced-long-context (long-context-advanced/1)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>1</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li><li class="is-other"><strong>1</strong> NOT_EVALUABLE</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:1"></span><span class="is-fail" style="flex-grow:1"></span><span class="is-other" style="flex-grow:1"></span></div>
</div>

2 scored; 1 outside the scored denominator.

**Negative or limited outcomes:** 1 FAIL; 1 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-lc-retention-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `advanced-lc-retrieval-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">57 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>50</strong> PASS</li><li class="is-fail"><strong>7</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:50"></span><span class="is-fail" style="flex-grow:7"></span></div>
</div>

2 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 52 PASS, 7 FAIL, 2 NOT_EVALUABLE.

**Negative or limited outcomes:** 7 FAIL; 2 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-cuda` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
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
| context | 8 | 0 | 8 | 8 | COMPLETE |
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 0 | 6 | 5 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| reliability | 12 | 7 | 20 | 19 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **8.23 GiB** (8,839,495,680 bytes).


<a id="granite-42-3b-rtx5070-cuda-batch10-2026-12-06-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">80.17–80.26 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:80.174850892207%;--plot-width:0.083021140106%"></b><i style="--plot-x:80.174850892207%;--plot-y:25.000000000000%"></i><i style="--plot-x:80.257872032313%;--plot-y:50.000000000000%"></i><i style="--plot-x:80.239602430213%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,633 input tokens</span><span class="lab-repeat-value">76.07–76.14 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:76.070838981877%;--plot-width:0.070889185335%"></b><i style="--plot-x:76.070838981877%;--plot-y:25.000000000000%"></i><i style="--plot-x:76.134200732934%;--plot-y:50.000000000000%"></i><i style="--plot-x:76.141728167212%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">0.04319–0.04409 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:2.159537700004%;--plot-width:0.044796250017%"></b><i style="--plot-x:2.204333950021%;--plot-y:25.000000000000%"></i><i style="--plot-x:2.159537700004%;--plot-y:50.000000000000%"></i><i style="--plot-x:2.190107999991%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,633 input tokens</span><span class="lab-repeat-value">1.323–1.325 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:66.135126649988%;--plot-width:0.114487200017%"></b><i style="--plot-x:66.249613850005%;--plot-y:25.000000000000%"></i><i style="--plot-x:66.135126649988%;--plot-y:50.000000000000%"></i><i style="--plot-x:66.248388050008%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">1,789–1,980 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:44.722719141324%;--plot-width:4.788358962402%"></b><i style="--plot-x:44.722719141324%;--plot-y:25.000000000000%"></i><i style="--plot-x:49.446813770938%;--plot-y:50.000000000000%"></i><i style="--plot-x:49.511078103726%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,633 input tokens</span><span class="lab-repeat-value">2,787–2,790 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:69.664910438500%;--plot-width:0.088011005081%"></b><i style="--plot-x:69.664910438500%;--plot-y:25.000000000000%"></i><i style="--plot-x:69.752921443580%;--plot-y:50.000000000000%"></i><i style="--plot-x:69.738085786484%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 32 input tokens</strong> (Native timing): 80.17485089220666, 80.25787203231252, 80.23960243021335 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,633 input tokens</strong> (Native timing): 76.07083898187697, 76.13420073293372, 76.14172816721178 tok/s</li>
<li><strong>Time to first token · Short workload · 32 input tokens</strong> (Recorded TTFT): 0.044086679000429285, 0.04319075400007932, 0.04380215999981374 s</li>
<li><strong>Time to first token · Substantial workload · 3,633 input tokens</strong> (Recorded TTFT): 1.3249922770000921, 1.322702532999756, 1.3249677610001527 s</li>
<li><strong>Prompt processing · Short workload · 32 input tokens</strong> (Native prefill): 1,788.9087656529516, 1,977.8725508375055, 1,980.443124149028 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,633 input tokens</strong> (Native prefill): 2,786.5964175399868, 2,790.116857743208, 2,789.5234314593436 tok/s</li>
</ul></details>


<a id="granite-42-3b-rtx5070-cuda-batch10-2026-12-06-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/granite-4.2-3b/events/granite-42-3b-rtx5070-cuda-batch10-2026-12-06/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `granite-4.2-3b-rtx5070-cuda-batch10-on-2026-12-06` |
| Model | granite-4.2-3b |
| Producer (model catalog) | IBM |
| Tested artifact | granite-4.2-3b |
| Precision | BF16 |
| Artifact SHA-256 | `8aad15f38ab5796190c9701b1913fd8f0bef01968a42cd16ffe469831564ef47` |
| Campaign | `granite-42-3b-rtx5070-cuda-batch10-2026-12-06` |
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

50 PASS / 7 FAIL / 2 BUDGET_LIMITED over 59 capability identities. Two separate performance workloads completed. Coverage: `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`.

Advanced scheduling was fixed prospectively: Long Context → Reasoning → Tool Use → Coding. A deferred or ineligible section has no scored Advanced result.

- `coding`: `DEFERRED`.
- `long-context`: `ADVANCE`.
- `reasoning`: `DEFERRED`.
- `tool-use`: `DEFERRED`.

##### Practical Context: measured prompt geometry

8 PASS / 0 FAIL / 0 BUDGET_LIMITED across eight Practical Context tasks. 99.219–99.646% of task-specific targets; largest passing rendered prompt 8,163 tokens; largest attempted 8,163. Configured 16,384 is not a demonstrated maximum or useful-context frontier.

Occupancy compares the full native render with each frozen target. Marker depths use the controlled span for family A and the full render for Multi-Document.

| Unit | Target tokens | Rendered tokens | Occupancy | Marker depths (%) | Outcome |
|---|---:|---:|---:|---|---|
| `context-family-a-v3-3072-seed-314159` | 3,072 | 3,052 | 99.349% | 1.985, 25.008, 49.818, 74.826, 94.840 | PASS |
| `context-family-a-v3-3072-seed-42` | 3,072 | 3,052 | 99.349% | 2.018, 24.975, 49.917, 74.793, 94.773 | PASS |
| `context-family-a-v3-4096-seed-314159` | 4,096 | 4,076 | 99.512% | 2.001, 24.932, 49.864, 74.673, 94.663 | PASS |
| `context-family-a-v3-4096-seed-42` | 4,096 | 4,064 | 99.219% | 2.007, 24.981, 49.988, 74.895, 94.994 | PASS |
| `context-family-a-v3-8192-seed-314159` | 8,192 | 8,132 | 99.268% | 1.999, 24.991, 49.994, 74.948, 94.891 | PASS |
| `context-family-a-v3-8192-seed-42` | 8,192 | 8,134 | 99.292% | 1.999, 24.960, 49.895, 74.917, 94.867 | PASS |
| `context-multidocument-v3-6144-seed-42` | 6,144 | 6,099 | 99.268% | 6.050, 29.907, 43.942, 54.829, 67.946, 81.882, 92.966 | PASS |
| `context-multidocument-v3-8192-seed-42` | 8,192 | 8,163 | 99.646% | 5.954, 29.891, 43.673, 54.698, 67.598, 81.686, 92.613 | PASS |

##### Advanced Long Context: independent result

1 PASS / 1 FAIL / 1 BUDGET_LIMITED over three witness-selected tasks (`long-context-advanced/1`).

- `advanced-lc-retention-01`: FAIL (10,370 rendered prompt tokens; 609 native completion tokens).
- `advanced-lc-retrieval-01`: BUDGET_LIMITED (6,929 rendered prompt tokens; 4,096 native completion tokens).
- `advanced-lc-synthesis-01`: PASS (6,983 rendered prompt tokens; 680 native completion tokens).


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-06: IBM Granite 4.2 3B: Model/Core and Advanced Long Context

HUMAN_ACCEPTED: exact RTX 5070 CUDA deployment

Configuration: BF16: llama.cpp / RTX 5070 CUDA, reasoning ON · `granite-4.2-3b-rtx5070-cuda-batch10-on-2026-12-06`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="granite-4-2-3b-localmaxxing-2026-12-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-06">2026-12-06</time>
<h3><a href="#granite-4-2-3b-localmaxxing-2026-12-06">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">BF16 · RTX 5070 · llama.cpp (CUDA) b12556</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>79.40 tok/s native generation on RTX 5070 CUDA (BF16); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/granite-4.2-3b/events/granite-4-2-3b-localmaxxing-2026-12-06/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="granite-4-2-3b-localmaxxing-2026-12-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-06). Event: granite-4-2-3b-localmaxxing-2026-12-06. Configuration: granite-4.2-3b-rtx5070-cuda-batch10-on-2026-12-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/granite-4.2-3b/events/granite-4-2-3b-localmaxxing-2026-12-06/REPORT.md.</p>
<p><a href="#granite-4-2-3b-localmaxxing-2026-12-06" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/ibm-granite/granite-4.2-3b-GGUF?run=cmxbtwmx8006bqm01hjda02vj) (`cmxbtwmx8006bqm01hjda02vj`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 79.401 tok/s |
| Native prefill | 3458.080 tok/s |
| Client time to first token | 67.940 ms |
| Prompt / completion | 225 / 1024 tokens |
| Sampled peak VRAM | 8,352 MiB |

###### Tested deployment

- NVIDIA GeForce RTX 5070 / CUDA; llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7`. Native SM120a CUDA 12.8.1; NVIDIA driver 595.112.07; reasoning ON; FlashAttention off; FP16 KV; no speculative decoding; one slot; 16,384 configured context. Not a serving recommendation. 41/41 reported CUDA offload layers; CUDA weight buffer 6,490.79 MiB; CPU-mapped model buffer 490.00 MiB, reported separately. FP16 KV 1,280 MiB.
- [Original publisher revision](https://huggingface.co/ibm-granite/granite-4.2-3b/tree/4e9c275e232f10211ec88644d106a1f6a1b60e06); [verified GGUF revision](https://huggingface.co/ibm-granite/granite-4.2-3b-GGUF/tree/c40945d71cd90f249a56985e8155551a9188dc30). Apache-2.0. No weights redistributed. ibm-granite/granite-4.2-3b-GGUF; revision c40945d71cd90f249a56985e8155551a9188dc30; GGUF BF16; 7323461152 bytes; SHA-256 8aad15f38ab5796190c9701b1913fd8f0bef01968a42cd16ffe469831564ef47.

###### Measurement scope

LocalMaxxing canonical `code-v1`, greedy, one slot, two warmups and five timed streams, `cache_prompt:false` and zero reported cache hits. Decode is the median timed observation (`timed-5`); prefill and client TTFT come from the same repeat. TTFT ends at the first streamed reasoning or content delta. Native emitted-token counts are inclusive.

Dedicated benchmark only, not WELP science, context validation, cold-start measurement, or a deployment recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-06: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: BF16: llama.cpp / RTX 5070 CUDA, reasoning ON · `granite-4.2-3b-rtx5070-cuda-batch10-on-2026-12-06`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [IBM Granite 4.2 3B: Model/Core and Advanced Long Context (2026-12-06)](#granite-42-3b-rtx5070-cuda-batch10-2026-12-06).
- Performance is deployment-attributed, never model-quality credit. [IBM Granite 4.2 3B: Model/Core and Advanced Long Context (2026-12-06)](#granite-42-3b-rtx5070-cuda-batch10-2026-12-06).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [IBM Granite 4.2 3B: Model/Core and Advanced Long Context (2026-12-06)](#granite-42-3b-rtx5070-cuda-batch10-2026-12-06).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>BF16: llama.cpp / RTX 5070 CUDA, reasoning ON<small>GGUF · BF16 · llama.cpp b12556 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning ON · 2 events</small></summary>

- Full profile name: BF16: llama.cpp / RTX 5070 CUDA, reasoning ON.
- Profile identity: `granite-4.2-3b-rtx5070-cuda-batch10-on-2026-12-06`.
- Status: current.
- Deployment topology (as recorded): Native SM120a CUDA 12.8.1; NVIDIA driver 595.112.07; reasoning ON; FlashAttention off; FP16 KV; no speculative decoding; one slot; 16,384 configured context. Not a serving recommendation. 41/41 reported CUDA offload layers; CUDA weight buffer 6,490.79 MiB; CPU-mapped model buffer 490.00 MiB, reported separately. FP16 KV 1,280 MiB.
- Artifact (as recorded): ibm-granite/granite-4.2-3b-GGUF; revision c40945d71cd90f249a56985e8155551a9188dc30; GGUF BF16; 7323461152 bytes; SHA-256 8aad15f38ab5796190c9701b1913fd8f0bef01968a42cd16ffe469831564ef47
- Artifact revision: c40945d71cd90f249a56985e8155551a9188dc30.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.2, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/granite-4.2-3b/profiles/granite-4.2-3b-rtx5070-cuda-batch10-on-2026-12-06/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-06)](/evaluations/granite-4-2-3b#granite-4-2-3b-localmaxxing-2026-12-06); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)
- [IBM Granite 4.2 3B: Model/Core and Advanced Long Context (2026-12-06)](/evaluations/granite-4-2-3b#granite-42-3b-rtx5070-cuda-batch10-2026-12-06); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/granite-4.2-3b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-06 Advanced Long Context + Model/Core</summary>

- Campaign: `granite-42-3b-rtx5070-cuda-batch10-2026-12-06`
- Export disposition: WEBSITE_READY; publication date 2026-12-06
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/granite-4.2-3b/events/granite-42-3b-rtx5070-cuda-batch10-2026-12-06/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-06
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted the exact IBM Granite BF16 Model/Core and Advanced Long Context results. Retrieval exhausted the generation budget, synthesis passed, and retention failed. GPU and host-mapped buffers remain separate; configured context does not establish useful context.
- Review source SHA-256: `b85cf904d888a9bb87441c297bfe1b41e58dd74ad0d795328a14f34a3e7dd226`

| Section | Manifest SHA-256 |
|---|---|
| advanced-long-context | `636cb9c975e83a0377dc89093a86277ab420525b2ec6d19495e2cd0e7baf34ac` |
| baseline | `ffc85ab24b64cbad4e120cdc026e23835cdc40c4649057c82b6b57e72bf3b329` |

- Artifact revision: c40945d71cd90f249a56985e8155551a9188dc30
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-06`, event_id `granite-42-3b-rtx5070-cuda-batch10-2026-12-06`, event_type `welp-recharacterization`, model_id `granite-4.2-3b`, profile_id `granite-4.2-3b-rtx5070-cuda-batch10-on-2026-12-06`
- Export source pin: repository-cache WumboLabs/evaluations @ `32154f76d8fd2b52dad1007602b7fe849aa8a5cd` path models/granite-4.2-3b/events/granite-42-3b-rtx5070-cuda-batch10-2026-12-06/website-publication.json sha256 `64461fb88f428b4dc54b207e08079335416baf952b87eeb9c6dc51c6ebf29153`

<p><small>Historical publication provenance note (as recorded): Owner-dated acceptance 2026-12-06; decision-source SHA-256 b85cf904d888a9bb87441c297bfe1b41e58dd74ad0d795328a14f34a3e7dd226.</small></p>

</details>

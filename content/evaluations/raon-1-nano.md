+++
title = "Raon-1 Nano"
description = "Tested configurations, results, and original evidence for Raon-1 Nano."
template = "lab_model.html"
weight = 10

[extra]
kind = "model"
model_id = "raon-1-nano"
vendor = "KRAFTON"
findings_first = true
catalog_artifact = "GGUF · Q8_0"
catalog_profile_id = "raon-1-nano-rtx5070-cuda-batch09-on-2026-12-05"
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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>1</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li><li class="is-other"><strong>1</strong> NOT_EVALUABLE</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:1"></span><span class="is-fail" style="flex-grow:1"></span><span class="is-other" style="flex-grow:1"></span></div>
</div>

1 BUDGET_LIMITED.

<p class="evaluation-card-source"><a href="#raon-1-nano-rtx5070-cuda-batch09-2026-12-05">2026-12-05 event</a> · Q8_0 · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">55 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>50</strong> PASS</li><li class="is-fail"><strong>5</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:50"></span><span class="is-fail" style="flex-grow:5"></span></div>
</div>

4 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#raon-1-nano-rtx5070-cuda-batch09-2026-12-05">2026-12-05 event</a> · Q8_0 · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>55 scored capability checks · 50 PASS · 5 FAIL</span><span class="lab-chart-source">2026-12-05 · Q8_0 · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>0</b> FAIL · 14 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>2</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>2</b> FAIL · 17 scored<small>3 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>1</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">4 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-05 · Q8_0 · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 22 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>182–190.1 tok/s</dd>
<dt>Substantial workload · 2,662 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>146.6–153.6 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 22 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.03893–0.06108 s</dd>
<dt>Substantial workload · 2,662 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.4178–0.4301 s</dd>
</dl></div>
</div>

[View the full measurements](#raon-1-nano-rtx5070-cuda-batch09-2026-12-05-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-05)](#raon-1-nano-localmaxxing-2026-12-05) · Q8_0 · RTX 5070 · llama.cpp (CUDA) b0.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="raon-1-nano-rtx5070-cuda-batch09-2026-12-05">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-05">2026-12-05</time>
<h3><a href="#raon-1-nano-rtx5070-cuda-batch09-2026-12-05">Advanced Long Context + Model/Core</a></h3>
<p class="evaluation-condition">Q8_0 · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Long Context:</strong> 1 PASS, 1 FAIL, 1 NOT_EVALUABLE · 3 recorded</li>
<li class="evaluation-brief-note">1 BUDGET_LIMITED.</li>
<li><strong>Model/Core:</strong> 50 PASS · 5 FAIL · 55 scored. 4 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reasoning 2 FAIL · Reliability 2 FAIL · Tool use 1 FAIL</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/raon-1-nano/events/raon-1-nano-rtx5070-cuda-batch09-2026-12-05/REPORT.md">Original report</a>
<a href="#raon-1-nano-rtx5070-cuda-batch09-2026-12-05-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="raon-1-nano-rtx5070-cuda-batch09-2026-12-05-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Long Context + Model/Core (2026-12-05). Event: raon-1-nano-rtx5070-cuda-batch09-2026-12-05. Configuration: raon-1-nano-rtx5070-cuda-batch09-on-2026-12-05. Original evidence: https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/raon-1-nano/events/raon-1-nano-rtx5070-cuda-batch09-2026-12-05/REPORT.md.</p>
<p><a href="#raon-1-nano-rtx5070-cuda-batch09-2026-12-05" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

Isolated vendor SM120a build at `4d72ff0d45d5795aa4bd9655a77501269b52e1bc` qualifies this ordinary Q8_0 deployment; synthetic CPU architecture checks and native functional qualification do not demonstrate full-weight CPU/GPU numerical parity. Advanced retrieval exhausted its output budget, not a scored retrieval failure. The 10,344-token retention task failed. No MTP execution, speculative throughput claim, maximum-context claim or substitution for Raon-1 Mini.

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
<p class="evaluation-denominator">55 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>50</strong> PASS</li><li class="is-fail"><strong>5</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:50"></span><span class="is-fail" style="flex-grow:5"></span></div>
</div>

4 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 52 PASS, 5 FAIL, 4 NOT_EVALUABLE.

**Negative or limited outcomes:** 5 FAIL; 4 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `Q11` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-cuda` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `hall-fake-package` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `hall-git-timewarp` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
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
| instruction_following | 14 | 0 | 15 | 14 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 4 | 2 | 6 | 6 | COMPLETE |
| reliability | 15 | 2 | 20 | 17 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 2 | 1 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **2.32 GiB** (2,495,610,880 bytes).


<a id="raon-1-nano-rtx5070-cuda-batch09-2026-12-05-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 22 input tokens</span><span class="lab-repeat-value">182–190.1 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:90.978175941089%;--plot-width:4.056539681500%"></b><i style="--plot-x:90.978175941089%;--plot-y:25.000000000000%"></i><i style="--plot-x:93.758962253745%;--plot-y:50.000000000000%"></i><i style="--plot-x:95.034715622589%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 2,662 input tokens</span><span class="lab-repeat-value">146.6–153.6 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:73.309648677607%;--plot-width:3.498897159370%"></b><i style="--plot-x:73.309648677607%;--plot-y:25.000000000000%"></i><i style="--plot-x:76.808545836977%;--plot-y:50.000000000000%"></i><i style="--plot-x:75.232352226299%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 22 input tokens</span><span class="lab-repeat-value">0.03893–0.06108 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:4.866438375757%;--plot-width:2.768963626295%"></b><i style="--plot-x:7.635402002052%;--plot-y:25.000000000000%"></i><i style="--plot-x:5.723774498620%;--plot-y:50.000000000000%"></i><i style="--plot-x:4.866438375757%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 2,662 input tokens</span><span class="lab-repeat-value">0.4178–0.4301 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:52.220886249415%;--plot-width:1.537058251415%"></b><i style="--plot-x:53.757944500830%;--plot-y:25.000000000000%"></i><i style="--plot-x:52.220886249415%;--plot-y:50.000000000000%"></i><i style="--plot-x:52.601343002607%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.2</span><span>0.4</span><span>0.6</span><span>0.8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 22 input tokens</span><span class="lab-repeat-value">596.9–1,225 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:7.461269229726%;--plot-width:7.850534779183%"></b><i style="--plot-x:7.461269229726%;--plot-y:25.000000000000%"></i><i style="--plot-x:9.143807148795%;--plot-y:50.000000000000%"></i><i style="--plot-x:15.311804008909%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 2,662 input tokens</span><span class="lab-repeat-value">6,673–6,851 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:83.406441910014%;--plot-width:2.228945643195%"></b><i style="--plot-x:85.069883855002%;--plot-y:25.000000000000%"></i><i style="--plot-x:83.406441910014%;--plot-y:50.000000000000%"></i><i style="--plot-x:85.635387553208%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2,000</span><span>4,000</span><span>6,000</span><span>8,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 22 input tokens</strong> (Native timing): 181.9563518821779, 187.51792450748968, 190.06943124517838 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 2,662 input tokens</strong> (Native timing): 146.61929735521343, 153.6170916739536, 150.46470445259783 tok/s</li>
<li><strong>Time to first token · Short workload · 22 input tokens</strong> (Recorded TTFT): 0.061083216016413644, 0.04579019598895684, 0.038931507006054744 s</li>
<li><strong>Time to first token · Substantial workload · 2,662 input tokens</strong> (Recorded TTFT): 0.4300635560066439, 0.41776708999532275, 0.42081074402085505 s</li>
<li><strong>Prompt processing · Short workload · 22 input tokens</strong> (Native prefill): 596.9015383780558, 731.5045719035744, 1,224.944320712695 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 2,662 input tokens</strong> (Native prefill): 6,805.590708400124, 6,672.515352801103, 6,850.831004256678 tok/s</li>
</ul></details>


<a id="raon-1-nano-rtx5070-cuda-batch09-2026-12-05-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/raon-1-nano/events/raon-1-nano-rtx5070-cuda-batch09-2026-12-05/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `raon-1-nano-rtx5070-cuda-batch09-on-2026-12-05` |
| Model | raon-1-nano |
| Producer (model catalog) | KRAFTON |
| Tested artifact | raon-1-nano |
| Precision | Q8_0 |
| Artifact SHA-256 | `5b4d73eaace1a96f872af4b7e7650bdc8a13389f7ac3da9eeebe06e146d22421` |
| Campaign | `raon-1-nano-rtx5070-cuda-batch09-2026-12-05` |
| Record date | 2026-12-05 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b0-4d72ff0d45d5795aa4bd9655a77501269b52e1bc |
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

50 PASS / 5 FAIL / 4 BUDGET_LIMITED across 59 capability identities; both separate performance workloads measured. Coverage: `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`.

- `coding`: `DEFERRED`.
- `long-context`: `ADVANCE`.
- `reasoning`: `DEFERRED`.
- `tool-use`: `NOT_ELIGIBLE`.

##### Practical Context: measured prompt geometry

8/8 Practical Context cases passed. Measured 99.154–99.756% of task-specific targets; largest rendered prompt 8,144 tokens. Configured 16,384 is not a useful-context default or maximum.

Occupancy is the full native render against each frozen target. Depths use the controlled span for family A and full render for Multi-Document.

| Unit | Target tokens | Rendered tokens | Occupancy | Marker depths (%) | Outcome |
|---|---:|---:|---:|---|---|
| `context-family-a-v3-3072-seed-314159` | 3,072 | 3,046 | 99.154% | 1.986, 25.058, 49.884, 74.942, 94.969 | PASS |
| `context-family-a-v3-3072-seed-42` | 3,072 | 3,057 | 99.512% | 2.012, 24.967, 50.000, 74.637, 94.789 | PASS |
| `context-family-a-v3-4096-seed-314159` | 4,096 | 4,071 | 99.390% | 1.977, 24.963, 49.926, 74.790, 94.884 | PASS |
| `context-family-a-v3-4096-seed-42` | 4,096 | 4,076 | 99.512% | 2.000, 24.957, 49.864, 74.698, 94.717 | PASS |
| `context-family-a-v3-8192-seed-314159` | 8,192 | 8,129 | 99.231% | 1.999, 24.988, 49.963, 74.963, 94.953 | PASS |
| `context-family-a-v3-8192-seed-42` | 8,192 | 8,132 | 99.268% | 2.011, 24.991, 50.006, 74.923, 94.980 | PASS |
| `context-multidocument-v3-6144-seed-42` | 6,144 | 6,129 | 99.756% | 6.037, 29.825, 43.580, 54.609, 67.531, 81.514, 92.642 | PASS |
| `context-multidocument-v3-8192-seed-42` | 8,192 | 8,144 | 99.414% | 6.054, 29.887, 43.811, 54.862, 67.768, 81.680, 92.780 | PASS |

##### Advanced Long Context: independent result

1 PASS / 1 FAIL / 1 BUDGET_LIMITED over three witness-selected tasks, `long-context-advanced/1`.

- `advanced-lc-retention-01`: FAIL (10,344 native prompt tokens).
- `advanced-lc-retrieval-01`: BUDGET_LIMITED (6,910 native prompt tokens).
- `advanced-lc-synthesis-01`: PASS (6,953 native prompt tokens).


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-05: Raon-1 Nano: Model/Core and Advanced Long Context

HUMAN_ACCEPTED: exact RTX 5070 CUDA deployment

Configuration: Q8_0: llama.cpp / RTX 5070 CUDA, reasoning ON · `raon-1-nano-rtx5070-cuda-batch09-on-2026-12-05`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="raon-1-nano-localmaxxing-2026-12-05">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-05">2026-12-05</time>
<h3><a href="#raon-1-nano-localmaxxing-2026-12-05">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">Q8_0 · RTX 5070 · llama.cpp (CUDA) b0</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>179.96 tok/s native generation on RTX 5070 CUDA (Q8_0); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/raon-1-nano/events/raon-1-nano-localmaxxing-2026-12-05/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="raon-1-nano-localmaxxing-2026-12-05-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-05). Event: raon-1-nano-localmaxxing-2026-12-05. Configuration: raon-1-nano-rtx5070-cuda-batch09-on-2026-12-05. Original evidence: https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/raon-1-nano/events/raon-1-nano-localmaxxing-2026-12-05/REPORT.md.</p>
<p><a href="#raon-1-nano-localmaxxing-2026-12-05" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/KRAFTON/Raon-1-nano-gguf?run=cmxbbtcl2003unx012q2hts3m) (`cmxbbtcl2003unx012q2hts3m`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 179.96 tok/s |
| Native prefill | 4963.67 tok/s |
| Client time to first token | 45.03 ms |
| Prompt / completion | 179 / 1024 tokens |
| Configured context capacity | 16,384 tokens |
| Sampled peak VRAM | 2,310 MiB |

###### Tested deployment

- Accelerator: NVIDIA GeForce RTX 5070 / CUDA; one GPU.
- Runtime: llama.cpp `b0-4d72ff0d45d5795aa4bd9655a77501269b52e1bc`; native SM120a, CUDA 12.8.1; NVIDIA driver 595.112.07.
- Model artifact: KRAFTON/Raon-1-nano-gguf; revision 680b8f82004a5de0a0726c8611739baeb20bea3a; GGUF Q8_0; 3391016320 bytes; SHA-256 5b4d73eaace1a96f872af4b7e7650bdc8a13389f7ac3da9eeebe06e146d22421.
- Native reasoning: ON. FlashAttention off. No MTP or speculative decoding.

###### Measurement scope

LocalMaxxing canonical `code-v1`, greedy, one slot, two warmups and five timed requests. No reported prompt reuse. Decode is the median timed observation (timed-2); prefill and TTFT are from that same observation, not separately selected medians. TTFT ends at the first streamed reasoning or content delta. Native token counts are inclusive.

This is a **dedicated LocalMaxxing benchmark**, not WELP science, context validation, or a deployment recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-05: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: Q8_0: llama.cpp / RTX 5070 CUDA, reasoning ON · `raon-1-nano-rtx5070-cuda-batch09-on-2026-12-05`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Raon-1 Nano: Model/Core and Advanced Long Context (2026-12-05)](#raon-1-nano-rtx5070-cuda-batch09-2026-12-05).
- Performance is deployment-attributed, never model-quality credit. [Raon-1 Nano: Model/Core and Advanced Long Context (2026-12-05)](#raon-1-nano-rtx5070-cuda-batch09-2026-12-05).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Raon-1 Nano: Model/Core and Advanced Long Context (2026-12-05)](#raon-1-nano-rtx5070-cuda-batch09-2026-12-05).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q8_0: llama.cpp / RTX 5070 CUDA, reasoning ON<small>GGUF · Q8_0 · llama.cpp b0 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning ON · 2 events</small></summary>

- Full profile name: Q8_0: llama.cpp / RTX 5070 CUDA, reasoning ON.
- Profile identity: `raon-1-nano-rtx5070-cuda-batch09-on-2026-12-05`.
- Status: current.
- Deployment topology (as recorded): Native reasoning ON; FlashAttention off; FP16 KV; no speculative decoding; one slot; 16,384 configured tokens; NVIDIA 595.112.07; CUDA 12.8.1 native SM120a. Not a serving recommendation. 25/25 reported layer offload; 1,604.81 MiB CUDA weight buffer, 2,022.07 MiB CPU-mapped weights, 108.00 MiB KV and 19.27 MiB recurrent state.
- Artifact (as recorded): KRAFTON/Raon-1-nano-gguf; revision 680b8f82004a5de0a0726c8611739baeb20bea3a; GGUF Q8_0; 3391016320 bytes; SHA-256 5b4d73eaace1a96f872af4b7e7650bdc8a13389f7ac3da9eeebe06e146d22421
- Artifact revision: 680b8f82004a5de0a0726c8611739baeb20bea3a.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b0-4d72ff0d45d5795aa4bd9655a77501269b52e1bc.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.2, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/raon-1-nano/profiles/raon-1-nano-rtx5070-cuda-batch09-on-2026-12-05/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-05)](/evaluations/raon-1-nano#raon-1-nano-localmaxxing-2026-12-05); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)
- [Raon-1 Nano: Model/Core and Advanced Long Context (2026-12-05)](/evaluations/raon-1-nano#raon-1-nano-rtx5070-cuda-batch09-2026-12-05); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/raon-1-nano)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-05 Advanced Long Context + Model/Core</summary>

- Campaign: `raon-1-nano-rtx5070-cuda-batch09-2026-12-05`
- Export disposition: WEBSITE_READY; publication date 2026-12-05
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/raon-1-nano/events/raon-1-nano-rtx5070-cuda-batch09-2026-12-05/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-05
- Historical acceptance basis (including publication scope at the time, not current site status): Accepted exact ordinary Q8_0 Raon-1 Nano Core and Advanced Long Context, preserving budget limits and failures, including Advanced retrieval budget-limited, synthesis PASS and retention FAIL. Both performance workloads measured. No speculative execution, full-checkpoint numerical parity or demonstrated maximum context.
- Review source SHA-256: `891975db68ca4b72aa8a62154f5fc944d30ec946380a2593655be5df56c7a1cd`

| Section | Manifest SHA-256 |
|---|---|
| advanced-long-context | `a89755eba497e8ed38b5fd951cb27af9f9f4ffddb3a4f9200c401397f3f9c752` |
| baseline | `0b096eb0a12e4a68af15aba7b62f0629f9435fc27e88f8cd6273186b6d750dd8` |

- Artifact revision: 680b8f82004a5de0a0726c8611739baeb20bea3a
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-05`, event_id `raon-1-nano-rtx5070-cuda-batch09-2026-12-05`, event_type `welp-recharacterization`, model_id `raon-1-nano`, profile_id `raon-1-nano-rtx5070-cuda-batch09-on-2026-12-05`
- Export source pin: repository-cache WumboLabs/evaluations @ `c68c3dfb781ea9b84b1c553b60314283c6403129` path models/raon-1-nano/events/raon-1-nano-rtx5070-cuda-batch09-2026-12-05/website-publication.json sha256 `69b0387dc8a7484b10dc4a50d5539e754f1aaad14597a3c880fa86e99cb7b203`

<p><small>Historical publication provenance note (as recorded): Owner-dated acceptance 2026-12-05; decision-source SHA-256 891975db68ca4b72aa8a62154f5fc944d30ec946380a2593655be5df56c7a1cd.</small></p>

</details>

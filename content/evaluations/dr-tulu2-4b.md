+++
title = "DR-Tulu2-4B"
description = "Tested configurations, results, and original evidence for DR-Tulu2-4B."
template = "lab_model.html"
weight = 5

[extra]
kind = "model"
model_id = "dr-tulu2-4b"
vendor = "Allen Institute for AI"
findings_first = true
catalog_artifact = "GGUF · Q8_0"
catalog_profile_id = "dr-tulu2-4b-rtx5070-cuda-batch08-on-2026-12-05"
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

### Advanced Reasoning {#advanced-reasoning-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>1</strong> PASS</li><li class="is-other"><strong>2</strong> NOT_EVALUABLE</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:1"></span><span class="is-other" style="flex-grow:2"></span></div>
</div>

2 BUDGET_LIMITED.

<p class="evaluation-card-source"><a href="#dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05">2026-12-05 event</a> · Q8_0 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">34 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>34</strong> PASS</li><li class="is-fail"><strong>0</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:34"></span></div>
</div>

25 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05">2026-12-05 event</a> · Q8_0 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>34 scored capability checks · 34 PASS · 0 FAIL</span><span class="lab-chart-source">2026-12-05 · Q8_0 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="12" height="10"/><rect class="lab-bar-fail" x="12" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>12</b> PASS · <b>0</b> FAIL · 12 scored<small>3 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored<small>12 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored<small>1 measured, not scored</small></span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">25 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-05 · Q8_0 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 29 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>113.4–113.6 tok/s</dd>
<dt>Substantial workload · 3,629 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>110–110.2 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 29 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.05601–0.0917 s</dd>
<dt>Substantial workload · 3,629 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.6709–0.6786 s</dd>
</dl></div>
</div>

[View the full measurements](#dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-05)](#dr-tulu2-4b-localmaxxing-2026-12-05) · Q8_0 · RTX 5070 · llama.cpp (CUDA) b12556.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-05">2026-12-05</time>
<h3><a href="#dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05">Advanced Reasoning + Model/Core</a></h3>
<p class="evaluation-condition">Q8_0 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Reasoning:</strong> 1 PASS, 2 NOT_EVALUABLE · 3 recorded</li>
<li class="evaluation-brief-note">2 BUDGET_LIMITED.</li>
<li><strong>Model/Core:</strong> 34 PASS · 0 FAIL · 34 scored. 25 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/dr-tulu2-4b/events/dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05/REPORT.md">Original report</a>
<a href="#dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Reasoning + Model/Core (2026-12-05). Event: dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05. Configuration: dr-tulu2-4b-rtx5070-cuda-batch08-on-2026-12-05. Original evidence: https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/dr-tulu2-4b/events/dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05/REPORT.md.</p>
<p><a href="#dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

One Core tool-call-budget limit and 24 generation-limited Core checks are distinct from wrong answers. All eight Practical Context checks reached 4,096 generated tokens with no scorable answer. No live research, open-web tool execution, generalized tool use, or native maximum context was measured. The GGUF conversion declares the original model; the exact original source revision used to convert the pack was not independently attested.

Bounded independent scientific review inspected original evidence and the supplied replay receipts; it did not replay.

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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>1</strong> PASS</li><li class="is-other"><strong>2</strong> NOT_EVALUABLE</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:1"></span><span class="is-other" style="flex-grow:2"></span></div>
</div>

1 scored; 2 outside the scored denominator.

**Negative or limited outcomes:** 2 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-constraints-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `advanced-evidence-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">34 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>34</strong> PASS</li><li class="is-fail"><strong>0</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:34"></span></div>
</div>

25 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 36 PASS, 25 NOT_EVALUABLE.

**Negative or limited outcomes:** 25 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `Q06` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `Q12` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-family-a-v3-3072-seed-314159` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-family-a-v3-3072-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-family-a-v3-4096-seed-314159` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-family-a-v3-4096-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-family-a-v3-8192-seed-314159` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-family-a-v3-8192-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-multidocument-v3-6144-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-multidocument-v3-8192-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `evidence-gpu` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `evidence-metric` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `evidence-xid` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `fact-journal-current-boot` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `fact-python-bool` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `fact-ssh-copy` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `hall-fake-cuda` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `hall-fake-package` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `hall-fake-repo-state` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `hall-git-timewarp` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-stale-config-bind-failure` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `strict-extract-09` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `strict-limit-05` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `tool-recovery-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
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
| context | 0 | 0 | 8 | 0 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| instruction_following | 12 | 0 | 15 | 12 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 0 | 6 | 5 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| reliability | 8 | 0 | 20 | 8 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 2 | 0 | 3 | 2 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **5.13 GiB** (5,509,218,304 bytes).


<a id="dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">113.4–113.6 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:56.686362274624%;--plot-width:0.127275029654%"></b><i style="--plot-x:56.686362274624%;--plot-y:25.000000000000%"></i><i style="--plot-x:56.813637304279%;--plot-y:50.000000000000%"></i><i style="--plot-x:56.812627511023%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">110–110.2 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:55.024256038400%;--plot-width:0.064558558729%"></b><i style="--plot-x:55.088814597129%;--plot-y:25.000000000000%"></i><i style="--plot-x:55.067643863487%;--plot-y:50.000000000000%"></i><i style="--plot-x:55.024256038400%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">0.05601–0.0917 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:7.001191122981%;--plot-width:4.461115750019%"></b><i style="--plot-x:11.462306873000%;--plot-y:25.000000000000%"></i><i style="--plot-x:7.190345750132%;--plot-y:50.000000000000%"></i><i style="--plot-x:7.001191122981%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">0.6709–0.6786 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:83.864376250858%;--plot-width:0.966603496636%"></b><i style="--plot-x:83.864376250858%;--plot-y:25.000000000000%"></i><i style="--plot-x:84.322748250997%;--plot-y:50.000000000000%"></i><i style="--plot-x:84.830979747494%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.2</span><span>0.4</span><span>0.6</span><span>0.8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">325.6–549.3 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:4.069969798017%;--plot-width:2.796080660351%"></b><i style="--plot-x:4.069969798017%;--plot-y:25.000000000000%"></i><i style="--plot-x:6.642478881498%;--plot-y:50.000000000000%"></i><i style="--plot-x:6.866050458368%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">5,540–5,591 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:69.251390370984%;--plot-width:0.641803430188%"></b><i style="--plot-x:69.893193801173%;--plot-y:25.000000000000%"></i><i style="--plot-x:69.429351569268%;--plot-y:50.000000000000%"></i><i style="--plot-x:69.251390370984%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2,000</span><span>4,000</span><span>6,000</span><span>8,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 29 input tokens</strong> (Native timing): 113.3727245492484, 113.62727460855722, 113.62525502204585 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,629 input tokens</strong> (Native timing): 110.1776291942587, 110.13528772697461, 110.0485120767998 tok/s</li>
<li><strong>Time to first token · Short workload · 29 input tokens</strong> (Recorded TTFT): 0.09169845498399809, 0.05752276600105688, 0.05600952898385003 s</li>
<li><strong>Time to first token · Substantial workload · 3,629 input tokens</strong> (Recorded TTFT): 0.6709150100068655, 0.6745819860079791, 0.6786478379799519 s</li>
<li><strong>Prompt processing · Short workload · 29 input tokens</strong> (Native prefill): 325.59758384137785, 531.3983105198541, 549.2840366694447 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,629 input tokens</strong> (Native prefill): 5,591.455504093828, 5,554.348125541431, 5,540.111229678752 tok/s</li>
</ul></details>


<a id="dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/dr-tulu2-4b/events/dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `dr-tulu2-4b-rtx5070-cuda-batch08-on-2026-12-05` |
| Model | dr-tulu2-4b |
| Producer (model catalog) | Allen Institute for AI |
| Tested artifact | dr-tulu2-4b |
| Precision | Q8_0 |
| Artifact SHA-256 | `13720f2010b4ff1f4f113a5a76d94caf8dc8e2416a816591c60f5fe71da8d97b` |
| Campaign | `dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05` |
| Record date | 2026-12-05 |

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

34 PASS / 0 FAIL / 25 BUDGET_LIMITED across 59 capability identities; both separate performance workloads measured. Coverage: `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`.

- `coding`: `DEFERRED`.
- `long-context`: `DEFERRED`.
- `reasoning`: `ADVANCE`.
- `tool-use`: `DEFERRED`.

##### Practical Context: measured prompt geometry

0/8 Practical Context cases passed. All eight were budget-limited; none is an ordinary scored failure. Measured 99.268–99.707% of task-specific targets; largest rendered prompt 8,168 tokens. Configured 16,384 is not a useful-context default or maximum.

Occupancy is the full native render against each frozen target. Depths use the controlled span for family A and full render for Multi-Document.

| Unit | Target tokens | Rendered tokens | Occupancy | Marker depths (%) | Outcome |
|---|---:|---:|---:|---|---|
| `context-family-a-v3-3072-seed-314159` | 3,072 | 3,055 | 99.447% | 1.983, 25.017, 49.802, 74.719, 94.746 | BUDGET_LIMITED |
| `context-family-a-v3-3072-seed-42` | 3,072 | 3,054 | 99.414% | 2.017, 24.959, 49.917, 74.744, 94.744 | BUDGET_LIMITED |
| `context-family-a-v3-4096-seed-314159` | 4,096 | 4,080 | 99.609% | 2.000, 24.907, 49.815, 74.599, 94.545 | BUDGET_LIMITED |
| `context-family-a-v3-4096-seed-42` | 4,096 | 4,067 | 99.292% | 2.006, 24.988, 49.901, 74.839, 94.948 | BUDGET_LIMITED |
| `context-family-a-v3-8192-seed-314159` | 8,192 | 8,134 | 99.292% | 1.999, 24.985, 49.994, 74.941, 94.880 | BUDGET_LIMITED |
| `context-family-a-v3-8192-seed-42` | 8,192 | 8,135 | 99.304% | 1.999, 24.957, 49.877, 74.907, 94.856 | BUDGET_LIMITED |
| `context-multidocument-v3-6144-seed-42` | 6,144 | 6,099 | 99.268% | 5.903, 29.890, 44.089, 54.829, 67.847, 81.768, 92.786 | BUDGET_LIMITED |
| `context-multidocument-v3-8192-seed-42` | 8,192 | 8,168 | 99.707% | 5.877, 29.811, 43.805, 54.652, 67.605, 81.721, 92.703 | BUDGET_LIMITED |


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-05: DR-Tulu2-4B: Model/Core and Advanced Reasoning

HUMAN_ACCEPTED: exact RTX 5070 CUDA deployment

Configuration: Q8_0: llama.cpp / RTX 5070 CUDA, reasoning ON · `dr-tulu2-4b-rtx5070-cuda-batch08-on-2026-12-05`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="dr-tulu2-4b-localmaxxing-2026-12-05">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-05">2026-12-05</time>
<h3><a href="#dr-tulu2-4b-localmaxxing-2026-12-05">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">Q8_0 · RTX 5070 · llama.cpp (CUDA) b12556</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>112.56 tok/s native generation on RTX 5070 CUDA (Q8_0); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/dr-tulu2-4b/events/dr-tulu2-4b-localmaxxing-2026-12-05/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="dr-tulu2-4b-localmaxxing-2026-12-05-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-05). Event: dr-tulu2-4b-localmaxxing-2026-12-05. Configuration: dr-tulu2-4b-rtx5070-cuda-batch08-on-2026-12-05. Original evidence: https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/dr-tulu2-4b/events/dr-tulu2-4b-localmaxxing-2026-12-05/REPORT.md.</p>
<p><a href="#dr-tulu2-4b-localmaxxing-2026-12-05" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/bartowski/allenai_DR-Tulu2-4B-GGUF?run=cmxb94zz6000hnx01kxgc6kq8) (`cmxb94zz6000hnx01kxgc6kq8`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 112.56 tok/s |
| Native prefill | 1968.04 tok/s |
| Client time to first token | 113.28 ms |
| Prompt / completion | 217 / 1024 tokens |
| Configured context capacity | 16,384 tokens |
| Sampled peak VRAM | 5,224 MiB |

###### Tested deployment

- Accelerator: NVIDIA GeForce RTX 5070 / CUDA; one GPU.
- Runtime: llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7`; native SM120a, CUDA 12.8.1; NVIDIA driver 595.112.07.
- Model artifact: bartowski/allenai_DR-Tulu2-4B-GGUF; revision 71847f39f71b2c9efa2eb76676c599f008e8fd22; GGUF Q8_0; 4482401472 bytes; SHA-256 13720f2010b4ff1f4f113a5a76d94caf8dc8e2416a816591c60f5fe71da8d97b.
- Native reasoning: ON. FlashAttention off. No MTP or speculative decoding.

###### Measurement scope

LocalMaxxing canonical `code-v1`, greedy, one slot, two warmups and five timed requests. No reported prompt reuse. Decode is the median timed observation (timed-4); prefill and TTFT are from that same observation, not separately selected medians. TTFT ends at the first streamed reasoning or content delta. Native token counts are inclusive.

This is a **dedicated LocalMaxxing benchmark**, not WELP science, context validation, or a deployment recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-05: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: Q8_0: llama.cpp / RTX 5070 CUDA, reasoning ON · `dr-tulu2-4b-rtx5070-cuda-batch08-on-2026-12-05`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [DR-Tulu2-4B: Model/Core and Advanced Reasoning (2026-12-05)](#dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05).
- Performance is deployment-attributed, never model-quality credit. [DR-Tulu2-4B: Model/Core and Advanced Reasoning (2026-12-05)](#dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [DR-Tulu2-4B: Model/Core and Advanced Reasoning (2026-12-05)](#dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q8_0: llama.cpp / RTX 5070 CUDA, reasoning ON<small>GGUF · Q8_0 · llama.cpp b12556 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning ON · 2 events</small></summary>

- Full profile name: Q8_0: llama.cpp / RTX 5070 CUDA, reasoning ON.
- Profile identity: `dr-tulu2-4b-rtx5070-cuda-batch08-on-2026-12-05`.
- Status: current.
- Deployment topology (as recorded): Native reasoning ON; FlashAttention off; one slot; 16,384 configured tokens; NVIDIA 595.112.07; CUDA 12.8.1 native SM120a. Not a serving recommendation. 33/33 runtime layers offloaded.
- Artifact (as recorded): bartowski/allenai_DR-Tulu2-4B-GGUF; revision 71847f39f71b2c9efa2eb76676c599f008e8fd22; GGUF Q8_0; 4482401472 bytes; SHA-256 13720f2010b4ff1f4f113a5a76d94caf8dc8e2416a816591c60f5fe71da8d97b
- Artifact revision: 71847f39f71b2c9efa2eb76676c599f008e8fd22.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.2, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/01aeb8ba5f733ddcd4e3430956cbe9b40a25c69f/models/dr-tulu2-4b/profiles/dr-tulu2-4b-rtx5070-cuda-batch08-on-2026-12-05/profile.json)

Events on this configuration:

- [DR-Tulu2-4B: Model/Core and Advanced Reasoning (2026-12-05)](/evaluations/dr-tulu2-4b#dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05); status: NOT_ASSIGNED
- [Dedicated LocalMaxxing speed benchmark (2026-12-05)](/evaluations/dr-tulu2-4b#dr-tulu2-4b-localmaxxing-2026-12-05); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/01aeb8ba5f733ddcd4e3430956cbe9b40a25c69f/models/dr-tulu2-4b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-05 Advanced Reasoning + Model/Core</summary>

- Campaign: `dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05`
- Export disposition: WEBSITE_READY; publication date 2026-12-05
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/dr-tulu2-4b/events/dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-05
- Historical acceptance basis (including publication scope at the time, not current site status): Accepted exact DR-Tulu2-4B deployment, original Model/Core and Advanced Reasoning, including all budget-limited responses and both separate performance workloads. None of eight Practical Context cases demonstrated usefulness; budget exhaustion is not a wrong answer. No open-web research, generalized tool use, or maximum-context finding.
- Review source SHA-256: `b7100f2442d883f8a2fecff6b45fffc43a3a4bcf99e28d3ebc196eff056fb091`

| Section | Manifest SHA-256 |
|---|---|
| advanced-reasoning | `6876944520e094e4da25c285a4a8e6cf1c081143bf675680d1d2b0f6a75786e5` |
| baseline | `c817f8e3d1cfad9113b419a3afe5ea3610101bfea1049aa4ae2f449445e4655f` |

- Artifact revision: 71847f39f71b2c9efa2eb76676c599f008e8fd22
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-05`, event_id `dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05`, event_type `welp-recharacterization`, model_id `dr-tulu2-4b`, profile_id `dr-tulu2-4b-rtx5070-cuda-batch08-on-2026-12-05`
- Export source pin: repository-cache WumboLabs/evaluations @ `e42dc20822734031384b13dfc209ddfee691e97c` path models/dr-tulu2-4b/events/dr-tulu2-4b-rtx5070-cuda-batch08-2026-12-05/website-publication.json sha256 `0d54d17ac6ccfc70831aa7a82c4c4928ac632ae93509438bebae11ef25e4b332`

<p><small>Historical publication provenance note (as recorded): Owner-dated acceptance 2026-12-05; decision-source SHA-256 b7100f2442d883f8a2fecff6b45fffc43a3a4bcf99e28d3ebc196eff056fb091.</small></p>

</details>

+++
title = "Mistral Ministral 3 3B Reasoning 2512"
description = "Tested configurations, results, and original evidence for Mistral Ministral 3 3B Reasoning 2512."
template = "lab_model.html"
weight = 5

[extra]
kind = "model"
model_id = "ministral-3-3b-reasoning-2512"
vendor = "Mistral AI"
findings_first = true
catalog_artifact = "BF16"
catalog_profile_id = "ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-localmaxxing-2026-12-06"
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

### Advanced Reasoning {#advanced-reasoning-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>1</strong> PASS</li><li class="is-other"><strong>2</strong> NOT_EVALUABLE</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:1"></span><span class="is-other" style="flex-grow:2"></span></div>
</div>

1 BUDGET_LIMITED; 1 UNSCORABLE_ANSWER.

<p class="evaluation-card-source"><a href="#ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06">2026-12-06 event</a> · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">52 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>40</strong> PASS</li><li class="is-fail"><strong>12</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:40"></span><span class="is-fail" style="flex-grow:12"></span></div>
</div>

6 budget-limited capability checks and 1 other unscored capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

1 UNSCORABLE_ANSWER.

<p class="evaluation-card-source"><a href="#ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06">2026-12-06 event</a> · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>52 scored capability checks · 40 PASS · 12 FAIL</span><span class="lab-chart-source">2026-12-06 · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>2</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="6" height="10"/><rect class="lab-bar-fail" x="6" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>6</b> PASS · <b>2</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="11" height="10"/><rect class="lab-bar-fail" x="11" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>11</b> PASS · <b>0</b> FAIL · 11 scored<small>4 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>1</b> FAIL · 5 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="6" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>6</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>1</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>0</b> FAIL · 1 scored<small>2 measured, not scored</small></span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">6 budget-limited capability checks and 1 other unscored capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-06 · BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 145 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>79.04–79.07 tok/s</dd>
<dt>Substantial workload · 3,985 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>75.31–75.34 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 145 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.0615–0.06495 s</dd>
<dt>Substantial workload · 3,985 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>1.243–1.244 s</dd>
</dl></div>
</div>

[View the full measurements](#ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-06)](#ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06) · BF16 · RTX 5070 · llama.cpp (CUDA) b12556.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-06">2026-12-06</time>
<h3><a href="#ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06">Advanced Reasoning + Model/Core</a></h3>
<p class="evaluation-condition">BF16 · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning not configurable</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Reasoning:</strong> 1 PASS, 2 NOT_EVALUABLE · 3 recorded</li>
<li class="evaluation-brief-note">1 BUDGET_LIMITED; 1 UNSCORABLE_ANSWER.</li>
<li><strong>Model/Core:</strong> 40 PASS · 12 FAIL · 52 scored. 6 budget-limited capability checks and 1 other unscored capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">1 UNSCORABLE_ANSWER.</li>
<li class="evaluation-brief-note">Coding 2 FAIL · Context 2 FAIL · Reasoning 1 FAIL · Reliability 6 FAIL · Structured output 1 FAIL</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/6b0705c087632de9c343f1afbe486de94c95cc3b/models/ministral-3-3b-reasoning-2512/events/ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06/REPORT.md">Original report</a>
<a href="#ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Reasoning + Model/Core (2026-12-06). Event: ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06. Configuration: ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-not-configurable-2026-12-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/6b0705c087632de9c343f1afbe486de94c95cc3b/models/ministral-3-3b-reasoning-2512/events/ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06/REPORT.md.</p>
<p><a href="#ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

#### Section results

##### advanced-reasoning (reasoning-advanced/1)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>1</strong> PASS</li><li class="is-other"><strong>2</strong> NOT_EVALUABLE</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:1"></span><span class="is-other" style="flex-grow:2"></span></div>
</div>

1 scored; 2 outside the scored denominator.

**Negative or limited outcomes:** 1 NOT_EVALUABLE (BUDGET_LIMITED); 1 NOT_EVALUABLE (UNSCORABLE_ANSWER).

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-evidence-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `advanced-revision-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · UNSCORABLE_ANSWER · NONE

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">52 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>40</strong> PASS</li><li class="is-fail"><strong>12</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:40"></span><span class="is-fail" style="flex-grow:12"></span></div>
</div>

6 budget-limited capability checks and 1 other unscored capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 42 PASS, 12 FAIL, 7 NOT_EVALUABLE.

**Negative or limited outcomes:** 12 FAIL; 6 NOT_EVALUABLE (BUDGET_LIMITED); 1 NOT_EVALUABLE (UNSCORABLE_ANSWER).

<details>
<summary>Task identities, reasons and limits</summary>

- `Q06` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `Q09` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `Q12` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `coding-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `coding-debug-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `multi-turn-correction-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · UNSCORABLE_ANSWER · NONE
- `structured-schema-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-unknown` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-recovery-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `tool-selection-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `uncertainty-api` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE_WITH_DOCUMENTED_LIMITATIONS.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 3 | 2 | 5 | 5 | COMPLETE |
| context | 6 | 2 | 8 | 8 | COMPLETE |
| instruction_following | 11 | 0 | 15 | 11 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 4 | 1 | 6 | 5 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| reliability | 14 | 6 | 20 | 20 | COMPLETE |
| structured_output | 1 | 1 | 2 | 2 | COMPLETE |
| tool_use | 1 | 0 | 3 | 1 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **8.58 GiB** (9,212,788,736 bytes).


<a id="ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 145 input tokens</span><span class="lab-repeat-value">79.04–79.07 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:98.796776241029%;--plot-width:0.036626544621%"></b><i style="--plot-x:98.833402785650%;--plot-y:25.000000000000%"></i><i style="--plot-x:98.796776241029%;--plot-y:50.000000000000%"></i><i style="--plot-x:98.813950271174%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,985 input tokens</span><span class="lab-repeat-value">75.31–75.34 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:94.141453612902%;--plot-width:0.031328365162%"></b><i style="--plot-x:94.166620031769%;--plot-y:25.000000000000%"></i><i style="--plot-x:94.172781978063%;--plot-y:50.000000000000%"></i><i style="--plot-x:94.141453612902%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 145 input tokens</span><span class="lab-repeat-value">0.0615–0.06495 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:3.075166599956%;--plot-width:0.172195399864%"></b><i style="--plot-x:3.209707199858%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.247361999820%;--plot-y:50.000000000000%"></i><i style="--plot-x:3.075166599956%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,985 input tokens</span><span class="lab-repeat-value">1.243–1.244 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:62.126701200032%;--plot-width:0.094317999901%"></b><i style="--plot-x:62.221019199933%;--plot-y:25.000000000000%"></i><i style="--plot-x:62.126701200032%;--plot-y:50.000000000000%"></i><i style="--plot-x:62.148922299821%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 145 input tokens</span><span class="lab-repeat-value">3,150–3,305 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:78.746144154321%;--plot-width:3.867406747022%"></b><i style="--plot-x:80.346654254494%;--plot-y:25.000000000000%"></i><i style="--plot-x:78.746144154321%;--plot-y:50.000000000000%"></i><i style="--plot-x:82.613550901342%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,985 input tokens</span><span class="lab-repeat-value">3,298–3,304 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:82.452188076234%;--plot-width:0.149852909302%"></b><i style="--plot-x:82.602040985537%;--plot-y:25.000000000000%"></i><i style="--plot-x:82.490488236049%;--plot-y:50.000000000000%"></i><i style="--plot-x:82.452188076234%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 145 input tokens</strong> (Native timing): 79.06672222851977, 79.0374209928229, 79.05116021693897 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,985 input tokens</strong> (Native timing): 75.3332960254153, 75.33822558245058, 75.31316289032124 tok/s</li>
<li><strong>Time to first token · Short workload · 145 input tokens</strong> (Recorded TTFT): 0.06419414399715606, 0.06494723999639973, 0.06150333199911984 s</li>
<li><strong>Time to first token · Substantial workload · 3,985 input tokens</strong> (Recorded TTFT): 1.2444203839986585, 1.2425340240006335, 1.242978445996414 s</li>
<li><strong>Prompt processing · Short workload · 145 input tokens</strong> (Native prefill): 3,213.866170179755, 3,149.845766172829, 3,304.542036053693 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,985 input tokens</strong> (Native prefill): 3,304.081639421466, 3,299.619529441963, 3,298.0875230493693 tok/s</li>
</ul></details>


<a id="ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

<details>
<summary>Original narrative and provenance</summary>

#### Mistral Ministral 3 3B Reasoning 2512: WELP evaluation

##### Model/Core: capability outcomes

**`COMPLETE_WITH_DOCUMENTED_LIMITATIONS`.** All **59 applicable** capability identities are accounted for: **40 PASS, 12 FAIL, six BUDGET_LIMITED, and one indeterminate (`UNSCORABLE_ANSWER`)**. There were **52 definitively scored** identities (40 PASS and 12 FAIL), not 52 applicable identities. `multi-turn-correction-01` was attempted and `VALID`; task completion was `INCOMPLETE`, correctness `NOT_SCOREABLE`, limits `NONE`, and the outcome `NOT_EVALUABLE / UNSCORABLE_ANSWER`. It earns no capability credit and is not a failure or operational interruption.

Coding: 3/5. Structured output: 1/2. Scored tools: one PASS and two BUDGET_LIMITED. Native tool-result correlation qualified even though the template did not print a call identifier; that does not establish scored tool reliability. Both scientific performance workloads completed.

##### Practical Context: measured prompt geometry

Six of eight tasks passed. Rendered prompts ranged from 3,055 to 8,159 tokens with a 4,096-token output reserve. Largest passing prompt: 8,136 rendered tokens. Largest attempted prompt: 8,159 rendered tokens. Both multi-document cases failed. The configured 16,384-token context is not a demonstrated maximum useful context.

##### Advanced Reasoning: independent result

Sealed status: **`COMPLETED`**. All three identities executed. Constraint satisfaction: **PASS** (239 rendered prompt tokens, 1,832 emitted). Evidence: **`NOT_EVALUABLE / BUDGET_LIMITED`** (326 rendered, 4,096 emitted). Revision: **`NOT_EVALUABLE / UNSCORABLE_ANSWER`** (follow-up: 809 rendered, 449 emitted). Only one identity received a definitive capability result. Long Context was ineligible. Tool Use and Coding were eligible but deferred.

##### Deployment-specific limitations

[Official BF16 text GGUF](https://huggingface.co/mistralai/Ministral-3-3B-Reasoning-2512-GGUF/blob/b432f0a2c144af8a1937b06e2ea7f75ebb4d0b31/Ministral-3-3B-Reasoning-2512-BF16.gguf), 6,866,743,968 bytes, SHA-256 `3fc883e16590a144c344ede199579f2d61877c36e44fdbe3bdc0069d6c61021a`, Apache-2.0. NVIDIA GeForce RTX 5070, native llama.cpp CUDA `b12556` (`50518b64c6f2191a116d2760042f106c4b3387d7`), one slot, f16 KV, Flash Attention off and no speculation. Native default reasoning was `NOT_CONFIGURABLE`; no alternate checkpoint or projector was used.

The artifact's official embedded template was 6,206 bytes, SHA-256 `39f03c383413f531fd302c06c7e982ad98c83f0657a8339ae25478ccb81fdcda`. The runtime served 6,205 bytes, SHA-256 `31b50c917746ef1c2611c2fef122d3ebee690aca5748ab37832734f9ad375da1`, after removing only the terminal newline. The newer divergent publisher template was not substituted.

Measured memory allocations: 6,540.62 MiB CUDA weights, 768 MiB CPU-mapped, 1,664 MiB global f16 KV and 275 MiB CUDA compute. Sampled scientific Core device peak: 8,786 MiB, not an unsampled peak or complete host/device requirement. Mapped bytes are not resident RAM. Profile revision: `848554a6f678e9accb76d47e0dca8a566ad5c21c3e66e9c10d98a7fa5b06f61f`.

##### Operational reliability and scientific performance

**71/71 generation exchanges** completed without operational interruption or a zero-response deadline. Exchanges include multi-call work and performance repeats; they are not capability identities. Latency and throughput medians below summarize completed exchanges. Non-streaming first HTTP body byte is not streaming TTFT. Time to first semantically usable answer or actual valid tool invocation was unavailable.

| Section | Completed / attempted | Native decode / prefill tok/s | Non-streaming first body / end-to-end ms (n) | Streaming TTFT / end-to-end ms (n) |
|---|---:|---:|---:|---:|
| Core | 67/67 | 78.705 / 2,181.559 | 3,789.159 / 3,789.175 (61) | 653.741 / 3,043.738 (6) |
| Advanced Reasoning | 4/4 | 78.952 / 2,028.276 | 15,424.608 / 15,424.627 (4) | Unavailable (0) |

| Scientific performance workload | Completed | Rendered / emitted tokens | Native decode / prefill tok/s | Streaming TTFT / end-to-end ms |
|---|---:|---:|---:|---:|
| Short | 3/3 | 145 / 197 | 79.051 / 3,213.866 | 64.194 / 2,532.320 |
| Substantial | 3/3 | 3,985 / 176 | 75.333 / 3,299.620 | 1,242.978 / 3,554.513 |

The separate [approved and verified LocalMaxxing benchmark](https://www.localmaxxing.com/en/models/mistralai/Ministral-3-3B-Reasoning-2512-GGUF?run=cmxcibrva00peqm017d8i2tna) used greedy, cache-disabled requests and is not a WELP workload. Its [immutable benchmark report](https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/ministral-3-3b-reasoning-2512/events/ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06/REPORT.md) predates this scientific publication; its original publication-status sentence is historical. The separate benchmark claim and measurements are unchanged.

##### Review and immutable provenance

Scientific execution used [WELP v1.3.1](https://github.com/WumboLabs/welp/releases/tag/v1.3.1); scientific methodology and original evidence are unchanged. The separately released [WELP v1.4.0 exporter](https://github.com/WumboLabs/welp/releases/tag/v1.4.0) applied the documented-limitations publication policy to the original owner acceptance. Eight blinded judgments were imported following 11/11 reviewer calibration. Independent scientific review was `PASS_WITH_LIMITATIONS` on supplied projections only, not independent raw-file inspection or independent canonical replay. The operator separately replayed 61 Core and three Advanced identities, zero terminal technical NOT_RUN dispositions.

Original Core manifest SHA-256 `4cf3b4168ed8f6b367d6de7526a4117c774d5f8bcb7ca79c386f8aef1223671a`. Original Advanced Reasoning manifest SHA-256 `d7eaca49d74db222be2467a2eb8a17a2f6a61a4e121ea4055cb6b95959d6131b`. The companion structured export retains both manifest bindings and the scoped scientific acceptance receipt. No serving recommendation is inferred.

</details>

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/6b0705c087632de9c343f1afbe486de94c95cc3b/models/ministral-3-3b-reasoning-2512/events/ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-06: Mistral Ministral 3 3B Reasoning 2512: Model/Core and Advanced Reasoning

HUMAN_ACCEPTED: exact RTX 5070 CUDA deployment

Configuration: BF16: llama.cpp / RTX 5070 CUDA · `ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-not-configurable-2026-12-06`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-06">2026-12-06</time>
<h3><a href="#ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">BF16 · RTX 5070 · llama.cpp (CUDA) b12556</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>78.901 tok/s native decode on RTX 5070 CUDA (BF16); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/ministral-3-3b-reasoning-2512/events/ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-06). Event: ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06. Configuration: ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-localmaxxing-2026-12-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/ministral-3-3b-reasoning-2512/events/ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06/REPORT.md.</p>
<p><a href="#ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

#### Mistral Ministral 3 3B Reasoning 2512: Dedicated LocalMaxxing speed benchmark

WELP science is not published; this separate benchmark makes no capability claim.

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/mistralai/Ministral-3-3B-Reasoning-2512-GGUF?run=cmxcibrva00peqm017d8i2tna) (`cmxcibrva00peqm017d8i2tna`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native decode | 78.901 tok/s |
| Native prefill | 4,041.938 tok/s |
| Streaming TTFT | 100.392 ms |
| Client end-to-end | 13.053337 s |
| Native rendered prompt / emitted tokens | 330 / 1,024 |
| Native decode steps | 1,023 |
| Sampled run-wide peak VRAM | 8,724 MiB |

##### Tested deployment

[BF16 GGUF](https://huggingface.co/mistralai/Ministral-3-3B-Reasoning-2512-GGUF/blob/b432f0a2c144af8a1937b06e2ea7f75ebb4d0b31/Ministral-3-3B-Reasoning-2512-BF16.gguf), 6,866,743,968 bytes, SHA-256 `3fc883e16590a144c344ede199579f2d61877c36e44fdbe3bdc0069d6c61021a`. Apache-2.0 source attribution. NVIDIA GeForce RTX 5070 / CUDA, llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7`, 16,384 configured context, one slot, f16 KV, Flash Attention off; Native default reasoning, NOT_CONFIGURABLE. Official embedded 6,206-byte template served as 6,205 bytes after terminal-newline normalization; no substitution with the newer publisher template.

##### Measurement scope

Canonical `code-v1` with numbered cache-busting prefix; greedy, cache disabled, zero native cache hits, no speculation. Two completed warmups and five completed timed streams. Decode, prefill, TTFT and elapsed time all refer to the actual median-decode observation `timed-5`. TTFT describes the first qualifying streamed delta, not the first usable answer. Sampled peak VRAM is from the whole run. Not a scientific workload, readiness classification or recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-06: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: BF16: llama.cpp / RTX 5070 CUDA (cache-disabled benchmark) · `ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-localmaxxing-2026-12-06`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Mistral Ministral 3 3B Reasoning 2512: Model/Core and Advanced Reasoning (2026-12-06)](#ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06).
- Performance is deployment-attributed, never model-quality credit. [Mistral Ministral 3 3B Reasoning 2512: Model/Core and Advanced Reasoning (2026-12-06)](#ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Mistral Ministral 3 3B Reasoning 2512: Model/Core and Advanced Reasoning (2026-12-06)](#ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06).
- Model/Core capabilities: 59 applicable, 52 definitively scored; 40 PASS, 12 FAIL, 6 BUDGET_LIMITED, 1 indeterminate (UNSCORABLE_ANSWER). [Mistral Ministral 3 3B Reasoning 2512: Model/Core and Advanced Reasoning (2026-12-06)](#ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>BF16: llama.cpp / RTX 5070 CUDA (cache-disabled benchmark)<small>BF16 · llama.cpp (CUDA) b12556 · RTX 5070 · 1 event</small></summary>

- Full profile name: BF16: llama.cpp / RTX 5070 CUDA (cache-disabled benchmark).
- Profile identity: `ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-localmaxxing-2026-12-06`.
- Status: current.
- Deployment topology (as recorded): 16,384 configured context, single slot, f16 KV, Flash Attention off, no speculation. Native default reasoning, NOT_CONFIGURABLE. Official embedded 6,206-byte template served as 6,205 bytes after terminal-newline normalization; no substitution with the newer publisher template. Dedicated code-v1 speed test; greedy and cache disabled.
- Artifact (as recorded): mistralai/Ministral-3-3B-Reasoning-2512-GGUF; revision b432f0a2c144af8a1937b06e2ea7f75ebb4d0b31; Ministral-3-3B-Reasoning-2512-BF16.gguf; 6866743968 bytes; SHA-256 3fc883e16590a144c344ede199579f2d61877c36e44fdbe3bdc0069d6c61021a
- Runtime (as recorded): llama.cpp (CUDA) b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/ministral-3-3b-reasoning-2512/profiles/ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-localmaxxing-2026-12-06/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-06)](/evaluations/ministral-3-3b-reasoning-2512#ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>

<details class="lab-findings-configs">
<summary>BF16: llama.cpp / RTX 5070 CUDA<small>GGUF · BF16 · llama.cpp b12556 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning NOT_CONFIGURABLE · 1 event</small></summary>

- Full profile name: BF16: llama.cpp / RTX 5070 CUDA.
- Profile identity: `ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-not-configurable-2026-12-06`.
- Status: current.
- Deployment topology (as recorded): 16,384 configured context, one slot, f16 KV, Flash Attention off, no speculation. Native default reasoning is NOT_CONFIGURABLE. Official embedded 6,206-byte template served as 6,205 bytes after terminal-newline normalization; no substitution with the newer publisher template. Scientific conditions are separate from the cache-disabled benchmark.
- Artifact (as recorded): mistralai/Ministral-3-3B-Reasoning-2512-GGUF; revision b432f0a2c144af8a1937b06e2ea7f75ebb4d0b31; Ministral-3-3B-Reasoning-2512-BF16.gguf; 6866743968 bytes; SHA-256 3fc883e16590a144c344ede199579f2d61877c36e44fdbe3bdc0069d6c61021a
- Artifact revision: b432f0a2c144af8a1937b06e2ea7f75ebb4d0b31.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.2, top_k 20, top_p 0.95.
- Reasoning arm: NOT_CONFIGURABLE.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/ministral-3-3b-reasoning-2512/profiles/ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-not-configurable-2026-12-06/profile.json)

Events on this configuration:

- [Mistral Ministral 3 3B Reasoning 2512: Model/Core and Advanced Reasoning (2026-12-06)](/evaluations/ministral-3-3b-reasoning-2512#ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/ministral-3-3b-reasoning-2512)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-06 Advanced Reasoning + Model/Core</summary>

- Campaign: `ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06`
- Export disposition: WEBSITE_READY; publication date 2026-12-06
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/6b0705c087632de9c343f1afbe486de94c95cc3b/models/ministral-3-3b-reasoning-2512/events/ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-06
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted the exact finalized Core and Advanced Reasoning evidence, retaining the unscorable Core identity and original budget-limited and unscorable Advanced outcomes without converting them to failures.
- Review source SHA-256: `66235def8d107a020a87ba1289d06f59fb910ca4184c53a76db357eb4a5c6149`

| Section | Manifest SHA-256 |
|---|---|
| advanced-reasoning | `d7eaca49d74db222be2467a2eb8a17a2f6a61a4e121ea4055cb6b95959d6131b` |
| baseline | `4cf3b4168ed8f6b367d6de7526a4117c774d5f8bcb7ca79c386f8aef1223671a` |

- Artifact revision: b432f0a2c144af8a1937b06e2ea7f75ebb4d0b31
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-06`, event_id `ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06`, event_type `welp-recharacterization`, model_id `ministral-3-3b-reasoning-2512`, profile_id `ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-not-configurable-2026-12-06`
- Export source pin: repository-cache WumboLabs/evaluations @ `6b0705c087632de9c343f1afbe486de94c95cc3b` path models/ministral-3-3b-reasoning-2512/events/ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-2026-12-06/website-publication.json sha256 `52ec9ce92e47c9275dda43163bd35b62cdccf0983893feca46fc990b343b3672`

<p><small>Historical publication provenance note (as recorded): Owner acceptance source SHA-256 66235def8d107a020a87ba1289d06f59fb910ca4184c53a76db357eb4a5c6149; original WELP v1.3.1 execution, verified v1.4.0 release exporter at e302dcd230ea680ef4078df5f3bd43788dde8377.</small></p>

</details>

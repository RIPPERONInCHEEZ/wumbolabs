+++
title = "LFM3-1.7B"
description = "Tested configurations, results, and original evidence for LFM3-1.7B."
template = "lab_model.html"
weight = 18

[extra]
kind = "model"
model_id = "lfm3-1.7b"
vendor = "Liquid AI"
findings_first = true
catalog_artifact = "GGUF · Q8_0"
catalog_profile_id = "lfm3-1.7b-r9700-hipnofa-batch05-on-2026-11-28"
profile_count = 1
event_count = 2
latest_evidence_date = 2026-12-04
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
<p class="evaluation-denominator">55 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>49</strong> PASS</li><li class="is-fail"><strong>6</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:49"></span><span class="is-fail" style="flex-grow:6"></span></div>
</div>

4 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05">2026-11-28 event</a> · Q8_0 · AI PRO R9700 · llama.cpp b12556 (HIP) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05">2026-11-28 event</a> · Q8_0 · AI PRO R9700 · llama.cpp b12556 (HIP) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>55 scored capability checks · 49 PASS · 6 FAIL</span><span class="lab-chart-source">2026-11-28 · Q8_0 · AI PRO R9700 · llama.cpp b12556 (HIP) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored<small>3 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="5" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>5</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">4 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-11-28 · Q8_0 · AI PRO R9700 · llama.cpp b12556 (HIP) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 28 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>181–181.4 tok/s</dd>
<dt>Substantial workload · 3,868 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>170.2–170.5 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 28 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.1062–0.119 s</dd>
<dt>Substantial workload · 3,868 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.6866–0.6962 s</dd>
</dl></div>
</div>

[View the full measurements](#lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-04)](#lfm3-1-7b-localmaxxing-2026-12-04) · Q8_0 · AI PRO R9700 · llama.cpp (HIP-noFA) b12556.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-28">2026-11-28</time>
<h3><a href="#lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q8_0 · AI PRO R9700 · llama.cpp b12556 (HIP) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 49 PASS · 6 FAIL · 55 scored. 4 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Instruction following 1 FAIL · Reliability 5 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/2798b731bdc686f0e47b7c36b477aa89aa7f90ae/models/lfm3-1.7b/events/lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05/REPORT.md">Original report</a>
<a href="#lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-11-28). Event: lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05. Configuration: lfm3-1.7b-r9700-hipnofa-batch05-on-2026-11-28. Original evidence: https://github.com/WumboLabs/evaluations/blob/2798b731bdc686f0e47b7c36b477aa89aa7f90ae/models/lfm3-1.7b/events/lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05/REPORT.md.</p>
<p><a href="#lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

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
<p class="evaluation-denominator">55 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>49</strong> PASS</li><li class="is-fail"><strong>6</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:49"></span><span class="is-fail" style="flex-grow:6"></span></div>
</div>

4 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 51 PASS, 6 FAIL, 4 NOT_EVALUABLE.

**Negative or limited outcomes:** 6 FAIL; 4 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `context-family-a-v3-4096-seed-314159` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-multidocument-v3-6144-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-multidocument-v3-8192-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `instruction-conflict-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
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
| context | 5 | 0 | 8 | 5 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| instruction_following | 14 | 1 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 0 | 6 | 5 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| reliability | 15 | 5 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **2.82 GiB** (3,032,481,792 bytes).


<a id="lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-11-28 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">181–181.4 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:90.483444819905%;--plot-width:0.191838746436%"></b><i style="--plot-x:90.675283566341%;--plot-y:25.000000000000%"></i><i style="--plot-x:90.667211768934%;--plot-y:50.000000000000%"></i><i style="--plot-x:90.483444819905%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,868 input tokens</span><span class="lab-repeat-value">170.2–170.5 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:85.113099834571%;--plot-width:0.146850001575%"></b><i style="--plot-x:85.244356823578%;--plot-y:25.000000000000%"></i><i style="--plot-x:85.259949836146%;--plot-y:50.000000000000%"></i><i style="--plot-x:85.113099834571%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-11-28 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">0.1062–0.119 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:13.275475374940%;--plot-width:1.600074875000%"></b><i style="--plot-x:14.875550249940%;--plot-y:25.000000000000%"></i><i style="--plot-x:13.643301625052%;--plot-y:50.000000000000%"></i><i style="--plot-x:13.275475374940%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,868 input tokens</span><span class="lab-repeat-value">0.6866–0.6962 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:85.829302249977%;--plot-width:1.197782125018%"></b><i style="--plot-x:87.027084374995%;--plot-y:25.000000000000%"></i><i style="--plot-x:86.083334250020%;--plot-y:50.000000000000%"></i><i style="--plot-x:85.829302249977%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.2</span><span>0.4</span><span>0.6</span><span>0.8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-11-28 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">238.8–267.1 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:2.984667337506%;--plot-width:0.354676815302%"></b><i style="--plot-x:2.984667337506%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.264803552106%;--plot-y:50.000000000000%"></i><i style="--plot-x:3.339344152808%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,868 input tokens</span><span class="lab-repeat-value">5,582–5,663 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:69.776671356929%;--plot-width:1.005149353524%"></b><i style="--plot-x:69.776671356929%;--plot-y:25.000000000000%"></i><i style="--plot-x:70.556440044537%;--plot-y:50.000000000000%"></i><i style="--plot-x:70.781820710453%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2,000</span><span>4,000</span><span>6,000</span><span>8,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 28 input tokens</strong> (Native timing): 181.35056713268267, 181.33442353786756, 180.96688963981006 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,868 input tokens</strong> (Native timing): 170.48871364715657, 170.51989967229176, 170.22619966914218 tok/s</li>
<li><strong>Time to first token · Short workload · 28 input tokens</strong> (Recorded TTFT): 0.11900440199951845, 0.10914641300041694, 0.10620380299951648 s</li>
<li><strong>Time to first token · Substantial workload · 3,868 input tokens</strong> (Recorded TTFT): 0.6962166749999597, 0.6886666740001601, 0.6866344179998123 s</li>
<li><strong>Prompt processing · Short workload · 28 input tokens</strong> (Native prefill): 238.7733870004946, 261.1842841685012, 267.14753222467107 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,868 input tokens</strong> (Native prefill): 5,582.133708554317, 5,644.51520356299, 5,662.545656836265 tok/s</li>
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


<a id="lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/2798b731bdc686f0e47b7c36b477aa89aa7f90ae/models/lfm3-1.7b/events/lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `lfm3-1.7b-r9700-hipnofa-batch05-on-2026-11-28` |
| Model | lfm3-1.7b |
| Producer (model catalog) | Liquid AI |
| Tested artifact | lfm3-1.7b |
| Precision | Q8_0 |
| Artifact SHA-256 | `8f6b24182258205e9e01e21f1f24a1f208c1e8115578825d202ce39976af20b6` |
| Campaign | `lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05` |
| Record date | 2026-11-28 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7 |
| Runtime backend | `HIP` |
| Hardware | AMD Radeon AI PRO R9700 |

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
<summary>Event identity and recorded status</summary>

#### 2026-11-28: LFM3-1.7B: Model/Core and Advanced Coding

HUMAN_ACCEPTED Model/Core and Advanced Coding; model-specific qualified HIP-noFA candidate

Configuration: Q8_0: llama.cpp / AMD Radeon AI PRO R9700 HIP-noFA, native reasoning ON · `lfm3-1.7b-r9700-hipnofa-batch05-on-2026-11-28`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="lfm3-1-7b-localmaxxing-2026-12-04">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-04">2026-12-04</time>
<h3><a href="#lfm3-1-7b-localmaxxing-2026-12-04">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">Q8_0 · AI PRO R9700 · llama.cpp (HIP-noFA) b12556</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>184.84 tok/s native generation on AMD Radeon AI PRO R9700 / HIP-noFA (Q8_0); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/lfm3-1.7b/events/lfm3-1-7b-localmaxxing-2026-12-04/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="lfm3-1-7b-localmaxxing-2026-12-04-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-04). Event: lfm3-1-7b-localmaxxing-2026-12-04. Configuration: lfm3-1.7b-r9700-hipnofa-batch05-on-2026-11-28. Original evidence: https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/lfm3-1.7b/events/lfm3-1-7b-localmaxxing-2026-12-04/REPORT.md.</p>
<p><a href="#lfm3-1-7b-localmaxxing-2026-12-04" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/LiquidAI/LFM3-1.7B-GGUF?run=cmx99xarf01fqmf0186x2zlsi) (`cmx99xarf01fqmf0186x2zlsi`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 184.84 tok/s |
| Native prefill | 1329.80 tok/s |
| Client time to first token | 162.84 ms |
| Prompt / completion | 215 / 1024 tokens |
| Configured context capacity | 16,384 tokens |

###### Tested deployment

- Accelerator: AMD Radeon AI PRO R9700; one benchmark GPU.
- Runtime: llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7`; native backend: HIP (LocalMaxxing enumeration: `rocm`). b12556 Release, GGML_HIP=ON, GGML_CUDA_FA=OFF, ROCm 7.1.1 (service backend: rocm; native backend: HIP).
- Model artifact: LiquidAI/LFM3-1.7B-GGUF; revision cd0c74c575b5c416f3011b5b4c298077f26ca8c2; GGUF Q8_0; sha256 8f6b24182258205e9e01e21f1f24a1f208c1e8115578825d202ce39976af20b6.
- Native reasoning: on (FlashAttention off; model-specific HIP candidate only).

###### Measurement scope

LocalMaxxing canonical `code-v1`, temperature 0, one slot, two warmups and five timed requests. No prompt reuse was recorded; each request used a fresh nonce. Decode is the median timed observation; prefill and TTFT come from that same observation. Completion counts include native reasoning, with no separately measured reasoning-token breakdown. TTFT ends at the first streamed reasoning or content delta.

This is a **dedicated LocalMaxxing benchmark**, not a WELP performance observation, scientific score, context validation, or serving recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-04: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: Q8_0: llama.cpp / AMD Radeon AI PRO R9700 HIP-noFA, native reasoning ON · `lfm3-1.7b-r9700-hipnofa-batch05-on-2026-11-28`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [LFM3-1.7B: Model/Core and Advanced Coding (2026-11-28)](#lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05).
- Performance is deployment-attributed, never model-quality credit. [LFM3-1.7B: Model/Core and Advanced Coding (2026-11-28)](#lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [LFM3-1.7B: Model/Core and Advanced Coding (2026-11-28)](#lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q8_0: llama.cpp / AMD Radeon AI PRO R9700 HIP-noFA, native reasoning ON<small>GGUF · Q8_0 · llama.cpp b12556 (HIP) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 2 events</small></summary>

- Full profile name: Q8_0: llama.cpp / AMD Radeon AI PRO R9700 HIP-noFA, native reasoning ON.
- Profile identity: `lfm3-1.7b-r9700-hipnofa-batch05-on-2026-11-28`.
- Status: current.
- Deployment topology (as recorded): Native reasoning ON, FlashAttention off, all transformer layers GPU-resident, one slot, 16384 tokens configured; actual kernel 7.3.6-200.fc44.x86_64. Bounded model-specific candidate, not a serving recommendation.
- Artifact (as recorded): LiquidAI/LFM3-1.7B-GGUF; revision cd0c74c575b5c416f3011b5b4c298077f26ca8c2; GGUF Q8_0; sha256 8f6b24182258205e9e01e21f1f24a1f208c1e8115578825d202ce39976af20b6
- Artifact revision: cd0c74c575b5c416f3011b5b4c298077f26ca8c2.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.1, seed 42, temperature 0.1, top_k 50, top_p 1.0.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/lfm3-1.7b/profiles/lfm3-1.7b-r9700-hipnofa-batch05-on-2026-11-28/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-04)](/evaluations/lfm3-1-7b#lfm3-1-7b-localmaxxing-2026-12-04); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)
- [LFM3-1.7B: Model/Core and Advanced Coding (2026-11-28)](/evaluations/lfm3-1-7b#lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models/lfm3-1.7b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-28 Model/Core + Advanced Coding</summary>

- Campaign: `lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05`
- Export disposition: WEBSITE_READY; publication date 2026-11-28
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/2798b731bdc686f0e47b7c36b477aa89aa7f90ae/models/lfm3-1.7b/events/lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-30
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted the finalized Model/Core and Advanced Coding sections, including original FAIL and budget-limited results, SCI-02 strict-extraction ambiguity, SCI-03 limits of lexical scoring, and bounded practical-context/3 findings. The original profile carries the inherited kernel label 7.3.4-200.fc44.x86_64; retained execution preflight identifies 7.3.6-200.fc44.x86_64, with guarded serving witnesses bound in the execution-attribution reconciliation (SHA-256 b623a6d280858fb0df7602a2da26ad5f0f3797379fc9140ecfffd4732e8f25a3). The b12556 R9700 HIP-noFA runtime was a model-specific qualified candidate only; the separate large-N MUL_MAT numerical failure remains and no HIP promotion or general correctness is asserted.
- Review source SHA-256: `90d6c68dc15060d9b7511243431561c302a7c30cc46699192a1672c08525a9e3`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `6b4c55d81cf47ccb3a954a81ff1609416fa4d6f558195f8c52902741b5911467` |
| coding | `190b2c5cc51b452abd8fb0a20e704099b117b2e0b0841860c9a4af30e85a5b91` |

- Artifact revision: cd0c74c575b5c416f3011b5b4c298077f26ca8c2
- Artifact format: GGUF
- Runtime backend: HIP
- Export identity: event_date `2026-11-28`, event_id `lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05`, event_type `welp-recharacterization`, model_id `lfm3-1.7b`, profile_id `lfm3-1.7b-r9700-hipnofa-batch05-on-2026-11-28`
- Export source pin: repository-cache WumboLabs/evaluations @ `2798b731bdc686f0e47b7c36b477aa89aa7f90ae` path models/lfm3-1.7b/events/lfm3-17b-r9700-hipnofa-on-2026-11-28-batch05/website-publication.json sha256 `c33784190692e4bee33b037e4d2f37d3630d12612b1e578dc3c46b3c662db4b0`

<p><small>Historical publication provenance note (as recorded): Direct owner scientific acceptance (2026-11-30 UTC), decision-source SHA-256 90d6c68dc15060d9b7511243431561c302a7c30cc46699192a1672c08525a9e3. Execution attribution SHA-256 b623a6d280858fb0df7602a2da26ad5f0f3797379fc9140ecfffd4732e8f25a3. Website publication DEFERRED_BY_OWNER.</small></p>

</details>

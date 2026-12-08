+++
title = "GLM-4.7-Flash"
description = "Tested configurations, results, and original evidence for GLM-4.7-Flash."
template = "lab_model.html"
weight = 17

[extra]
kind = "model"
model_id = "glm-4.7-flash"
vendor = "Z.ai"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "glm-4.7-flash-r9700-vulkan-batch06-on-2026-12-03"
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
<p class="evaluation-denominator">57 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>47</strong> PASS</li><li class="is-fail"><strong>10</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:47"></span><span class="is-fail" style="flex-grow:10"></span></div>
</div>

2 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#glm-47-flash-r9700-vulkan-batch06-2026-12-03">2026-12-03 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

<p class="evaluation-card-source"><a href="#glm-47-flash-r9700-vulkan-batch06-2026-12-03">2026-12-03 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>57 scored capability checks · 47 PASS · 10 FAIL</span><span class="lab-chart-source">2026-12-03 · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>1</b> FAIL · 6 scored<small>2 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>2</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="16" height="10"/><rect class="lab-bar-fail" x="16" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>16</b> PASS · <b>4</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>1</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>1</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">2 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-03 · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 22 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>109.1–112.5 tok/s</dd>
<dt>Substantial workload · 3,562 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>98.76–100.9 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 22 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.04987–0.05473 s</dd>
<dt>Substantial workload · 3,562 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>2.08–2.171 s</dd>
</dl></div>
</div>

[View the full measurements](#glm-47-flash-r9700-vulkan-batch06-2026-12-03-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-04)](#glm-4-7-flash-localmaxxing-2026-12-04) · Q4_K_M · AI PRO R9700 · llama.cpp (Vulkan) b12556.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="glm-47-flash-r9700-vulkan-batch06-2026-12-03">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-03">2026-12-03</time>
<h3><a href="#glm-47-flash-r9700-vulkan-batch06-2026-12-03">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 47 PASS · 10 FAIL · 57 scored. 2 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Context 1 FAIL · Instruction following 1 FAIL · Reasoning 2 FAIL · Reliability 4 FAIL · Structured output 1 FAIL · Tool use 1 FAIL</li>
<li><strong>Advanced Coding:</strong> 2 PASS, 1 FAIL · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/ad87adbd181ef3566004ad8d095f73c325142aa9/models/glm-4.7-flash/events/glm-47-flash-r9700-vulkan-batch06-2026-12-03/REPORT.md">Original report</a>
<a href="#glm-47-flash-r9700-vulkan-batch06-2026-12-03-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="glm-47-flash-r9700-vulkan-batch06-2026-12-03-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-12-03). Event: glm-47-flash-r9700-vulkan-batch06-2026-12-03. Configuration: glm-4.7-flash-r9700-vulkan-batch06-on-2026-12-03. Original evidence: https://github.com/WumboLabs/evaluations/blob/ad87adbd181ef3566004ad8d095f73c325142aa9/models/glm-4.7-flash/events/glm-47-flash-r9700-vulkan-batch06-2026-12-03/REPORT.md.</p>
<p><a href="#glm-47-flash-r9700-vulkan-batch06-2026-12-03" data-citation-permalink>Permanent event link</a></p>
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
<p class="evaluation-denominator">57 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>47</strong> PASS</li><li class="is-fail"><strong>10</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:47"></span><span class="is-fail" style="flex-grow:10"></span></div>
</div>

2 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 49 PASS, 10 FAIL, 2 NOT_EVALUABLE.

**Negative or limited outcomes:** 10 FAIL; 2 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `context-family-a-v3-8192-seed-314159` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-8192-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `multi-turn-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-schema-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-selection-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE_WITH_DOCUMENTED_LIMITATIONS.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 5 | 1 | 8 | 6 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| instruction_following | 14 | 1 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 4 | 2 | 6 | 6 | COMPLETE |
| reliability | 16 | 4 | 20 | 20 | COMPLETE |
| structured_output | 1 | 1 | 2 | 2 | COMPLETE |
| tool_use | 2 | 1 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **17.86 GiB** (19,179,503,616 bytes).


<a id="glm-47-flash-r9700-vulkan-batch06-2026-12-03-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 22 input tokens</span><span class="lab-repeat-value">109.1–112.5 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:54.525348323260%;--plot-width:1.727804929666%"></b><i style="--plot-x:54.525348323260%;--plot-y:25.000000000000%"></i><i style="--plot-x:55.662435161960%;--plot-y:50.000000000000%"></i><i style="--plot-x:56.253153252926%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,562 input tokens</span><span class="lab-repeat-value">98.76–100.9 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:49.380383535292%;--plot-width:1.077909394843%"></b><i style="--plot-x:49.380436544529%;--plot-y:25.000000000000%"></i><i style="--plot-x:50.458292930135%;--plot-y:50.000000000000%"></i><i style="--plot-x:49.380383535292%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 22 input tokens</span><span class="lab-repeat-value">0.04987–0.05473 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:1.246678149982%;--plot-width:0.121582649990%"></b><i style="--plot-x:1.368260799973%;--plot-y:25.000000000000%"></i><i style="--plot-x:1.276713024890%;--plot-y:50.000000000000%"></i><i style="--plot-x:1.246678149982%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,562 input tokens</span><span class="lab-repeat-value">2.08–2.171 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:51.994477975131%;--plot-width:2.281117874918%"></b><i style="--plot-x:54.275595850049%;--plot-y:25.000000000000%"></i><i style="--plot-x:52.002534200074%;--plot-y:50.000000000000%"></i><i style="--plot-x:51.994477975131%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 22 input tokens</span><span class="lab-repeat-value">414.8–455.3 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:20.738673856074%;--plot-width:2.023871410352%"></b><i style="--plot-x:20.738673856074%;--plot-y:25.000000000000%"></i><i style="--plot-x:22.295640188905%;--plot-y:50.000000000000%"></i><i style="--plot-x:22.762545266425%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,562 input tokens</span><span class="lab-repeat-value">1,643–1,716 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:82.128914265898%;--plot-width:3.650777861587%"></b><i style="--plot-x:82.128914265898%;--plot-y:25.000000000000%"></i><i style="--plot-x:85.756149187772%;--plot-y:50.000000000000%"></i><i style="--plot-x:85.779692127486%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 22 input tokens</strong> (Native timing): 109.05069664652068, 111.32487032392058, 112.50630650585298 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,562 input tokens</strong> (Native timing): 98.76087308905763, 100.91658586027002, 98.76076707058388 tok/s</li>
<li><strong>Time to first token · Short workload · 22 input tokens</strong> (Recorded TTFT): 0.05473043199890526, 0.05106852099561365, 0.04986712599929888 s</li>
<li><strong>Time to first token · Substantial workload · 3,562 input tokens</strong> (Recorded TTFT): 2.1710238340019714, 2.0801013680029428, 2.079779119005252 s</li>
<li><strong>Prompt processing · Short workload · 22 input tokens</strong> (Native prefill): 414.77347712147207, 445.91280377809755, 455.2509053285049 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,562 input tokens</strong> (Native prefill): 1,642.5782853179694, 1,715.1229837554454, 1,715.5938425497136 tok/s</li>
</ul></details>


##### coding (coding-advanced/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

**Negative or limited outcomes:** 1 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-repair-supplied-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


<a id="glm-47-flash-r9700-vulkan-batch06-2026-12-03-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/ad87adbd181ef3566004ad8d095f73c325142aa9/models/glm-4.7-flash/events/glm-47-flash-r9700-vulkan-batch06-2026-12-03/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `glm-4.7-flash-r9700-vulkan-batch06-on-2026-12-03` |
| Model | glm-4.7-flash |
| Producer (model catalog) | Z.ai |
| Tested artifact | glm-4.7-flash |
| Precision | Q4_K_M |
| Artifact SHA-256 | `29837ed2c0fc5f51981adf8ac8083fcf80743c598381f13e9f06cbad0498b174` |
| Campaign | `glm-47-flash-r9700-vulkan-batch06-2026-12-03` |
| Record date | 2026-12-03 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7 |
| Runtime backend | `Vulkan` |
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

#### 2026-12-03: GLM-4.7-Flash: Model/Core and Advanced Coding

Historical event note, not current publication status: HUMAN_ACCEPTED: exact R9700 Vulkan deployment; website DEFERRED_BY_OWNER

Configuration: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, native reasoning ON · `glm-4.7-flash-r9700-vulkan-batch06-on-2026-12-03`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="glm-4-7-flash-localmaxxing-2026-12-04">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-04">2026-12-04</time>
<h3><a href="#glm-4-7-flash-localmaxxing-2026-12-04">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">Q4_K_M · AI PRO R9700 · llama.cpp (Vulkan) b12556</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>113.66 tok/s native generation on AMD Radeon AI PRO R9700 / Vulkan (Q4_K_M); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/glm-4.7-flash/events/glm-4-7-flash-localmaxxing-2026-12-04/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="glm-4-7-flash-localmaxxing-2026-12-04-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-04). Event: glm-4-7-flash-localmaxxing-2026-12-04. Configuration: glm-4.7-flash-r9700-vulkan-batch06-on-2026-12-03. Original evidence: https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/glm-4.7-flash/events/glm-4-7-flash-localmaxxing-2026-12-04/REPORT.md.</p>
<p><a href="#glm-4-7-flash-localmaxxing-2026-12-04" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/unsloth/GLM-4.7-Flash-GGUF?run=cmx99ihyl01f5mf0193npy7j0) (`cmx99ihyl01f5mf0193npy7j0`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 113.66 tok/s |
| Native prefill | 1498.76 tok/s |
| Client time to first token | 137.85 ms |
| Prompt / completion | 205 / 1024 tokens |
| Configured context capacity | 16,384 tokens |

###### Tested deployment

- Accelerator: AMD Radeon AI PRO R9700; one benchmark GPU.
- Runtime: llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7`; native backend: Vulkan. b12556 Release, GGML_VULKAN=ON, Mesa RADV 26.2.8.
- Model artifact: unsloth/GLM-4.7-Flash-GGUF; revision 0d32489ecb9db6d2a4fc93bd27ef01519f95474d; GGUF Q4_K_M; 18312339808 bytes; sha256 29837ed2c0fc5f51981adf8ac8083fcf80743c598381f13e9f06cbad0498b174.
- Native reasoning: on.

###### Measurement scope

LocalMaxxing canonical `code-v1`, temperature 0, one slot, two warmups and five timed requests. No prompt reuse was recorded; each request used a fresh nonce. Decode is the median timed observation; prefill and TTFT come from that same observation. Completion counts include native reasoning, with no separately measured reasoning-token breakdown. TTFT ends at the first streamed reasoning or content delta.

This is a **dedicated LocalMaxxing benchmark**, not a WELP performance observation, scientific score, context validation, or serving recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-04: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, native reasoning ON · `glm-4.7-flash-r9700-vulkan-batch06-on-2026-12-03`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [GLM-4.7-Flash: Model/Core and Advanced Coding (2026-12-03)](#glm-47-flash-r9700-vulkan-batch06-2026-12-03).
- Performance is deployment-attributed, never model-quality credit. [GLM-4.7-Flash: Model/Core and Advanced Coding (2026-12-03)](#glm-47-flash-r9700-vulkan-batch06-2026-12-03).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [GLM-4.7-Flash: Model/Core and Advanced Coding (2026-12-03)](#glm-47-flash-r9700-vulkan-batch06-2026-12-03).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, native reasoning ON<small>GGUF · Q4_K_M · llama.cpp b12556 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 2 events</small></summary>

- Full profile name: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, native reasoning ON.
- Profile identity: `glm-4.7-flash-r9700-vulkan-batch06-on-2026-12-03`.
- Status: current.
- Deployment topology (as recorded): Native reasoning ON; FlashAttention on; 48/48 transformer layers GPU-resident; one slot; 16384 configured tokens; kernel 7.3.6-200.fc44.x86_64; Mesa RADV 26.2.8-1.fc44. Not a serving recommendation.
- Artifact (as recorded): unsloth/GLM-4.7-Flash-GGUF; revision 0d32489ecb9db6d2a4fc93bd27ef01519f95474d; GGUF Q4_K_M; 18312339808 bytes; sha256 29837ed2c0fc5f51981adf8ac8083fcf80743c598381f13e9f06cbad0498b174
- Artifact revision: 0d32489ecb9db6d2a4fc93bd27ef01519f95474d.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.01, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 0, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/glm-4.7-flash/profiles/glm-4.7-flash-r9700-vulkan-batch06-on-2026-12-03/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-04)](/evaluations/glm-4-7-flash#glm-4-7-flash-localmaxxing-2026-12-04); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)
- [GLM-4.7-Flash: Model/Core and Advanced Coding (2026-12-03)](/evaluations/glm-4-7-flash#glm-47-flash-r9700-vulkan-batch06-2026-12-03); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/glm-4.7-flash)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-03 Model/Core + Advanced Coding</summary>

- Campaign: `glm-47-flash-r9700-vulkan-batch06-2026-12-03`
- Export disposition: WEBSITE_READY; publication date 2026-12-03
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/ad87adbd181ef3566004ad8d095f73c325142aa9/models/glm-4.7-flash/events/glm-47-flash-r9700-vulkan-batch06-2026-12-03/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-04
- Historical acceptance basis (including publication scope at the time, not current site status): The owner reviewed the consolidated Batch 06 scientific report and accepted Model/Core and Advanced Coding for this exact deployment, including original failures, budget limits, measured performance, scientific caveats and artifact provenance limits. Central registry publication only; website publication is DEFERRED_BY_OWNER.
- Review source SHA-256: `65ae627652dff98bf3413fe884641190d5bceac4d535df175e5b5de7e5682377`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `29be3aa1dd173b08fdda8d02edd5b40f20b8bf5e4d72e159dd0de6db4dfaf5b3` |
| coding | `27b7511ece600817dc90944d51947bab00e92f05deeeed74eb8ba440e6b56421` |

- Artifact revision: 0d32489ecb9db6d2a4fc93bd27ef01519f95474d
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-03`, event_id `glm-47-flash-r9700-vulkan-batch06-2026-12-03`, event_type `welp-recharacterization`, model_id `glm-4.7-flash`, profile_id `glm-4.7-flash-r9700-vulkan-batch06-on-2026-12-03`
- Export source pin: repository-cache WumboLabs/evaluations @ `ad87adbd181ef3566004ad8d095f73c325142aa9` path models/glm-4.7-flash/events/glm-47-flash-r9700-vulkan-batch06-2026-12-03/website-publication.json sha256 `0bc1d72139b95b2d349c596a35b50634363b79d625ab709658d4a492166933dd`

<p><small>Historical publication provenance note (as recorded): Direct owner scientific acceptance (2026-12-04 UTC), decision-source SHA-256 65ae627652dff98bf3413fe884641190d5bceac4d535df175e5b5de7e5682377. Website publication DEFERRED_BY_OWNER.</small></p>

</details>

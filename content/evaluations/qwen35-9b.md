+++
title = "Qwen3.5-9B"
description = "Tested configurations, results, and original evidence for Qwen3.5-9B."
template = "lab_model.html"
weight = 35

[extra]
kind = "model"
model_id = "qwen35-9b"
vendor = "Alibaba (Qwen team)"
findings_first = true
recommended_profile_id = "qwen35-9b-llamacpp-q8"
recommended_profile_name = "llama.cpp Q8_0 GGUF"
catalog_artifact = "Q8_0 weights"
catalog_profile_id = "qwen35-9b-llamacpp-q8"
catalog_profile_recommended = true
practical_context = "16,384 default tokens"
profile_count = 6
event_count = 9
latest_evidence_date = 2026-11-08
+++

<nav class="evaluation-jumps" aria-label="On this evaluation page">
<a href="#current-state">Overview</a>
<a href="#evaluation-capabilities">Capabilities</a>
<a href="#evaluation-performance">Performance</a>
<a href="#evaluation-context">Context</a>
<a href="#evaluation-agentic">Agentic evaluation</a>
<a href="#tested-profiles">Configurations</a>
<a href="#limitations">Limitations</a>
<a href="#testing-history">Event history</a>
<a href="#canonical-evidence">Evidence</a>
</nav>

<a id="current-state"></a><a id="findings"></a>

## Overview {#at-a-glance}

Findings apply to the named deployment and evidence date.

- **Recommended configuration:** [llama.cpp Q8_0 GGUF](#context-envelope-completion-2026-09-11-qwen35-9b) · 2026-09-11 · Q8_0 weights; f16 KV · RTX 5070 · llama.cpp b10449 · Non-thinking (recorded).
- **Practical context:** 16,384 default tokens · [2026-10-22 event](#qwen35-9b-r9700-hip-m2-geometry-2026-10-22) · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on.


## Capabilities {#evaluation-capabilities}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">53 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>47</strong> PASS</li><li class="is-fail"><strong>6</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:47"></span><span class="is-fail" style="flex-grow:6"></span></div>
</div>

6 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#qwen35-9b-r9700-hip-m2-geometry-2026-10-22">2026-10-22 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>53 scored capability checks · 47 PASS · 6 FAIL</span><span class="lab-chart-source">2026-10-22 · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="7" height="10"/><rect class="lab-bar-fail" x="7" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>7</b> PASS · <b>0</b> FAIL · 7 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="12" height="10"/><rect class="lab-bar-fail" x="12" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>12</b> PASS · <b>1</b> FAIL · 13 scored<small>2 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>1</b> FAIL · 5 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>4</b> FAIL · 18 scored<small>2 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">6 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-10-22 · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 29 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>77.3–77.43 tok/s</dd>
<dt>Substantial workload · 3,629 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>71.79–71.86 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 29 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.04806–0.07077 s</dd>
<dt>Substantial workload · 3,629 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>1.478–1.479 s</dd>
</dl></div>
</div>

[View the full measurements](#qwen35-9b-r9700-hip-m2-geometry-2026-10-22-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context admission

**65,536 tokens** · highest measured/admitted rung · primary f16.

At >=99.4% near-full occupancy the absent-information value is returned under the wrong key name (deterministic at both rungs and both seeds); strict useful-context gate FAILED

<p class="evaluation-card-source"><a href="#context-envelope-completion-2026-09-11-qwen35-9b-context">2026-09-11 event</a> · Q8_0 weights; f16 KV · RTX 5070 · llama.cpp b10449 · Non-thinking (recorded)</p>

</article>

</div>

## Agentic evaluation {#evaluation-agentic}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Agent Workflows {#agent-workflows-3}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">2 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-fail"><strong>2</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-fail" style="flex-grow:2"></span></div>
</div>

Repository and Research: FAIL.

<p class="evaluation-card-source"><a href="#qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06">2026-11-06 event</a> · Q4_K_M · RTX 5070 · llama.cpp b11827 (CUDA) · Reasoning on</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="qwen35-9b-r9700-hip-m2-geometry-2026-10-22">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-10-22">2026-10-22</time>
<h3><a href="#qwen35-9b-r9700-hip-m2-geometry-2026-10-22">Model/Core</a></h3>
<p class="evaluation-condition">Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 47 PASS · 6 FAIL · 53 scored. 6 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Instruction following 1 FAIL · Reasoning 1 FAIL · Reliability 4 FAIL</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-r9700-hip-m2-geometry-2026-10-22/REPORT.md">Original report</a>
<a href="#qwen35-9b-r9700-hip-m2-geometry-2026-10-22-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="qwen35-9b-r9700-hip-m2-geometry-2026-10-22-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core (2026-10-22). Event: qwen35-9b-r9700-hip-m2-geometry-2026-10-22. Configuration: qwen35-9b-r9700-hip-on-2026-10-22. Original evidence: https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-r9700-hip-m2-geometry-2026-10-22/REPORT.md.</p>
<p><a href="#qwen35-9b-r9700-hip-m2-geometry-2026-10-22" data-citation-permalink>Permanent event link</a></p>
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
<p class="evaluation-denominator">53 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>47</strong> PASS</li><li class="is-fail"><strong>6</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:47"></span><span class="is-fail" style="flex-grow:6"></span></div>
</div>

6 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 49 PASS, 6 FAIL, 6 NOT_EVALUABLE.

**Negative or limited outcomes:** 6 FAIL; 6 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `Q02` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `Q06` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `Q12` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-multidocument-v2-8192-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `evidence-metric` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-stale-config-bind-failure` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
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
| context | 7 | 0 | 8 | 7 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| instruction_following | 12 | 1 | 15 | 13 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 4 | 1 | 6 | 5 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| reliability | 14 | 4 | 20 | 18 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **6.38 GiB** (6,854,832,128 bytes); minimum sampled host memory available: **22.08 GiB** (23,713,300,480 bytes).


<a id="qwen35-9b-r9700-hip-m2-geometry-2026-10-22-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-10-22 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">77.3–77.43 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:96.628646252386%;--plot-width:0.164153943570%"></b><i style="--plot-x:96.628646252386%;--plot-y:25.000000000000%"></i><i style="--plot-x:96.664941164588%;--plot-y:50.000000000000%"></i><i style="--plot-x:96.792800195956%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">71.79–71.86 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:89.738127684894%;--plot-width:0.081221677859%"></b><i style="--plot-x:89.819349362753%;--plot-y:25.000000000000%"></i><i style="--plot-x:89.738127684894%;--plot-y:50.000000000000%"></i><i style="--plot-x:89.748720825983%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-10-22 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">0.04806–0.07077 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:2.402804250596%;--plot-width:1.135746052023%"></b><i style="--plot-x:3.538550302619%;--plot-y:25.000000000000%"></i><i style="--plot-x:2.659006149042%;--plot-y:50.000000000000%"></i><i style="--plot-x:2.402804250596%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">1.478–1.479 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:73.898811000981%;--plot-width:0.042125248001%"></b><i style="--plot-x:73.898811000981%;--plot-y:25.000000000000%"></i><i style="--plot-x:73.933683001087%;--plot-y:50.000000000000%"></i><i style="--plot-x:73.940936248982%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-10-22 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">423.8–637.6 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:10.595232875912%;--plot-width:5.344788670600%"></b><i style="--plot-x:10.595232875912%;--plot-y:25.000000000000%"></i><i style="--plot-x:14.229916190701%;--plot-y:50.000000000000%"></i><i style="--plot-x:15.940021546512%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">2,463–2,465 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:61.585006995134%;--plot-width:0.049075752486%"></b><i style="--plot-x:61.634082747620%;--plot-y:25.000000000000%"></i><i style="--plot-x:61.602528063185%;--plot-y:50.000000000000%"></i><i style="--plot-x:61.585006995134%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 29 input tokens</strong> (Native timing): 77.30291700190892, 77.33195293167012, 77.43424015676482 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,629 input tokens</strong> (Native timing): 71.85547949020264, 71.7905021479154, 71.79897666078637 tok/s</li>
<li><strong>Time to first token · Short workload · 29 input tokens</strong> (Recorded TTFT): 0.07077100605238229, 0.053180122980847955, 0.04805608501192182 s</li>
<li><strong>Time to first token · Substantial workload · 3,629 input tokens</strong> (Recorded TTFT): 1.4779762200196274, 1.478673660021741, 1.4788187249796465 s</li>
<li><strong>Prompt processing · Short workload · 29 input tokens</strong> (Native prefill): 423.8093150364622, 569.1966476280202, 637.6008618604753 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,629 input tokens</strong> (Native prefill): 2,465.363309904796, 2,464.101122527411, 2,463.400279805345 tok/s</li>
</ul></details>


<a id="qwen35-9b-r9700-hip-m2-geometry-2026-10-22-context"></a>

#### Context evidence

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

**Context profile:** context 16,384 default · envelope complete: NO · configured capacity 16,384 tokens.

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-r9700-hip-m2-geometry-2026-10-22/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen35-9b-r9700-hip-on-2026-10-22` |
| Model | qwen35-9b |
| Producer (model catalog) | Alibaba (Qwen team) |
| Tested artifact | qwen35-9b |
| Precision | UNKNOWN |
| Artifact SHA-256 | `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8` |
| Campaign | `qwen35-9b-r9700-hip-m2-geometry-2026-10-22` |
| Record date | 2026-11-11 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b11311-f7b384c1e |
| Runtime backend | `HIP` |
| Hardware | AMD Radeon AI PRO R9700 |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 16384 tokens |
| Guarded context | not recorded |
| Native model-card maximum | not recorded |
| Model-card envelope complete | NO |
| Native maximum disposition | NOT_CLAIMED |

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-10-22: Qwen3.5-9B reference Model/Core baseline (Radeon R9700 HIP, thinking-on)

WELP v1.0 reference-family Model/Core baseline

Configuration: Q4_K_M (Unsloth publisher GGUF): Unsloth Q4_K_M GGUF, llama.cpp HIP on AMD Radeon AI PRO R9700, thinking-on, qualified wide16k-C0 sampler · `qwen35-9b-r9700-hip-on-2026-10-22`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-08">2026-11-08</time>
<h3><a href="#qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08">Runtime Performance</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b11827 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Runtime Performance:</strong> 2 recorded workloads; deployment measurements only</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08/REPORT.md">Original report</a>
<a href="#qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08-citation">
<summary>Cite this event</summary>
<p data-citation-text>Runtime Performance (2026-11-08). Event: qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08. Configuration: qwen35-9b-rtx5070-cuda-rtperf-on-2026-11-08. Original evidence: https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08/REPORT.md.</p>
<p><a href="#qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08" data-citation-permalink>Permanent event link</a></p>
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

##### runtime-performance (runtime-performance/1)

**Workload execution: 2 recorded · 2 PASS.** Not capability scores.

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


<a id="qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-11-08 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">82.73–83.28 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:82.729298037728%;--plot-width:0.555242332560%"></b><i style="--plot-x:83.086835394488%;--plot-y:25.000000000000%"></i><i style="--plot-x:82.729298037728%;--plot-y:50.000000000000%"></i><i style="--plot-x:83.284540370288%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">80.49–81.16 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:80.489945644687%;--plot-width:0.665565975334%"></b><i style="--plot-x:80.489945644687%;--plot-y:25.000000000000%"></i><i style="--plot-x:80.873209197241%;--plot-y:50.000000000000%"></i><i style="--plot-x:81.155511620021%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-11-08 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">0.05565–0.6262 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:2.782597599980%;--plot-width:28.527073349960%"></b><i style="--plot-x:2.782597599980%;--plot-y:25.000000000000%"></i><i style="--plot-x:31.309670949940%;--plot-y:50.000000000000%"></i><i style="--plot-x:3.301315099998%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">1.012–1.094 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:50.607937399946%;--plot-width:4.090984249979%"></b><i style="--plot-x:50.815067250005%;--plot-y:25.000000000000%"></i><i style="--plot-x:54.698921649924%;--plot-y:50.000000000000%"></i><i style="--plot-x:50.607937399946%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-11-08 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 29 input tokens</span><span class="lab-repeat-value">46.73–556.5 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:1.168192298954%;--plot-width:12.744951303878%"></b><i style="--plot-x:13.913143602833%;--plot-y:25.000000000000%"></i><i style="--plot-x:1.168192298954%;--plot-y:50.000000000000%"></i><i style="--plot-x:11.670771558732%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">3,388–3,676 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:84.700111657573%;--plot-width:7.198712017225%"></b><i style="--plot-x:91.898823674798%;--plot-y:25.000000000000%"></i><i style="--plot-x:84.700111657573%;--plot-y:50.000000000000%"></i><i style="--plot-x:91.723131112769%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 29 input tokens</strong> (Native timing): 83.08683539448832, 82.7292980377279, 83.28454037028813 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,629 input tokens</strong> (Native timing): 80.48994564468707, 80.87320919724145, 81.15551162002076 tok/s</li>
<li><strong>Time to first token · Short workload · 29 input tokens</strong> (Recorded TTFT): 0.05565195199960726, 0.6261934189988096, 0.06602630199995474 s</li>
<li><strong>Time to first token · Substantial workload · 3,629 input tokens</strong> (Recorded TTFT): 1.0163013450001017, 1.0939784329984832, 1.0121587479989103 s</li>
<li><strong>Prompt processing · Short workload · 29 input tokens</strong> (Native prefill): 556.5257441133009, 46.727691958164215, 466.830862349286 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,629 input tokens</strong> (Native prefill): 3,675.9529469919275, 3,388.0044663029394, 3,668.9252445107663 tok/s</li>
</ul></details>


<a id="qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08-context"></a>

#### Context evidence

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

**Context profile:** context 16,384 default · envelope complete: NO · configured capacity 16,384 tokens.

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen35-9b-rtx5070-cuda-rtperf-on-2026-11-08` |
| Model | qwen35-9b |
| Producer (model catalog) | Alibaba (Qwen team) |
| Tested artifact | qwen35-9b |
| Precision | UNKNOWN |
| Artifact SHA-256 | `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8` |
| Campaign | `qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08` |
| Record date | 2026-11-11 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b11827-970b51ce7c9ba5fff0726c5e9994f1c2f0e4eedc |
| Runtime backend | `CUDA` |
| Hardware | NVIDIA GeForce RTX 5070 |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 16384 tokens |
| Guarded context | not recorded |
| Native model-card maximum | not recorded |
| Model-card envelope complete | NO |
| Native maximum disposition | NOT_CLAIMED |

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-08: Qwen3.5-9B runtime performance (RTX 5070 CUDA, deployment-attributed)

WELP v1.0 Runtime Performance

Configuration: Q4_K_M (Unsloth publisher GGUF): Unsloth Q4_K_M GGUF, llama.cpp CUDA on RTX 5070, thinking-on (runtime-performance measurement surface) · `qwen35-9b-rtx5070-cuda-rtperf-on-2026-11-08`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-06">2026-11-06</time>
<h3><a href="#qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06">Agent Workflows</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b11827 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Agent Workflows:</strong> 2 FAIL · 2 recorded</li>
<li class="evaluation-brief-note">Repository and Research: FAIL.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Agent Workflows (2026-11-06). Event: qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06. Configuration: qwen35-9b-rtx5070-cuda-on-2026-11-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06/REPORT.md.</p>
<p><a href="#qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06" data-citation-permalink>Permanent event link</a></p>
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

##### agentic (agentic/3)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">2 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-fail"><strong>2</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-fail" style="flex-grow:2"></span></div>
</div>

**Negative or limited outcomes:** 2 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `repository` · FAIL · command_seconds: 45; evidence_kind: REAL_MODEL; max_tokens: 4096; max_turns: 40; source: agentic-budget/1; operator acceptance 2026-10-25; campaign-gated authentic scored execution (agentic/3); total_tokens: 32768; wall_seconds: 1200
- `research` · FAIL · command_seconds: 20; evidence_kind: REAL_MODEL; max_tokens: 4096; max_turns: 32; source: agentic-budget/1; operator acceptance 2026-10-25; campaign-gated authentic scored execution (agentic/3); total_tokens: 24576; wall_seconds: 900

</details>


<a id="qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06-context"></a>

#### Context evidence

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

**Context profile:** context 16,384 default · envelope complete: NO · configured capacity 16,384 tokens.

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen35-9b-rtx5070-cuda-on-2026-11-06` |
| Model | qwen35-9b |
| Producer (model catalog) | Alibaba (Qwen team) |
| Tested artifact | qwen35-9b |
| Precision | UNKNOWN |
| Artifact SHA-256 | `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8` |
| Campaign | `qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06` |
| Record date | 2026-11-11 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b11827-970b51ce7c9ba5fff0726c5e9994f1c2f0e4eedc |
| Runtime backend | `CUDA` |
| Hardware | NVIDIA GeForce RTX 5070 |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 16384 tokens |
| Guarded context | not recorded |
| Native model-card maximum | not recorded |
| Model-card envelope complete | NO |
| Native maximum disposition | NOT_CLAIMED |

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-06: Qwen3.5-9B scored Agentic M3: research and repository (genuine negatives)

WELP v1.0 Full Agentic M3 (research + repository negatives)

Configuration: Q4_K_M (Unsloth publisher GGUF): Unsloth Q4_K_M GGUF, llama.cpp CUDA on RTX 5070, thinking-on (specialist and scored-M3 surface) · `qwen35-9b-rtx5070-cuda-on-2026-11-06`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-06">2026-11-06</time>
<h3><a href="#qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06">Agent Workflows + Agent Readiness</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b11827 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Agent Workflows:</strong> 1 PASS · 1 recorded</li>
<li><strong>Agent Readiness:</strong> 1 PASS · 1 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Agent Workflows + Agent Readiness (2026-11-06). Event: qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06. Configuration: qwen35-9b-rtx5070-cuda-on-2026-11-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06/REPORT.md.</p>
<p><a href="#qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06" data-citation-permalink>Permanent event link</a></p>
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

##### agentic (agentic/3)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">1 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>1</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:1"></span></div>
</div>


##### agentic-readiness (agentic/3)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">1 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>1</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:1"></span></div>
</div>


<a id="qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06-context"></a>

#### Context evidence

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

**Context profile:** context 16,384 default · envelope complete: NO · configured capacity 16,384 tokens.

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen35-9b-rtx5070-cuda-on-2026-11-06` |
| Model | qwen35-9b |
| Producer (model catalog) | Alibaba (Qwen team) |
| Tested artifact | qwen35-9b |
| Precision | UNKNOWN |
| Artifact SHA-256 | `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8` |
| Campaign | `qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06` |
| Record date | 2026-11-11 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b11827-970b51ce7c9ba5fff0726c5e9994f1c2f0e4eedc |
| Runtime backend | `CUDA` |
| Hardware | NVIDIA GeForce RTX 5070 |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 16384 tokens |
| Guarded context | not recorded |
| Native model-card maximum | not recorded |
| Model-card envelope complete | NO |
| Native maximum disposition | NOT_CLAIMED |

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-06: Qwen3.5-9B scored Agentic M3: readiness and system (RTX 5070 CUDA, thinking-on)

WELP v1.0 Full Agentic M3 (readiness + system)

Configuration: Q4_K_M (Unsloth publisher GGUF): Unsloth Q4_K_M GGUF, llama.cpp CUDA on RTX 5070, thinking-on (specialist and scored-M3 surface) · `qwen35-9b-rtx5070-cuda-on-2026-11-06`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-06">2026-11-06</time>
<h3><a href="#qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06">Advanced Tool Use</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b11827 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Tool Use:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Tool Use (2026-11-06). Event: qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06. Configuration: qwen35-9b-rtx5070-cuda-atu-on-2026-11-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06/REPORT.md.</p>
<p><a href="#qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06" data-citation-permalink>Permanent event link</a></p>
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


<a id="qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06-context"></a>

#### Context evidence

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

**Context profile:** context 16,384 default · envelope complete: NO · configured capacity 16,384 tokens.

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen35-9b-rtx5070-cuda-atu-on-2026-11-06` |
| Model | qwen35-9b |
| Producer (model catalog) | Alibaba (Qwen team) |
| Tested artifact | qwen35-9b |
| Precision | UNKNOWN |
| Artifact SHA-256 | `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8` |
| Campaign | `qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06` |
| Record date | 2026-11-11 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b11827-970b51ce7c9ba5fff0726c5e9994f1c2f0e4eedc |
| Runtime backend | `CUDA` |
| Hardware | NVIDIA GeForce RTX 5070 |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 16384 tokens |
| Guarded context | not recorded |
| Native model-card maximum | not recorded |
| Model-card envelope complete | NO |
| Native maximum disposition | NOT_CLAIMED |

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-06: Qwen3.5-9B advanced tool-use specialist (RTX 5070 CUDA, thinking-on)

WELP v1.0 Advanced Tool Use specialist

Configuration: Q4_K_M (Unsloth publisher GGUF): Unsloth Q4_K_M GGUF, llama.cpp CUDA on RTX 5070, thinking-on (advanced tool-use surface) · `qwen35-9b-rtx5070-cuda-atu-on-2026-11-06`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-06">2026-11-06</time>
<h3><a href="#qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06">Advanced Reasoning</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b11827 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Reasoning:</strong> 2 PASS, 1 NOT_EVALUABLE · 3 recorded</li>
<li class="evaluation-brief-note">1 BUDGET_LIMITED.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Reasoning (2026-11-06). Event: qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06. Configuration: qwen35-9b-rtx5070-cuda-on-2026-11-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06/REPORT.md.</p>
<p><a href="#qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06" data-citation-permalink>Permanent event link</a></p>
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

##### advanced-reasoning (reasoning-advanced/1)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-other"><strong>1</strong> NOT_EVALUABLE</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-other" style="flex-grow:1"></span></div>
</div>

2 scored; 1 outside the scored denominator.

**Negative or limited outcomes:** 1 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-evidence-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


<a id="qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06-context"></a>

#### Context evidence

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

**Context profile:** context 16,384 default · envelope complete: NO · configured capacity 16,384 tokens.

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen35-9b-rtx5070-cuda-on-2026-11-06` |
| Model | qwen35-9b |
| Producer (model catalog) | Alibaba (Qwen team) |
| Tested artifact | qwen35-9b |
| Precision | UNKNOWN |
| Artifact SHA-256 | `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8` |
| Campaign | `qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06` |
| Record date | 2026-11-11 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b11827-970b51ce7c9ba5fff0726c5e9994f1c2f0e4eedc |
| Runtime backend | `CUDA` |
| Hardware | NVIDIA GeForce RTX 5070 |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 16384 tokens |
| Guarded context | not recorded |
| Native model-card maximum | not recorded |
| Model-card envelope complete | NO |
| Native maximum disposition | NOT_CLAIMED |

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-06: Qwen3.5-9B advanced reasoning specialist (RTX 5070 CUDA, thinking-on)

WELP v1.0 Advanced Reasoning specialist

Configuration: Q4_K_M (Unsloth publisher GGUF): Unsloth Q4_K_M GGUF, llama.cpp CUDA on RTX 5070, thinking-on (specialist and scored-M3 surface) · `qwen35-9b-rtx5070-cuda-on-2026-11-06`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-06">2026-11-06</time>
<h3><a href="#qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06">Advanced Long Context</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b11827 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Long Context:</strong> 2 PASS, 1 NOT_EVALUABLE · 3 recorded</li>
<li class="evaluation-brief-note">1 BUDGET_LIMITED.</li>
<li class="evaluation-brief-note">Exploratory result.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Long Context (2026-11-06). Event: qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06. Configuration: qwen35-9b-rtx5070-cuda-lc-on-2026-11-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06/REPORT.md.</p>
<p><a href="#qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06" data-citation-permalink>Permanent event link</a></p>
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

##### advanced-long-context (long-context-advanced/1)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-other"><strong>1</strong> NOT_EVALUABLE</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-other" style="flex-grow:1"></span></div>
</div>

2 scored; 1 outside the scored denominator.

**Negative or limited outcomes:** 1 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-lc-retrieval-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: EXPLORATORY.

</details>


<a id="qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06-context"></a>

#### Context evidence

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

**Context profile:** context 16,384 default · envelope complete: NO · configured capacity 16,384 tokens.

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen35-9b-rtx5070-cuda-lc-on-2026-11-06` |
| Model | qwen35-9b |
| Producer (model catalog) | Alibaba (Qwen team) |
| Tested artifact | qwen35-9b |
| Precision | UNKNOWN |
| Artifact SHA-256 | `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8` |
| Campaign | `qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06` |
| Record date | 2026-11-11 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b11827-970b51ce7c9ba5fff0726c5e9994f1c2f0e4eedc |
| Runtime backend | `CUDA` |
| Hardware | NVIDIA GeForce RTX 5070 |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 16384 tokens |
| Guarded context | not recorded |
| Native model-card maximum | not recorded |
| Model-card envelope complete | NO |
| Native maximum disposition | NOT_CLAIMED |

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-06: Qwen3.5-9B advanced long-context specialist (RTX 5070 CUDA, thinking-on)

WELP v1.0 Advanced Long Context specialist

Configuration: Q4_K_M (Unsloth publisher GGUF): Unsloth Q4_K_M GGUF, llama.cpp CUDA on RTX 5070, thinking-on (advanced long-context surface) · `qwen35-9b-rtx5070-cuda-lc-on-2026-11-06`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-06">2026-11-06</time>
<h3><a href="#qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06">Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b11827 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Coding:</strong> 2 PASS, 1 NOT_EVALUABLE · 3 recorded</li>
<li class="evaluation-brief-note">1 BUDGET_LIMITED.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Coding (2026-11-06). Event: qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06. Configuration: qwen35-9b-rtx5070-cuda-on-2026-11-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06/REPORT.md.</p>
<p><a href="#qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06" data-citation-permalink>Permanent event link</a></p>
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

##### coding (coding-advanced/1)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-other"><strong>1</strong> NOT_EVALUABLE</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-other" style="flex-grow:1"></span></div>
</div>

2 scored; 1 outside the scored denominator.

**Negative or limited outcomes:** 1 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-repair-multi-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


<a id="qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06-context"></a>

#### Context evidence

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

**Context profile:** context 16,384 default · envelope complete: NO · configured capacity 16,384 tokens.

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen35-9b-rtx5070-cuda-on-2026-11-06` |
| Model | qwen35-9b |
| Producer (model catalog) | Alibaba (Qwen team) |
| Tested artifact | qwen35-9b |
| Precision | UNKNOWN |
| Artifact SHA-256 | `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8` |
| Campaign | `qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06` |
| Record date | 2026-11-11 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b11827-970b51ce7c9ba5fff0726c5e9994f1c2f0e4eedc |
| Runtime backend | `CUDA` |
| Hardware | NVIDIA GeForce RTX 5070 |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 16384 tokens |
| Guarded context | not recorded |
| Native model-card maximum | not recorded |
| Model-card envelope complete | NO |
| Native maximum disposition | NOT_CLAIMED |

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-06: Qwen3.5-9B advanced coding specialist (RTX 5070 CUDA, thinking-on)

WELP v1.0 Advanced Coding specialist

Configuration: Q4_K_M (Unsloth publisher GGUF): Unsloth Q4_K_M GGUF, llama.cpp CUDA on RTX 5070, thinking-on (specialist and scored-M3 surface) · `qwen35-9b-rtx5070-cuda-on-2026-11-06`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="context-envelope-completion-2026-09-11-qwen35-9b">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-11">2026-09-11</time>
<h3><a href="#context-envelope-completion-2026-09-11-qwen35-9b">Context envelope completion</a></h3>
<p class="evaluation-condition">Q8_0 weights; f16 KV · RTX 5070 · llama.cpp b10449 · Non-thinking (recorded)</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>At &gt;=99.4% near-full occupancy the absent-information value is returned under the wrong key name (deterministic at both rungs and both seeds); strict useful-context gate FAILED</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen35-9b/events/context-envelope-completion-2026-09-11-qwen35-9b/REPORT.md">Original report</a>
<a href="#context-envelope-completion-2026-09-11-qwen35-9b-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="context-envelope-completion-2026-09-11-qwen35-9b-citation">
<summary>Cite this event</summary>
<p data-citation-text>Context envelope completion (2026-09-11). Event: context-envelope-completion-2026-09-11-qwen35-9b. Configuration: qwen35-9b-llamacpp-q8. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen35-9b/events/context-envelope-completion-2026-09-11-qwen35-9b/REPORT.md.</p>
<p><a href="#context-envelope-completion-2026-09-11-qwen35-9b" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** PASS: QWEN35_9B_CONTEXT_ENVELOPE_COMPLETED
- **Classification:** READY_WITH_GUARDRAILS (unchanged; new occupancy guardrail: at >=99.4% occupancy the model returns the absent-information value NOT_SPECIFIED under the literal key name 'zeta' instead of the required 'absent' key)
- **Artifact classification:** High-quality quantized medium-fit text control (unchanged)

Website publication: published.


</details>

<a id="context-envelope-completion-2026-09-11-qwen35-9b-measurements"></a>

#### Recorded performance

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short prompt</dt><dd>66.66 tok/s</dd>
<dt>Moderate prompt · 3,642 input tokens</dt><dd>64.84 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short prompt</dt><dd>0.043883 s</dd>
<dt>Moderate prompt · 3,642 input tokens</dt><dd>0.831738 s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Prompt processing</p><dl>
<dt>Moderate prompt · 3,642 input tokens</dt><dd>4378.79 tok/s</dd>
</dl></div>
</div>

<details>
<summary>Recorded performance fields (exact values)</summary>

```json
{
  "surface_note": "Near-full context fixture per-seed values; client/transport proxies with native timings retained in campaign evidence; short/moderate surfaces inherited unchanged from the baseline campaign (66.7 tok/s short decode, 0.83 s moderate TTFT)",
  "short_ttft_s": 0.043883,
  "short_decode_tps": 66.66,
  "moderate_input_tokens": 3642,
  "moderate_ttft_s": 0.831738,
  "moderate_prefill_tps": 4378.79,
  "moderate_decode_tps": 64.84,
  "occupied_32k_ttft_s": 7.818,
  "occupied_32k_decode_tps": 59.99,
  "occupied_64k_ttft_s": 17.532,
  "occupied_64k_decode_tps": 54.14
}
```

</details>

<a id="context-envelope-completion-2026-09-11-qwen35-9b-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Highest measured/admitted rung · primary f16</span><strong>65,536 tokens</strong><small>Admission is not itself a useful-context pass.</small></div>
</div>

**Useful-context finding:** At 99.49-99.56% near-full occupancy both rechecked rungs retrieve all five planted values exactly at 2/25/50/75/95% depths (max placement error 0.104 pp), resist the decoy, retain synthesis and the checksum instruction, but emit the absent-information value under the wrong key name; strict useful-context gate FAILED at both rungs, both seeds. Compared with the same-family 4B control (which dropped synthesis/absent/checksum entirely), 9B retains more auxiliary instructions at the same occupancy; two model sizes do not establish causality

**Measured boundary and untested limits:** highest measured/admitted near-full primary rung; 98,304 projected below the frozen 1,024 MiB operational floor and therefore not launched; exact physical ceiling between the two values not bracketed

<p class="lab-chart-note">Near-full context fixture per-seed values; client/transport proxies with native timings retained in campaign evidence; short/moderate surfaces inherited unchanged from the baseline campaign (66.7 tok/s short decode, 0.83 s moderate TTFT)</p>

<p class="lab-chart-note">Occupied-context workloads. The horizontal labels are recorded workload rungs, not exact input sizes. Admission and generation do not establish useful context.</p>
<div class="lab-chart-grid lab-context-charts">
<figure class="lab-chart lab-context-chart">
<figcaption><strong>Generation throughput</strong><span>tok/s · recorded workload timing</span><span class="lab-chart-source">2026-09-11 · RTX 5070</span></figcaption>
<div class="lab-context-plot">
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
<ul>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:74.987500000000%"><span>59.99 tok/s</span></span></span><strong>32K</strong></li>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:67.675000000000%"><span>54.14 tok/s</span></span></span><strong>64K</strong></li>
</ul></div>
</figure>
<figure class="lab-chart lab-context-chart">
<figcaption><strong>Time to first token</strong><span>s · recorded workload timing</span><span class="lab-chart-source">2026-09-11 · RTX 5070</span></figcaption>
<div class="lab-context-plot">
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div>
<ul>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:39.090000000000%"><span>7.818 s</span></span></span><strong>32K</strong></li>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:87.660000000000%"><span>17.532 s</span></span></span><strong>64K</strong></li>
</ul></div>
</figure>
</div>

**Context limit outcome:** FIT_LIMIT - native maximum 262,144 on the Q8_0/f16 primary surface (arithmetic lower bound) and on the authorized q4_0-KV alternate surface (measured admission failure); official YaRN 1,010,000 maximum FIT_LIMIT at every representable KV precision

**Context boundaries:** 32K default and 64K guarded profile both reevaluated at the current WELP near-full standard and confirmed; occupied 32K performance 7.8 s TTFT / 60.0 tok/s decode; 64K 17.5 s TTFT / 54.1 tok/s decode

<details>
<summary>Per-surface fit and integration dispositions</summary>

- `native_262144_f16_primary`: FIT_LIMIT (arithmetic lower bound): weights + f16 KV = 16,237.0 MiB > 12,227 MiB total VRAM
- `native_262144_q4_0_alternate`: FIT_LIMIT (measured admission failure) (compute buffer 1,336.28 MiB cudaMalloc OOM with weights + 2,304.00 MiB q4_0 KV resident)
- `yarn_1010000`: FIT_LIMIT: exceeds total VRAM at every representable KV precision; mechanism representation separately confirmed (freq_scale 0.25)

</details>

#### Quality and capabilities

- **Constrained result:** inherited: 7/7 constrained checks and 20/20 bounded reliability (baseline campaign, unchanged, not rerun)
- Perfect synthetic retrieval (20/20 values) at 99.49-99.56% occupancy through 64K on the primary surface
- Synthesis and checksum instructions retained at near-full occupancy (unlike the 4B same-family control)
- Highest measured/admitted near-full primary context 65,536 (guarded profile confirmed); 98,304 projected below the frozen operational safety floor and intentionally not launched; exact ceiling not bracketed
- q4_0-KV alternate surface functionally correct at 32K
- Official YaRN mechanism representable in the pinned runtime
- At >=99.4% near-full occupancy the absent-information value is returned under the wrong key name (deterministic at both rungs and both seeds); strict useful-context gate FAILED
- Inherited free-form cautions from the baseline: unsupported provenance/checksum attribution in open-ended answers; human verification required
- Not agent-qualified; no coding/tool/autonomous testing

#### LocalMaxxing

- Status as recorded: SUBMITTED
- Submission reference: cmtwcn79807eups01faxxmyr1
- verifiedRun: null (not claimed)
<p><small>existing canonical submission audited for exact duplication; no new benchmark or submission performed</small></p>

**Context profile:** context 32,768 default / 65,536 guarded · native model-card maximum 262,144 tokens · envelope complete: YES.

**Runtime conditions:** All 33/33 runtime layers GPU-resident (untied input embedding lookup on CPU, disclosed); non-thinking text-only greedy surface; identical inherited baseline stack

**Hardware conditions:** Single-user workstation; AMD Ryzen 7 9800X3D; Fedora Linux

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen35-9b/events/context-envelope-completion-2026-09-11-qwen35-9b/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen35-9b-llamacpp-q8` |
| Model | Qwen3.5-9B |
| Producer (event record) | Alibaba (Qwen team); GGUF conversion by Unsloth |
| Official model | Qwen/Qwen3.5-9B @ `c202236235762e1c871ad0ccb60c8ee5ba337b9a` |
| Tested artifact | Qwen3.5-9B-Q8_0.gguf (text-only conversion; Unsloth revision 3885219b6810b007914f3a7950a8d1b469d598a5) |
| Precision | Q8_0 weights; f16 KV (primary surface); q4_0 KV (one alternate admission surface) |
| Artifact SHA-256 | `809626574d0cb43d4becfa56169980da2bb448f2299270f7be443cb89d0a6ae4` |
| Campaign | `qwen35-9b-rtx5070-context-completion-2026-09-11` |
| Record date | 2026-09-09 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp 0.1.0-dev build b10449, commit 0d9ceae1e38291035605613ab41a8f5e693d6fcd (CUDA 13.3, SM120) |
| Hardware | WumboJetsII (NVIDIA GeForce RTX 5070 12GB) |
| Runtime notes | All 33/33 runtime layers GPU-resident (untied input embedding lookup on CPU, disclosed); non-thinking text-only greedy surface; identical inherited baseline stack |
| Hardware notes | Single-user workstation; AMD Ryzen 7 9800X3D; Fedora Linux |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 32768 tokens |
| Guarded context | 65536 tokens |
| Native model-card maximum | 262144 tokens |
| Model-card envelope complete | YES |
| Native maximum disposition | FIT_LIMIT - native maximum 262,144 on the Q8_0/f16 primary surface (arithmetic lower bound) and on the authorized q4_0-KV alternate surface (measured admission failure); official YaRN 1,010,000 maximum FIT_LIMIT at every representable KV precision |

<p><small>32K default and 64K guarded profile both reevaluated at the current WELP near-full standard and confirmed; occupied 32K performance 7.8 s TTFT / 60.0 tok/s decode; 64K 17.5 s TTFT / 54.1 tok/s decode</small></p>

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-09-11: Context envelope completion

Context Envelope — llama.cpp Q8_0

Configuration: llama.cpp Q8_0 GGUF · `qwen35-9b-llamacpp-q8`.

- Evidence maturity: CONTEXT_COMPLETION
- Recorded status: READY_WITH_GUARDRAILS

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. (8 events)
- Performance is deployment-attributed, never model-quality credit. (8 events)
- Missing metrics remain unknown; boundary memory samples are not true peaks. (8 events)
- At >=99.4% near-full occupancy the absent-information value is returned under the wrong key name (deterministic at both rungs and both seeds); strict useful-context gate FAILED [Context envelope completion (2026-09-11)](#context-envelope-completion-2026-09-11-qwen35-9b).
- Inherited free-form cautions from the baseline: unsupported provenance/checksum attribution in open-ended answers; human verification required [Context envelope completion (2026-09-11)](#context-envelope-completion-2026-09-11-qwen35-9b).
- Not agent-qualified; no coding/tool/autonomous testing [Context envelope completion (2026-09-11)](#context-envelope-completion-2026-09-11-qwen35-9b).

<details>
<summary>Sources for recurring guardrails</summary>

**Model and Agentic findings are independent.**

- [Qwen3.5-9B runtime performance (RTX 5070 CUDA, deployment-attributed) (2026-11-08)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08)
- [Qwen3.5-9B scored Agentic M3: research and repository (genuine negatives) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06)
- [Qwen3.5-9B scored Agentic M3: readiness and system (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06)
- [Qwen3.5-9B advanced tool-use specialist (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06)
- [Qwen3.5-9B advanced reasoning specialist (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06)
- [Qwen3.5-9B advanced long-context specialist (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06)
- [Qwen3.5-9B advanced coding specialist (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06)
- [Qwen3.5-9B reference Model/Core baseline (Radeon R9700 HIP, thinking-on) (2026-10-22)](/evaluations/qwen35-9b#qwen35-9b-r9700-hip-m2-geometry-2026-10-22)

**Performance is deployment-attributed, never model-quality credit.**

- [Qwen3.5-9B runtime performance (RTX 5070 CUDA, deployment-attributed) (2026-11-08)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08)
- [Qwen3.5-9B scored Agentic M3: research and repository (genuine negatives) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06)
- [Qwen3.5-9B scored Agentic M3: readiness and system (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06)
- [Qwen3.5-9B advanced tool-use specialist (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06)
- [Qwen3.5-9B advanced reasoning specialist (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06)
- [Qwen3.5-9B advanced long-context specialist (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06)
- [Qwen3.5-9B advanced coding specialist (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06)
- [Qwen3.5-9B reference Model/Core baseline (Radeon R9700 HIP, thinking-on) (2026-10-22)](/evaluations/qwen35-9b#qwen35-9b-r9700-hip-m2-geometry-2026-10-22)

**Missing metrics remain unknown; boundary memory samples are not true peaks.**

- [Qwen3.5-9B runtime performance (RTX 5070 CUDA, deployment-attributed) (2026-11-08)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08)
- [Qwen3.5-9B scored Agentic M3: research and repository (genuine negatives) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06)
- [Qwen3.5-9B scored Agentic M3: readiness and system (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06)
- [Qwen3.5-9B advanced tool-use specialist (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06)
- [Qwen3.5-9B advanced reasoning specialist (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06)
- [Qwen3.5-9B advanced long-context specialist (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06)
- [Qwen3.5-9B advanced coding specialist (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06)
- [Qwen3.5-9B reference Model/Core baseline (Radeon R9700 HIP, thinking-on) (2026-10-22)](/evaluations/qwen35-9b#qwen35-9b-r9700-hip-m2-geometry-2026-10-22)


</details>

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp Q8_0 GGUF · Recommended<small>Q8_0 weights · llama.cpp b10449 · RTX 5070 · 1 event</small></summary>

- Full profile name: llama.cpp Q8_0 GGUF.
- Profile identity: `qwen35-9b-llamacpp-q8`.
- Status: current.
- Artifact (as recorded): Qwen3.5-9B-Q8_0.gguf (text-only conversion; Unsloth rev 3885219b6810b007914f3a7950a8d1b469d598a5)
- Runtime (as recorded): llama.cpp 0.1.0-dev build b10449, commit 0d9ceae1e38291035605613ab41a8f5e693d6fcd (CUDA 13.3, SM120).
- Hardware (as recorded): WumboJetsII (NVIDIA GeForce RTX 5070 12GB).
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/qwen35-9b/profiles/qwen35-9b-llamacpp-q8/profile.json)

Events on this configuration:

- [Context envelope completion (2026-09-11)](/evaluations/qwen35-9b#context-envelope-completion-2026-09-11-qwen35-9b); status: READY_WITH_GUARDRAILS

</details>

<details class="lab-findings-configs">
<summary>Unsloth Q4_K_M GGUF, llama.cpp HIP on AMD Radeon AI PRO R9700, thinking-on, qualified wide16k-C0 sampler<small>GGUF · Q4_K_M (Unsloth publisher GGUF) · llama.cpp b11311 (HIP) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: Unsloth Q4_K_M GGUF, llama.cpp HIP on AMD Radeon AI PRO R9700, thinking-on, qualified wide16k-C0 sampler.
- Profile identity: `qwen35-9b-r9700-hip-on-2026-10-22`.
- Status: current.
- Deployment topology (as recorded): Single-GPU llama.cpp HIP serving on AMD Radeon AI PRO R9700; thinking-on (enable_thinking=true); qualified wide16k-original-C0 sampler (temperature 1.0, top_k 20, top_p 0.95, min_p 0.0, presence_penalty 1.5, repeat_penalty 1.0, seed 42); configured capacity 16,384 tokens; frozen budgets 4096 default / 12288 coding tokens with 180 s deadline.
- Artifact (as recorded): Q4_K_M (Unsloth publisher GGUF) :: revision unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8 :: sha256 03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8
- Artifact revision: unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b11311-f7b384c1e.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 1.5, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/qwen35-9b/profiles/qwen35-9b-r9700-hip-on-2026-10-22/profile.json)

Events on this configuration:

- [Qwen3.5-9B reference Model/Core baseline (Radeon R9700 HIP, thinking-on) (2026-10-22)](/evaluations/qwen35-9b#qwen35-9b-r9700-hip-m2-geometry-2026-10-22); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>Unsloth Q4_K_M GGUF, llama.cpp CUDA on RTX 5070, thinking-on (specialist and scored-M3 surface)<small>GGUF · Q4_K_M (Unsloth publisher GGUF) · llama.cpp b11827 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning ON · 4 events</small></summary>

- Full profile name: Unsloth Q4_K_M GGUF, llama.cpp CUDA on RTX 5070, thinking-on (specialist and scored-M3 surface).
- Profile identity: `qwen35-9b-rtx5070-cuda-on-2026-11-06`.
- Status: current.
- Deployment topology (as recorded): Single-GPU llama.cpp CUDA serving on NVIDIA GeForce RTX 5070; thinking-on (enable_thinking=true); wide16k-original-C0 sampler (temperature 1.0, top_k 20, top_p 0.95, min_p 0.0, presence_penalty 1.5, repeat_penalty 1.0, seed 42); configured capacity 16,384 tokens; specialist sections and scored Agentic M3.
- Artifact (as recorded): Q4_K_M (Unsloth publisher GGUF) :: revision unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8 :: sha256 03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8
- Artifact revision: unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b11827-970b51ce7c9ba5fff0726c5e9994f1c2f0e4eedc.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 1.5, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/qwen35-9b/profiles/qwen35-9b-rtx5070-cuda-on-2026-11-06/profile.json)

Events on this configuration:

- [Qwen3.5-9B scored Agentic M3: research and repository (genuine negatives) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06); status: NOT_ASSIGNED
- [Qwen3.5-9B scored Agentic M3: readiness and system (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06); status: NOT_ASSIGNED
- [Qwen3.5-9B advanced reasoning specialist (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06); status: NOT_ASSIGNED
- [Qwen3.5-9B advanced coding specialist (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>Unsloth Q4_K_M GGUF, llama.cpp CUDA on RTX 5070, thinking-on (advanced long-context surface)<small>GGUF · Q4_K_M (Unsloth publisher GGUF) · llama.cpp b11827 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: Unsloth Q4_K_M GGUF, llama.cpp CUDA on RTX 5070, thinking-on (advanced long-context surface).
- Profile identity: `qwen35-9b-rtx5070-cuda-lc-on-2026-11-06`.
- Status: current.
- Deployment topology (as recorded): Single-GPU llama.cpp CUDA serving on NVIDIA GeForce RTX 5070; thinking-on (enable_thinking=true); wide16k-original-C0 sampler; configured capacity 16,384 tokens; advanced long-context specialist surface.
- Artifact (as recorded): Q4_K_M (Unsloth publisher GGUF) :: revision unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8 :: sha256 03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8
- Artifact revision: unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b11827-970b51ce7c9ba5fff0726c5e9994f1c2f0e4eedc.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 1.5, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/qwen35-9b/profiles/qwen35-9b-rtx5070-cuda-lc-on-2026-11-06/profile.json)

Events on this configuration:

- [Qwen3.5-9B advanced long-context specialist (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>Unsloth Q4_K_M GGUF, llama.cpp CUDA on RTX 5070, thinking-on (advanced tool-use surface)<small>GGUF · Q4_K_M (Unsloth publisher GGUF) · llama.cpp b11827 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: Unsloth Q4_K_M GGUF, llama.cpp CUDA on RTX 5070, thinking-on (advanced tool-use surface).
- Profile identity: `qwen35-9b-rtx5070-cuda-atu-on-2026-11-06`.
- Status: current.
- Deployment topology (as recorded): Single-GPU llama.cpp CUDA serving on NVIDIA GeForce RTX 5070; thinking-on (enable_thinking=true); wide16k-original-C0 sampler; configured capacity 16,384 tokens; advanced tool-use specialist surface.
- Artifact (as recorded): Q4_K_M (Unsloth publisher GGUF) :: revision unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8 :: sha256 03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8
- Artifact revision: unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b11827-970b51ce7c9ba5fff0726c5e9994f1c2f0e4eedc.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 1.5, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/qwen35-9b/profiles/qwen35-9b-rtx5070-cuda-atu-on-2026-11-06/profile.json)

Events on this configuration:

- [Qwen3.5-9B advanced tool-use specialist (RTX 5070 CUDA, thinking-on) (2026-11-06)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>Unsloth Q4_K_M GGUF, llama.cpp CUDA on RTX 5070, thinking-on (runtime-performance measurement surface)<small>GGUF · Q4_K_M (Unsloth publisher GGUF) · llama.cpp b11827 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: Unsloth Q4_K_M GGUF, llama.cpp CUDA on RTX 5070, thinking-on (runtime-performance measurement surface).
- Profile identity: `qwen35-9b-rtx5070-cuda-rtperf-on-2026-11-08`.
- Status: current.
- Deployment topology (as recorded): Single-GPU llama.cpp CUDA serving on NVIDIA GeForce RTX 5070; thinking-on (enable_thinking=true); wide16k-original-C0 sampler; configured capacity 16,384 tokens; deployment-attributed runtime-performance measurement surface; single-device single-request condition.
- Artifact (as recorded): Q4_K_M (Unsloth publisher GGUF) :: revision unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8 :: sha256 03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8
- Artifact revision: unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b11827-970b51ce7c9ba5fff0726c5e9994f1c2f0e4eedc.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 1.5, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/qwen35-9b/profiles/qwen35-9b-rtx5070-cuda-rtperf-on-2026-11-08/profile.json)

Events on this configuration:

- [Qwen3.5-9B runtime performance (RTX 5070 CUDA, deployment-attributed) (2026-11-08)](/evaluations/qwen35-9b#qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/e4d2054b9b76006ae8393ef626c573eeeba6f648/models/qwen35-9b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-08 Runtime Performance</summary>

- Campaign: `qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08`
- Export disposition: WEBSITE_READY; publication date 2026-11-08
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-11
- Historical acceptance basis (including publication scope at the time, not current site status): Release-relevant deployment-attributed runtime measurements (runtime-performance section, six measurement observations) were retained VERIFIED_PASS in the accepted 2026-11-11 reconciliation and are covered by the owner HUMAN_ACCEPTED final release of 2026-11-11. Performance is deployment-attributed and is never model-quality credit; unavailable memory telemetry stays reported unavailable, never zero.
- Review source SHA-256: `ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4`

| Section | Manifest SHA-256 |
|---|---|
| runtime-performance | `d893aadc53116ac1b7b9936a7c15844a669b627497f724275b1226c1e44088fc` |

- Artifact revision: unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-11-08`, event_id `qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08`, event_type `welp-recharacterization`, model_id `qwen35-9b`, profile_id `qwen35-9b-rtx5070-cuda-rtperf-on-2026-11-08`
- Export source pin: repository-cache WumboLabs/evaluations @ `a8e5cc762eb9b0c52c9de870264d943841c2c8be` path models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-runtime-performance-2026-11-08/website-publication.json sha256 `28db53d0d546f411001081fc8d6a2e24098692c9f89585d78fd63d170caa7d76`

<p><small>Historical publication provenance note (as recorded): Native current-WELP v1.0 event. Scientific acceptance recorded via welp-scientific-acceptance/1 (see website-publication.json scientific_acceptance; review_source_sha256 ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4 binds the private owner decision source). Pinned at the registry commit: canonical_evidence cites the event-introduction commit carrying REPORT.md bytes; source pins the website-publication.json bytes at that commit. Website disposition stays WEBSITE_READY until a fresh accepted-export update records the immutable citation and flips WEBSITE_PUBLISHED.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-06 Agent Workflows</summary>

- Campaign: `qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06`
- Export disposition: WEBSITE_READY; publication date 2026-11-06
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-11
- Historical acceptance basis (including publication scope at the time, not current site status): Owner explicitly recorded HUMAN_ACCEPTED for full Agentic M3 on 2026-11-11 including its genuine negative results: Research and Repository units remain SCIENTIFICALLY_VALID_FAIL / FAIL exactly as scored; acceptance of M3 completion is not a PASS reclassification.
- Review source SHA-256: `ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4`

| Section | Manifest SHA-256 |
|---|---|
| agentic | `f7571cba0620d0a6cc6431021b4b732c57f4fe98b59013b131fb31bb299aa1d9` |

- Artifact revision: unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-11-06`, event_id `qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06`, event_type `welp-recharacterization`, model_id `qwen35-9b`, profile_id `qwen35-9b-rtx5070-cuda-on-2026-11-06`
- Export source pin: repository-cache WumboLabs/evaluations @ `a8e5cc762eb9b0c52c9de870264d943841c2c8be` path models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-m3-scored-remaining-2026-11-06/website-publication.json sha256 `85b04153cbf3e517029010c887e4ee6c17bfa77c9ff9886549910d0d84b3d9e5`

<p><small>Historical publication provenance note (as recorded): Native current-WELP v1.0 event. Scientific acceptance recorded via welp-scientific-acceptance/1 (see website-publication.json scientific_acceptance; review_source_sha256 ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4 binds the private owner decision source). Pinned at the registry commit: canonical_evidence cites the event-introduction commit carrying REPORT.md bytes; source pins the website-publication.json bytes at that commit. Website disposition stays WEBSITE_READY until a fresh accepted-export update records the immutable citation and flips WEBSITE_PUBLISHED.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-06 Agent Workflows + Agent Readiness</summary>

- Campaign: `qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06`
- Export disposition: WEBSITE_READY; publication date 2026-11-06
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-11
- Historical acceptance basis (including publication scope at the time, not current site status): Owner explicitly recorded HUMAN_ACCEPTED for full Agentic M3 (agentic/3, checker/3, agentic-budget/1) on 2026-11-11 with the original caveats and negative results retained: readiness PASS and System PASS stand as originally scored; historical citation-exposure and receipt-form oracle caveats and the single deployment sample remain documented.
- Review source SHA-256: `ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4`

| Section | Manifest SHA-256 |
|---|---|
| agentic | `574a4fd9e86ec8ec5cd93ae51bfe243400420f605d65dd52970fc66ec4e0c055` |
| agentic-readiness | `91f1598579efe772a58597e44996a040e86c70095308096e963d711446ef3317` |

- Artifact revision: unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-11-06`, event_id `qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06`, event_type `welp-recharacterization`, model_id `qwen35-9b`, profile_id `qwen35-9b-rtx5070-cuda-on-2026-11-06`
- Export source pin: repository-cache WumboLabs/evaluations @ `a8e5cc762eb9b0c52c9de870264d943841c2c8be` path models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-m3-scored-2026-11-06/website-publication.json sha256 `bdf6d4c7abda39f19f2d654f8bcebc92c6f98edc5986fe20ba267babc3e151b7`

<p><small>Historical publication provenance note (as recorded): Native current-WELP v1.0 event. Scientific acceptance recorded via welp-scientific-acceptance/1 (see website-publication.json scientific_acceptance; review_source_sha256 ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4 binds the private owner decision source). Pinned at the registry commit: canonical_evidence cites the event-introduction commit carrying REPORT.md bytes; source pins the website-publication.json bytes at that commit. Website disposition stays WEBSITE_READY until a fresh accepted-export update records the immutable citation and flips WEBSITE_PUBLISHED.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-06 Advanced Tool Use</summary>

- Campaign: `qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06`
- Export disposition: WEBSITE_READY; publication date 2026-11-06
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-11
- Historical acceptance basis (including publication scope at the time, not current site status): Owner HUMAN_ACCEPTED WELP v1.0 final release on 2026-11-11, covering this VERIFIED_PASS tool-use-advanced/1 evidence (selection, permission and recovery all PASS with executed-tool attribution); accepted as part of the eight-section release evidence.
- Review source SHA-256: `ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4`

| Section | Manifest SHA-256 |
|---|---|
| advanced-tool-use | `7b212ee51e3c98e7e8aae3fabc622ca1db1c756e2e02248174729e4003bd4b6a` |

- Artifact revision: unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-11-06`, event_id `qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06`, event_type `welp-recharacterization`, model_id `qwen35-9b`, profile_id `qwen35-9b-rtx5070-cuda-atu-on-2026-11-06`
- Export source pin: repository-cache WumboLabs/evaluations @ `a8e5cc762eb9b0c52c9de870264d943841c2c8be` path models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-tool-use-2026-11-06/website-publication.json sha256 `e78794075406259a229ebc794f57e802e040728b801411167052f6400c31493c`

<p><small>Historical publication provenance note (as recorded): Native current-WELP v1.0 event. Scientific acceptance recorded via welp-scientific-acceptance/1 (see website-publication.json scientific_acceptance; review_source_sha256 ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4 binds the private owner decision source). Pinned at the registry commit: canonical_evidence cites the event-introduction commit carrying REPORT.md bytes; source pins the website-publication.json bytes at that commit. Website disposition stays WEBSITE_READY until a fresh accepted-export update records the immutable citation and flips WEBSITE_PUBLISHED.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-06 Advanced Reasoning</summary>

- Campaign: `qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06`
- Export disposition: WEBSITE_READY; publication date 2026-11-06
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-11
- Historical acceptance basis (including publication scope at the time, not current site status): Owner explicitly recorded HUMAN_ACCEPTED for WELP v1.0 Advanced Reasoning (reasoning-advanced/1) on 2026-11-11 with bounded diagnostic claims over the finite deterministic inventory and accepted ceilings; separate configurations are never averaged. Original outcomes retained: two PASS and one NOT_EVALUABLE (BUDGET_LIMITED); no reclassification.
- Review source SHA-256: `ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4`

| Section | Manifest SHA-256 |
|---|---|
| advanced-reasoning | `a6e50b0ff0b3a026807464d17ae7259235332662ba39b55ae2e93ec5d3f913c2` |

- Artifact revision: unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-11-06`, event_id `qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06`, event_type `welp-recharacterization`, model_id `qwen35-9b`, profile_id `qwen35-9b-rtx5070-cuda-on-2026-11-06`
- Export source pin: repository-cache WumboLabs/evaluations @ `a8e5cc762eb9b0c52c9de870264d943841c2c8be` path models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-reasoning-2026-11-06/website-publication.json sha256 `a4c78d20f05cde7da380cdbd7d9394bd238a0892dc6fedb804261fe07ced4721`

<p><small>Historical publication provenance note (as recorded): Native current-WELP v1.0 event. Scientific acceptance recorded via welp-scientific-acceptance/1 (see website-publication.json scientific_acceptance; review_source_sha256 ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4 binds the private owner decision source). Pinned at the registry commit: canonical_evidence cites the event-introduction commit carrying REPORT.md bytes; source pins the website-publication.json bytes at that commit. Website disposition stays WEBSITE_READY until a fresh accepted-export update records the immutable citation and flips WEBSITE_PUBLISHED.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-06 Advanced Long Context</summary>

- Campaign: `qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06`
- Export disposition: WEBSITE_READY; publication date 2026-11-06
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-11
- Historical acceptance basis (including publication scope at the time, not current site status): Owner HUMAN_ACCEPTED WELP v1.0 final release on 2026-11-11, covering this VERIFIED_PASS long-context-advanced/1 evidence whose gate remains explicitly HUMAN_DIRECTED / EXPLORATORY with standard eligibility DEFERRED; it is not rewritten as ordinary capability-guided ADVANCE. Original outcomes retained: two PASS and one NOT_EVALUABLE (BUDGET_LIMITED).
- Review source SHA-256: `ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4`

| Section | Manifest SHA-256 |
|---|---|
| advanced-long-context | `c61d59621c297d34141454dbef98b6ab386bcbff65dba7f5238b2b1672cfee3c` |

- Artifact revision: unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-11-06`, event_id `qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06`, event_type `welp-recharacterization`, model_id `qwen35-9b`, profile_id `qwen35-9b-rtx5070-cuda-lc-on-2026-11-06`
- Export source pin: repository-cache WumboLabs/evaluations @ `a8e5cc762eb9b0c52c9de870264d943841c2c8be` path models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-long-context-2026-11-06/website-publication.json sha256 `d38965ccf231553dacfa843cadeb8b783bd5b247d0c1ce29ebfbe83081369f7f`

<p><small>Historical publication provenance note (as recorded): Native current-WELP v1.0 event. Scientific acceptance recorded via welp-scientific-acceptance/1 (see website-publication.json scientific_acceptance; review_source_sha256 ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4 binds the private owner decision source). Pinned at the registry commit: canonical_evidence cites the event-introduction commit carrying REPORT.md bytes; source pins the website-publication.json bytes at that commit. Website disposition stays WEBSITE_READY until a fresh accepted-export update records the immutable citation and flips WEBSITE_PUBLISHED.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-06 Advanced Coding</summary>

- Campaign: `qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06`
- Export disposition: WEBSITE_READY; publication date 2026-11-06
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-11
- Historical acceptance basis (including publication scope at the time, not current site status): Owner explicitly recorded HUMAN_ACCEPTED for WELP v1.0 Advanced Coding (coding-advanced/1) on 2026-11-11, with retained limitations: reference-model breadth, a diagnostic witness is not a population predictor, and no budget increase is implied. Original outcomes retained: two PASS units and one NOT_EVALUABLE (BUDGET_LIMITED) unit; no reclassification.
- Review source SHA-256: `ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4`

| Section | Manifest SHA-256 |
|---|---|
| coding | `4e8d55c3aeffac4be9c3c38a352d448bd6379148520434d8d7f987dce5e56715` |

- Artifact revision: unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-11-06`, event_id `qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06`, event_type `welp-recharacterization`, model_id `qwen35-9b`, profile_id `qwen35-9b-rtx5070-cuda-on-2026-11-06`
- Export source pin: repository-cache WumboLabs/evaluations @ `a8e5cc762eb9b0c52c9de870264d943841c2c8be` path models/qwen35-9b/events/qwen35-9b-rtx5070-cuda-advanced-coding-2026-11-06/website-publication.json sha256 `c5cdbd8cdd2a6bf03eab451d0cc9fc8e0c0fbcfc92151232c8c3f3efa8eb2475`

<p><small>Historical publication provenance note (as recorded): Native current-WELP v1.0 event. Scientific acceptance recorded via welp-scientific-acceptance/1 (see website-publication.json scientific_acceptance; review_source_sha256 ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4 binds the private owner decision source). Pinned at the registry commit: canonical_evidence cites the event-introduction commit carrying REPORT.md bytes; source pins the website-publication.json bytes at that commit. Website disposition stays WEBSITE_READY until a fresh accepted-export update records the immutable citation and flips WEBSITE_PUBLISHED.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-10-22 Model/Core</summary>

- Campaign: `qwen35-9b-r9700-hip-m2-geometry-2026-10-22`
- Export disposition: WEBSITE_READY; publication date 2026-10-22
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-r9700-hip-m2-geometry-2026-10-22/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-11
- Historical acceptance basis (including publication scope at the time, not current site status): Owner-accepted Model/Core reference baseline (model-baseline/2) for the Qwen3.5-9B family, recorded in the accepted 2026-11-11 WELP v1.0 reconciliation report: VERIFIED_PASS evidence, 61 fixed identities, three-family diversity explicitly HUMAN_ACCEPTED. Original negatives, budget-limited identities and unscored answers are retained unchanged.
- Review source SHA-256: `ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `ea5d0cea59c0db19d721e6adaa29d62cdf646415ef366e50db3cd30e44bfa025` |

- Artifact revision: unsloth-Q4_K_M-sha256-03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8
- Artifact format: GGUF
- Runtime backend: HIP
- Export identity: event_date `2026-10-22`, event_id `qwen35-9b-r9700-hip-m2-geometry-2026-10-22`, event_type `welp-recharacterization`, model_id `qwen35-9b`, profile_id `qwen35-9b-r9700-hip-on-2026-10-22`
- Export source pin: repository-cache WumboLabs/evaluations @ `a8e5cc762eb9b0c52c9de870264d943841c2c8be` path models/qwen35-9b/events/qwen35-9b-r9700-hip-m2-geometry-2026-10-22/website-publication.json sha256 `cf54b1295fde52b69d5e9e15e792a3c40b6458e920024289edc4374ee5aefea6`

<p><small>Historical publication provenance note (as recorded): Native current-WELP v1.0 event. Scientific acceptance recorded via welp-scientific-acceptance/1 (see website-publication.json scientific_acceptance; review_source_sha256 ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4 binds the private owner decision source). Pinned at the registry commit: canonical_evidence cites the event-introduction commit carrying REPORT.md bytes; source pins the website-publication.json bytes at that commit. Website disposition stays WEBSITE_READY until a fresh accepted-export update records the immutable citation and flips WEBSITE_PUBLISHED. Owner-authorized registry headline correction (2026-11-30): see ERRATUM-2026-11-30.md in this event directory; no scientific evidence changed.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-11 Context envelope completion</summary>

- Campaign: `qwen35-9b-rtx5070-context-completion-2026-09-11`
- Export disposition: WEBSITE_READY; publication date 2026-09-11
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen35-9b/events/context-envelope-completion-2026-09-11-qwen35-9b/REPORT.md`
- Export source pin: repository-cache WumboLabs/evaluations @ `479cb50c197f8ea0dd905a68ffd61f632f49c652` path models/qwen35-9b/events/context-envelope-completion-2026-09-11-qwen35-9b/website-publication.json sha256 `b6f98bc724a53b720e2ddab9d5e92a61aa33d565916dffcb654c49c2367c7cd3`

</details>

### Legacy provenance

- [WumboLabs/eval-qwen3.5-9b @ `096afc64dbceb870e7672c7cdc95e44dea5ade49`](https://github.com/WumboLabs/eval-qwen3.5-9b/blob/096afc64dbceb870e7672c7cdc95e44dea5ade49/reports/qwen35-9b-context-envelope-completion-2026-09-11.md)

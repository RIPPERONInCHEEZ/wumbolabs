+++
title = "Gemma 4 31B IT"
description = "Tested configurations, results, and original evidence for Gemma 4 31B IT."
template = "lab_model.html"
weight = 26

[extra]
kind = "model"
model_id = "gemma-4-31b-it"
vendor = "Google"
findings_first = true
catalog_artifact = "GGUF · Q5_K_M"
catalog_profile_id = "gemma-4-31b-it-r9700-vulkan-off-2026-11-27"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-11-27
opening_condition = "Q5_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning off"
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

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>47</strong> PASS</li><li class="is-fail"><strong>12</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:47"></span><span class="is-fail" style="flex-grow:12"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#gemma-4-31b-it-r9700-vulkan-off-2026-11-27">2026-11-27 event</a> · Q5_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning off</p>

</article>

<article class="evaluation-finding">

### Corrective Advanced Coding {#corrective-advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#gemma-4-31b-it-r9700-vulkan-off-2026-11-27">2026-11-27 event</a> · Q5_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning off</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 47 PASS · 12 FAIL</span><span class="lab-chart-source">2026-11-27 · Q5_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning off</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="6" height="10"/><rect class="lab-bar-fail" x="6" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>6</b> PASS · <b>2</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>2</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="17" height="10"/><rect class="lab-bar-fail" x="17" width="3" height="10"/></svg></span><span class="lab-cap-count"><b>17</b> PASS · <b>3</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="0" height="10"/><rect class="lab-bar-fail" x="0" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>0</b> PASS · <b>2</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>2</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-11-27 · Q5_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning off**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 32 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>24.13–24.3 tok/s</dd>
<dt>Substantial workload · 3,632 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>23.06–23.1 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 32 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.1865–0.2458 s</dd>
<dt>Substantial workload · 3,632 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>4.825–4.849 s</dd>
</dl></div>
</div>

[View the full measurements](#gemma-4-31b-it-r9700-vulkan-off-2026-11-27-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

All six controlled Family A context checks passed; both Multi-Document checks failed. The 16,384-token configured capacity is not a validated useful-context default.

<p class="evaluation-card-source"><a href="#gemma-4-31b-it-r9700-vulkan-off-2026-11-27">2026-11-27 event</a> · Q5_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning off</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="gemma-4-31b-it-r9700-vulkan-off-2026-11-27">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-27">2026-11-27</time>
<h3><a href="#gemma-4-31b-it-r9700-vulkan-off-2026-11-27">Model/Core + Corrective Advanced Coding</a></h3>
<p class="evaluation-condition">Q5_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning off</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 47 PASS · 12 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Context 2 FAIL · Instruction following 1 FAIL · Reasoning 2 FAIL · Reliability 3 FAIL · Structured output 2 FAIL · Tool use 2 FAIL</li>
<li><strong>Corrective Advanced Coding:</strong> 3 PASS · 3 recorded</li>
<li class="evaluation-brief-note">All six controlled Family A context checks passed; both Multi-Document checks failed. The 16,384-token configured capacity is not a validated useful-context default.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/d6aa6cecea86ed619d04927bc8017ae0ebded296/models/gemma-4-31b-it/events/gemma-4-31b-it-r9700-vulkan-off-2026-11-27/REPORT.md">Original report</a>
<a href="#gemma-4-31b-it-r9700-vulkan-off-2026-11-27-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="gemma-4-31b-it-r9700-vulkan-off-2026-11-27-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Corrective Advanced Coding (2026-11-27). Event: gemma-4-31b-it-r9700-vulkan-off-2026-11-27. Configuration: gemma-4-31b-it-r9700-vulkan-off-2026-11-27. Original evidence: https://github.com/WumboLabs/evaluations/blob/d6aa6cecea86ed619d04927bc8017ae0ebded296/models/gemma-4-31b-it/events/gemma-4-31b-it-r9700-vulkan-off-2026-11-27/REPORT.md.</p>
<p><a href="#gemma-4-31b-it-r9700-vulkan-off-2026-11-27" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

#### Section results

##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>47</strong> PASS</li><li class="is-fail"><strong>12</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:47"></span><span class="is-fail" style="flex-grow:12"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 49 PASS, 12 FAIL.

**Negative or limited outcomes:** 12 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `context-multidocument-v2-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v2-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `multi-turn-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-schema-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-semantics-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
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
| reliability | 17 | 3 | 20 | 20 | COMPLETE |
| structured_output | 0 | 2 | 2 | 2 | COMPLETE |
| tool_use | 1 | 2 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **23.45 GiB** (25,181,552,640 bytes).


<a id="gemma-4-31b-it-r9700-vulkan-off-2026-11-27-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-11-27 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">24.13–24.3 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:60.331825037707%;--plot-width:0.428160865976%"></b><i style="--plot-x:60.759985903683%;--plot-y:25.000000000000%"></i><i style="--plot-x:60.331825037707%;--plot-y:50.000000000000%"></i><i style="--plot-x:60.579625860231%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,632 input tokens</span><span class="lab-repeat-value">23.06–23.1 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:57.659486138660%;--plot-width:0.095908215173%"></b><i style="--plot-x:57.659486138660%;--plot-y:25.000000000000%"></i><i style="--plot-x:57.730720825780%;--plot-y:50.000000000000%"></i><i style="--plot-x:57.755394353833%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>10</span><span>20</span><span>30</span><span>40</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-11-27 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">0.1865–0.2458 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:2.331343575133%;--plot-width:0.740956424852%"></b><i style="--plot-x:3.072299999985%;--plot-y:25.000000000000%"></i><i style="--plot-x:2.339644287713%;--plot-y:50.000000000000%"></i><i style="--plot-x:2.331343575133%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,632 input tokens</span><span class="lab-repeat-value">4.825–4.849 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:60.313837324793%;--plot-width:0.302043050033%"></b><i style="--plot-x:60.313837324793%;--plot-y:25.000000000000%"></i><i style="--plot-x:60.615880374826%;--plot-y:50.000000000000%"></i><i style="--plot-x:60.483077787649%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2</span><span>4</span><span>6</span><span>8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-11-27 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">131.5–173.4 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:16.438108466859%;--plot-width:5.237878874365%"></b><i style="--plot-x:16.438108466859%;--plot-y:25.000000000000%"></i><i style="--plot-x:21.613093211868%;--plot-y:50.000000000000%"></i><i style="--plot-x:21.675987341223%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,632 input tokens</span><span class="lab-repeat-value">750.3–753.8 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:93.781346518357%;--plot-width:0.441544995398%"></b><i style="--plot-x:94.222891513755%;--plot-y:25.000000000000%"></i><i style="--plot-x:93.781346518357%;--plot-y:50.000000000000%"></i><i style="--plot-x:93.973620735300%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>200</span><span>400</span><span>600</span><span>800</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 32 input tokens</strong> (Native timing): 24.303994361473308, 24.132730015082956, 24.231850344092276 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,632 input tokens</strong> (Native timing): 23.063794455463814, 23.092288330312094, 23.10215774153306 tok/s</li>
<li><strong>Time to first token · Short workload · 32 input tokens</strong> (Recorded TTFT): 0.24578399999882095, 0.18717154301702976, 0.1865074860106688 s</li>
<li><strong>Time to first token · Substantial workload · 3,632 input tokens</strong> (Recorded TTFT): 4.825106985983439, 4.849270429986063, 4.838646223011892 s</li>
<li><strong>Prompt processing · Short workload · 32 input tokens</strong> (Native prefill): 131.50486773486975, 172.904745694942, 173.40789872978715 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,632 input tokens</strong> (Native prefill): 753.7831321100407, 750.2507721468576, 751.7889658824009 tok/s</li>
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


<a id="gemma-4-31b-it-r9700-vulkan-off-2026-11-27-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

<details>
<summary>Original narrative and provenance</summary>

#### Gemma 4 31B IT: Model/Core and corrective Advanced Coding

**HUMAN_ACCEPTED scope: the Model/Core baseline (`model-baseline/2`) and the corrective Advanced Coding section (`coding-advanced/2`) of this event.** One tested configuration; not production readiness.

##### Model/Core baseline (model-baseline/2)

The complete baseline covers 61 identities: **49 PASS, 12 FAIL, 0 BUDGET_LIMITED** across 59 capability checks, plus two separate performance workloads. These counts are task outcomes, not a composite score. All six controlled Family A context checks passed; both Multi-Document checks failed (requested values partly correct, but replies attributed the conflicting replica count to the wrong document). The configured 16,384-token serving capacity is not a validated useful-context default.

Recorded FAIL identities, retained unchanged: `context-multidocument-v2-6144-seed-42`, `context-multidocument-v2-8192-seed-42`, `evidence-xid`, `linux-diagnosis-stale-config-bind-failure`, `linux-diagnosis-startup-invalid-config`, `multi-turn-correction-01`, `strict-extract-09`, `strict-limit-05`, `structured-schema-01`, `structured-semantics-01`, `tool-recovery-01`, `tool-selection-01`.

##### Corrective Advanced Coding (coding-advanced/2)

Three units, all PASS (`advanced-module-01`, `advanced-repair-supplied-01`, `advanced-repair-multi-01`), with offline replay verification reproducing all three outcomes under sandbox-executed frozen oracles. This is an independent corrective event against the corrected `/2` construct; it publishes no score for the deferred historical `/1` sections of other models.

##### Reconciliation and deployment scope

No campaign-specific reconciliation applies to this campaign. The two Batch 04 reconciliations explicitly accepted by the same owner decision concern the Qwen/Nanbeige provenance record (`da7e6ab7b983a0b02e9857d3ef3d293bed3ede92eb64e30c62450c1db158a138`) and the Devstral blinded-review record (`4e3715b1b5f508ab13b639923a6e916f7bca2a0760b3a77d12e9410a4d017384`); their limitations are disclosed on those events.

The deployment uses FlashAttention on, tied to this model's separately functionally admitted Vulkan deployment. That is a model-specific result, not a general FlashAttention kernel qualification, and must not be generalized.

##### Identity and deployment

- Event: `gemma-4-31b-it-r9700-vulkan-off-2026-11-27` (the `off` in the identifier refers to the native reasoning arm). Profile: `gemma-4-31b-it-r9700-vulkan-off-2026-11-27`, revision `a93702f29e52b6893d74743d337e4f9149eb4126e3f2b27845c760d16acb18b4`.
- Tested [GGUF artifact](https://huggingface.co/bartowski/google_gemma-4-31B-it-GGUF/tree/619aca7589c72be65dd968de8602ad23d68b5c14): Q5_K_M, 22,608,877,920 bytes, SHA-256 `9f6882d4780880c96f2292c7daf5d5f18fa7e3678cecc47fc22649e93ce6f693`. Upstream `google/gemma-4-31B-it` revision `842da3794eaa0b77d5f08bae87a17459d91ff475` (EXTERNAL_REPORTED identity).
- AMD Radeon AI PRO R9700, Vulkan, llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7` (FlashAttention on, model-specific deployment), native reasoning arm OFF (thinking disabled), temperature 1.0, top-p 0.95, top-k 64.
- Accepted section manifests: baseline `e419e1d72fb23155885f295b0e57fad8b0f008661b8e24ea8f432f47dd3efc4f` (report `2784cd2fdd595f47bfca63b2867650be6b011050ffdfe89540c5c95fee8a95d9`); coding `e2b759e5d8d8cebc470969cbc44dba63b6c0b3e1ebd1b9db842e39373b46ad00` (report `2279a88bfcf68b8d40ff1e92f25bded18cbed9549509723dff4afd3a81e590cb`). Owner acceptance 2026-11-28 UTC.

The accompanying structured export, `website-publication.json`, retains every original baseline row including all FAILs, workload measurements, exact deployment conditions, and acceptance bindings. Original local evidence governs scientific conflicts.

</details>

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/92906a38562272c0824bdd4a5e7118811d7a5b9b/models/gemma-4-31b-it/events/gemma-4-31b-it-r9700-vulkan-off-2026-11-27/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-27: Gemma 4 31B IT: Model/Core and corrective Advanced Coding

HUMAN_ACCEPTED baseline and corrective Advanced Coding; model-specific Vulkan FlashAttention-on deployment

Configuration: Q5_K_M: llama.cpp / AMD Radeon AI PRO R9700 Vulkan, reasoning OFF (thinking disabled), FlashAttention on (model-specific) · `gemma-4-31b-it-r9700-vulkan-off-2026-11-27`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Gemma 4 31B IT: Model/Core and corrective Advanced Coding (2026-11-27)](#gemma-4-31b-it-r9700-vulkan-off-2026-11-27).
- Performance is deployment-attributed, never model-quality credit. [Gemma 4 31B IT: Model/Core and corrective Advanced Coding (2026-11-27)](#gemma-4-31b-it-r9700-vulkan-off-2026-11-27).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Gemma 4 31B IT: Model/Core and corrective Advanced Coding (2026-11-27)](#gemma-4-31b-it-r9700-vulkan-off-2026-11-27).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q5_K_M: llama.cpp / AMD Radeon AI PRO R9700 Vulkan, reasoning OFF (thinking disabled), FlashAttention on (model-specific)<small>GGUF · Q5_K_M · llama.cpp b12556 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning OFF · 1 event</small></summary>

- Full profile name: Q5_K_M: llama.cpp / AMD Radeon AI PRO R9700 Vulkan, reasoning OFF (thinking disabled), FlashAttention on (model-specific).
- Profile identity: `gemma-4-31b-it-r9700-vulkan-off-2026-11-27`.
- Status: current.
- Deployment topology (as recorded): llama.cpp, Vulkan, AMD Radeon AI PRO R9700, reasoning OFF (thinking disabled), FlashAttention on as a model-specific qualified deployment; configured 16384 tokens, not validation at full capacity. No serving recommendation assigned.
- Artifact (as recorded): bartowski/google_gemma-4-31B-it-GGUF; revision 619aca7589c72be65dd968de8602ad23d68b5c14; GGUF Q5_K_M; sha256 9f6882d4780880c96f2292c7daf5d5f18fa7e3678cecc47fc22649e93ce6f693
- Artifact revision: 619aca7589c72be65dd968de8602ad23d68b5c14.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 64, top_p 0.95.
- Reasoning arm: OFF.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/gemma-4-31b-it/profiles/gemma-4-31b-it-r9700-vulkan-off-2026-11-27/profile.json)

Events on this configuration:

- [Gemma 4 31B IT: Model/Core and corrective Advanced Coding (2026-11-27)](/evaluations/gemma-4-31b-it#gemma-4-31b-it-r9700-vulkan-off-2026-11-27); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/gemma-4-31b-it)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-27 Model/Core + Corrective Advanced Coding</summary>

- Campaign: `gemma-4-31b-it-r9700-vulkan-off-2026-11-27`
- Export disposition: WEBSITE_READY; publication date 2026-11-27
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/d6aa6cecea86ed619d04927bc8017ae0ebded296/models/gemma-4-31b-it/events/gemma-4-31b-it-r9700-vulkan-off-2026-11-27/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-28
- Historical acceptance basis (including publication scope at the time, not current site status): Direct owner scientific acceptance delivered 2026-11-28T12:58:44Z (UTC date 2026-11-28). HUMAN_ACCEPTED scope, this campaign only: the Model/Core baseline (model-baseline/2; 61 identities, 49 PASS, 12 FAIL, none budget-limited; all six controlled Family A context checks passed while both Multi-Document checks failed) and the corrective Advanced Coding section coding-advanced/2 (three units, three PASS, offline replay verified), on the model-specific qualified R9700 Vulkan llama.cpp b12556 deployment with the native reasoning arm OFF and FlashAttention on. That FlashAttention-on result is tied to this separately admitted model deployment; it is not a general FlashAttention kernel qualification and must not be generalized. No campaign-specific reconciliation applies to this campaign; the two Batch 04 reconciliations explicitly accepted by the same owner decision concern the Qwen/Nanbeige provenance record (da7e6ab7b983a0b02e9857d3ef3d293bed3ede92eb64e30c62450c1db158a138) and the Devstral blinded-review record (4e3715b1b5f508ab13b639923a6e916f7bca2a0760b3a77d12e9410a4d017384). Original negative results and deployment-attributed observations are retained. These are WELP unit outcomes, not a composite model score, and not general model production readiness.
- Review source SHA-256: `a76ccf29e6db88c0f415676f121d0438002bdb6511ebd37b5f6af9c5324105a2`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `e419e1d72fb23155885f295b0e57fad8b0f008661b8e24ea8f432f47dd3efc4f` |
| coding | `e2b759e5d8d8cebc470969cbc44dba63b6c0b3e1ebd1b9db842e39373b46ad00` |

- Artifact revision: 619aca7589c72be65dd968de8602ad23d68b5c14
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-11-27`, event_id `gemma-4-31b-it-r9700-vulkan-off-2026-11-27`, event_type `welp-recharacterization`, model_id `gemma-4-31b-it`, profile_id `gemma-4-31b-it-r9700-vulkan-off-2026-11-27`
- Export source pin: repository-cache WumboLabs/evaluations @ `92906a38562272c0824bdd4a5e7118811d7a5b9b` path models/gemma-4-31b-it/events/gemma-4-31b-it-r9700-vulkan-off-2026-11-27/website-publication.json sha256 `65ac9fff712b6b4d87426c784fbb464ba57ffb6b9af9064f335f663a1a931bb5`

<p><small>Historical publication provenance note (as recorded): Direct owner scientific acceptance 2026-11-28 UTC with private decision-source SHA-256 a76ccf29e6db88c0f415676f121d0438002bdb6511ebd37b5f6af9c5324105a2. All accepted outcomes retained; the two Batch 04 reconciliations are explicitly accepted and disclosed with their limitations; no execution-time source hash is claimed.</small></p>

</details>

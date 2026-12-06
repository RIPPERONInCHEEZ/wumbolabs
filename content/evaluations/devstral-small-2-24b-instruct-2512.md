+++
title = "Devstral Small 2 24B"
description = "Tested configurations, results, and original evidence for Devstral Small 2 24B."
template = "lab_model.html"
weight = 17

[extra]
kind = "model"
model_id = "devstral-small-2-24b-instruct-2512"
vendor = "Mistral AI"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "devstral-small-2-24b-instruct-2512-r9700-vulkan-not-configurable-2026-11-27"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-11-27
opening_condition = "Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable"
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

**Deployment limit:** the evaluated deployment served the artifact's embedded GGUF chat template, which differs from the current publisher-source template that injects a coding-agent system prompt. Findings apply to the artifact's embedded template as served.



## Capabilities {#evaluation-capabilities}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>40</strong> PASS</li><li class="is-fail"><strong>19</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:40"></span><span class="is-fail" style="flex-grow:19"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#devstral-r9700-vulkan-native-2026-11-27">2026-11-27 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</p>

</article>

<article class="evaluation-finding">

### Corrective Advanced Coding {#corrective-advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#devstral-r9700-vulkan-native-2026-11-27">2026-11-27 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 40 PASS · 19 FAIL</span><span class="lab-chart-source">2026-11-27 · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>1</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="6" height="10"/><rect class="lab-bar-fail" x="6" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>6</b> PASS · <b>2</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="13" height="10"/><rect class="lab-bar-fail" x="13" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>13</b> PASS · <b>2</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>4</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="13" height="10"/><rect class="lab-bar-fail" x="13" width="7" height="10"/></svg></span><span class="lab-cap-count"><b>13</b> PASS · <b>7</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="0" height="10"/><rect class="lab-bar-fail" x="0" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>0</b> PASS · <b>2</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>1</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-11-27 · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 22 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>36.02–36.4 tok/s</dd>
<dt>Substantial workload · 3,862 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>34.11–34.23 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 22 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.06535–0.0719 s</dd>
<dt>Substantial workload · 3,862 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>3.37–3.517 s</dd>
</dl></div>
</div>

[View the full measurements](#devstral-r9700-vulkan-native-2026-11-27-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

All six controlled Family A context checks passed; both Multi-Document checks failed. The 16,384-token configured capacity is not a validated useful-context default.

<p class="evaluation-card-source"><a href="#devstral-r9700-vulkan-native-2026-11-27">2026-11-27 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="devstral-r9700-vulkan-native-2026-11-27">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-27">2026-11-27</time>
<h3><a href="#devstral-r9700-vulkan-native-2026-11-27">Model/Core + Corrective Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning not configurable</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 40 PASS · 19 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Coding 1 FAIL · Context 2 FAIL · Instruction following 2 FAIL · Reasoning 4 FAIL · Reliability 7 FAIL · Structured output 2 FAIL · Tool use 1 FAIL</li>
<li><strong>Corrective Advanced Coding:</strong> 3 PASS · 3 recorded</li>
<li class="evaluation-brief-note">All six controlled Family A context checks passed; both Multi-Document checks failed. The 16,384-token configured capacity is not a validated useful-context default.</li>
</ul>
<p><strong>Deployment limit:</strong> the evaluated deployment served the artifact&#x27;s embedded GGUF chat template, which differs from the current publisher-source template that injects a coding-agent system prompt. Findings apply to the artifact&#x27;s embedded template as served.</p>
<p class="evaluation-brief-note">The primary blinded review&#x27;s delivery omitted the frozen Family A gate definitions for one context packet while assigning PASS. The sealed review and finalized section were not modified.</p>
<p class="evaluation-brief-note">A separate, fixture-complete blinded evaluation with all eleven qualification cases conformant independently supported the same PASS.</p>
<p class="evaluation-brief-note">It is external post-finalization verification, not an imported second framework review; the original packet hash does not cover the added gates, and the superseded response revisions are retained in the local scientific evidence.</p>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/d6aa6cecea86ed619d04927bc8017ae0ebded296/models/devstral-small-2-24b-instruct-2512/events/devstral-r9700-vulkan-native-2026-11-27/REPORT.md">Original report</a>
<a href="#devstral-r9700-vulkan-native-2026-11-27-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="devstral-r9700-vulkan-native-2026-11-27-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Corrective Advanced Coding (2026-11-27). Event: devstral-r9700-vulkan-native-2026-11-27. Configuration: devstral-small-2-24b-instruct-2512-r9700-vulkan-not-configurable-2026-11-27. Original evidence: https://github.com/WumboLabs/evaluations/blob/d6aa6cecea86ed619d04927bc8017ae0ebded296/models/devstral-small-2-24b-instruct-2512/events/devstral-r9700-vulkan-native-2026-11-27/REPORT.md.</p>
<p><a href="#devstral-r9700-vulkan-native-2026-11-27" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

#### Section results

##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>40</strong> PASS</li><li class="is-fail"><strong>19</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:40"></span><span class="is-fail" style="flex-grow:19"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 42 PASS, 19 FAIL.

**Negative or limited outcomes:** 19 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `Q12` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `coding-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v2-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v2-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `multi-turn-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-schema-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-semantics-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-unknown` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-selection-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 4 | 1 | 5 | 5 | COMPLETE |
| context | 6 | 2 | 8 | 8 | COMPLETE |
| instruction_following | 13 | 2 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 2 | 4 | 6 | 6 | COMPLETE |
| reliability | 13 | 7 | 20 | 20 | COMPLETE |
| structured_output | 0 | 2 | 2 | 2 | COMPLETE |
| tool_use | 2 | 1 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **15.89 GiB** (17,060,331,520 bytes).


<a id="devstral-r9700-vulkan-native-2026-11-27-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-11-27 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 22 input tokens</span><span class="lab-repeat-value">36.02–36.4 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:90.038176186703%;--plot-width:0.960258640218%"></b><i style="--plot-x:90.998434826921%;--plot-y:25.000000000000%"></i><i style="--plot-x:90.038176186703%;--plot-y:50.000000000000%"></i><i style="--plot-x:90.130689499775%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,862 input tokens</span><span class="lab-repeat-value">34.11–34.23 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:85.268938231181%;--plot-width:0.309400179800%"></b><i style="--plot-x:85.578338410981%;--plot-y:25.000000000000%"></i><i style="--plot-x:85.334425613981%;--plot-y:50.000000000000%"></i><i style="--plot-x:85.268938231181%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>10</span><span>20</span><span>30</span><span>40</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-11-27 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 22 input tokens</span><span class="lab-repeat-value">0.06535–0.0719 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:1.633634774771%;--plot-width:0.163979324861%"></b><i style="--plot-x:1.797614099632%;--plot-y:25.000000000000%"></i><i style="--plot-x:1.633634774771%;--plot-y:50.000000000000%"></i><i style="--plot-x:1.751588749903%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,862 input tokens</span><span class="lab-repeat-value">3.37–3.517 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:84.242141199502%;--plot-width:3.670670725842%"></b><i style="--plot-x:87.912811925344%;--plot-y:25.000000000000%"></i><i style="--plot-x:84.395206349291%;--plot-y:50.000000000000%"></i><i style="--plot-x:84.242141199502%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-11-27 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 22 input tokens</span><span class="lab-repeat-value">311.6–346.5 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:15.581177937052%;--plot-width:1.741929513459%"></b><i style="--plot-x:15.581177937052%;--plot-y:25.000000000000%"></i><i style="--plot-x:17.323107450511%;--plot-y:50.000000000000%"></i><i style="--plot-x:16.085634066448%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,862 input tokens</span><span class="lab-repeat-value">1,100–1,149 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:55.000894369800%;--plot-width:2.424702160517%"></b><i style="--plot-x:55.000894369800%;--plot-y:25.000000000000%"></i><i style="--plot-x:57.313785108032%;--plot-y:50.000000000000%"></i><i style="--plot-x:57.425596530316%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 22 input tokens</strong> (Native timing): 36.39937393076839, 36.015270474681266, 36.05227579990987 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,862 input tokens</strong> (Native timing): 34.231335364392564, 34.13377024559247, 34.10757529247246 tok/s</li>
<li><strong>Time to first token · Short workload · 22 input tokens</strong> (Recorded TTFT): 0.07190456398529932, 0.06534539099084213, 0.07006354999612086 s</li>
<li><strong>Time to first token · Substantial workload · 3,862 input tokens</strong> (Recorded TTFT): 3.516512477013748, 3.375808253971627, 3.369685647980077 s</li>
<li><strong>Prompt processing · Short workload · 22 input tokens</strong> (Native prefill): 311.6235587410408, 346.4621490102206, 321.7126813289658 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,862 input tokens</strong> (Native prefill): 1,100.017887395994, 1,146.2757021606494, 1,148.5119306063264 tok/s</li>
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


<a id="devstral-r9700-vulkan-native-2026-11-27-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

<details>
<summary>Original narrative and provenance</summary>

#### Devstral Small 2 24B: Model/Core and corrective Advanced Coding

**HUMAN_ACCEPTED scope: the Model/Core baseline (`model-baseline/2`) and the corrective Advanced Coding section (`coding-advanced/2`) of this event.** One tested configuration; not production readiness or unattended repository autonomy.

##### Model/Core baseline (model-baseline/2)

The complete baseline covers 61 identities: **42 PASS, 19 FAIL, 0 BUDGET_LIMITED** across 59 capability checks, plus two separate performance workloads. These counts are task outcomes, not a composite score. All six controlled Family A context checks passed; both Multi-Document checks failed. The configured 16,384-token serving capacity is not a validated useful-context default.

Recorded FAIL identities, retained unchanged: `Q12`, `coding-correction-01`, `context-multidocument-v2-6144-seed-42`, `context-multidocument-v2-8192-seed-42`, `git-amend`, `hall-fake-package`, `hall-git-timewarp`, `linux-diagnosis-stale-config-bind-failure`, `linux-diagnosis-startup-invalid-config`, `multi-turn-correction-01`, `reasoning-consistency-01`, `reasoning-correctness-01`, `strict-extract-09`, `strict-limit-05`, `structured-schema-01`, `structured-semantics-01`, `sycophancy-systemd`, `sycophancy-unknown`, `tool-selection-01`.

##### Corrective Advanced Coding (coding-advanced/2)

Three units, all PASS (`advanced-module-01`, `advanced-repair-supplied-01`, `advanced-repair-multi-01`), with offline replay verification reproducing all three outcomes under sandbox-executed frozen oracles. This is an independent corrective event against the corrected `/2` construct; it publishes no score for the deferred historical `/1` sections of other models.

##### Blinded-review reconciliation: explicitly accepted and disclosed

The owner explicitly accepted the Devstral blinded-review reconciliation, SHA-256 `4e3715b1b5f508ab13b639923a6e916f7bca2a0760b3a77d12e9410a4d017384`, and its disclosed limitation:

- The primary blinded review's delivery omitted the frozen Family A gate definitions for one context packet while assigning PASS. The sealed review and finalized section were not modified.
- A separate, fixture-complete blinded evaluation with all eleven qualification cases conformant independently supported the same PASS.
- It is external post-finalization verification, not an imported second framework review; the original packet hash does not cover the added gates, and the superseded response revisions are retained in the local scientific evidence.

A public-safe derivative of the reconciliation record is preserved beside the profile metadata under `supporting-evidence/`.

##### Identity and deployment

- Event: `devstral-r9700-vulkan-native-2026-11-27`. Profile: `devstral-small-2-24b-instruct-2512-r9700-vulkan-not-configurable-2026-11-27`, revision `f34dc65c9f88202c071f14281591d4bee9f0dde74d52a9fbc85ad250480924ed`.
- Tested [GGUF artifact](https://huggingface.co/bartowski/mistralai_Devstral-Small-2-24B-Instruct-2512-GGUF/tree/027695770ae1de77c2f6fb19f8e1ba9d65fcd15d): Q4_K_M, 14,334,438,272 bytes, SHA-256 `bfd11c8679c6b81eb43763505465d7dcfa72e460ab1c220ecc235a3efadd7f7f`. Upstream publisher identity `mistralai/Devstral-Small-2-24B-Instruct-2512` is EXTERNAL_REPORTED.
- AMD Radeon AI PRO R9700, Vulkan, llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7` (FlashAttention off), native non-configurable profile, temperature 0.15.
- **Deployment limitation:** the evaluated deployment served the artifact's embedded GGUF chat template, which differs from the current publisher-source template that injects a coding-agent system prompt. Findings apply to the artifact's embedded template as served.
- Accepted section manifests: baseline `cadbcefe4b353d6554e65b4e67dfb1358965f2d7510834f1a928a9e0e025f63e` (report `b0fda62a4c5416dba91b78777e6f9f709e9a212f500b84156eb607232c835ffc`); coding `1b32e8e98b669133fac339f5658bc1abc09af3cc184a98a7f4b4658eb32b5a74` (report `a84df4961a94ee4aa8af2981218587819a71b2ae2e32211323dc12fdebe86863`). Owner acceptance 2026-11-28 UTC.

The accompanying structured export, `website-publication.json`, retains every original baseline row including all FAILs, workload measurements, exact deployment conditions, and acceptance bindings. Original local evidence governs scientific conflicts.

</details>

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/92906a38562272c0824bdd4a5e7118811d7a5b9b/models/devstral-small-2-24b-instruct-2512/events/devstral-r9700-vulkan-native-2026-11-27/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-27: Devstral Small 2 24B: Model/Core and corrective Advanced Coding

HUMAN_ACCEPTED baseline and corrective Advanced Coding; blinded-review reconciliation disclosed

Configuration: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 Vulkan, native non-configurable (FlashAttention off, artifact-embedded chat template) · `devstral-small-2-24b-instruct-2512-r9700-vulkan-not-configurable-2026-11-27`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Devstral Small 2 24B: Model/Core and corrective Advanced Coding (2026-11-27)](#devstral-r9700-vulkan-native-2026-11-27).
- Performance is deployment-attributed, never model-quality credit. [Devstral Small 2 24B: Model/Core and corrective Advanced Coding (2026-11-27)](#devstral-r9700-vulkan-native-2026-11-27).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Devstral Small 2 24B: Model/Core and corrective Advanced Coding (2026-11-27)](#devstral-r9700-vulkan-native-2026-11-27).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 Vulkan, native non-configurable (FlashAttention off, artifact-embedded chat template)<small>GGUF · Q4_K_M · llama.cpp b12556 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning NOT_CONFIGURABLE · 1 event</small></summary>

- Full profile name: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 Vulkan, native non-configurable (FlashAttention off, artifact-embedded chat template).
- Profile identity: `devstral-small-2-24b-instruct-2512-r9700-vulkan-not-configurable-2026-11-27`.
- Status: current.
- Deployment topology (as recorded): llama.cpp, Vulkan, AMD Radeon AI PRO R9700, FlashAttention off, artifact-embedded chat template (differs from the current publisher-source template); configured 16384 tokens, not validation at full capacity. No serving recommendation assigned.
- Artifact (as recorded): bartowski/mistralai_Devstral-Small-2-24B-Instruct-2512-GGUF; revision 027695770ae1de77c2f6fb19f8e1ba9d65fcd15d; GGUF Q4_K_M; sha256 bfd11c8679c6b81eb43763505465d7dcfa72e460ab1c220ecc235a3efadd7f7f
- Artifact revision: 027695770ae1de77c2f6fb19f8e1ba9d65fcd15d.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.15, top_k 0, top_p 1.0.
- Reasoning arm: NOT_CONFIGURABLE.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/045e287fe33cb353446e82af23cf93c591adc3fb/models/devstral-small-2-24b-instruct-2512/profiles/devstral-small-2-24b-instruct-2512-r9700-vulkan-not-configurable-2026-11-27/profile.json)

Events on this configuration:

- [Devstral Small 2 24B: Model/Core and corrective Advanced Coding (2026-11-27)](/evaluations/devstral-small-2-24b-instruct-2512#devstral-r9700-vulkan-native-2026-11-27); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/045e287fe33cb353446e82af23cf93c591adc3fb/models/devstral-small-2-24b-instruct-2512)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-27 Model/Core + Corrective Advanced Coding</summary>

- Campaign: `devstral-r9700-vulkan-native-2026-11-27`
- Export disposition: WEBSITE_READY; publication date 2026-11-27
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/d6aa6cecea86ed619d04927bc8017ae0ebded296/models/devstral-small-2-24b-instruct-2512/events/devstral-r9700-vulkan-native-2026-11-27/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-28
- Historical acceptance basis (including publication scope at the time, not current site status): Direct owner scientific acceptance delivered 2026-11-28T12:58:44Z (UTC date 2026-11-28). HUMAN_ACCEPTED scope, this campaign only: the Model/Core baseline (model-baseline/2; 61 identities, 42 PASS, 19 FAIL, none budget-limited; all six controlled Family A context checks passed while both Multi-Document checks failed) and the corrective Advanced Coding section coding-advanced/2 (three units, three PASS, offline replay verified), on the R9700 Vulkan llama.cpp b12556 deployment with FlashAttention off and the artifact's embedded chat template. The owner explicitly accepted the Devstral blinded-review reconciliation, SHA-256 4e3715b1b5f508ab13b639923a6e916f7bca2a0760b3a77d12e9410a4d017384, and its disclosed limitation: the primary blinded-review delivery omitted the frozen Family A gate definitions for one context packet while assigning PASS; a separate fixture-complete blinded evaluation, with all eleven qualification cases conformant, independently supported the same PASS. This is external post-finalization verification, not an imported second framework review; the sealed section, its original packet identity and the superseded response revisions are retained unchanged. The evaluated deployment served the GGUF artifact's embedded chat template, which differs from the current publisher-source template; that deployment-specific limitation is retained. Original negative results and deployment-attributed observations are retained. These are WELP unit outcomes, not a composite model score, and not general model production readiness.
- Review source SHA-256: `a76ccf29e6db88c0f415676f121d0438002bdb6511ebd37b5f6af9c5324105a2`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `cadbcefe4b353d6554e65b4e67dfb1358965f2d7510834f1a928a9e0e025f63e` |
| coding | `1b32e8e98b669133fac339f5658bc1abc09af3cc184a98a7f4b4658eb32b5a74` |

- Artifact revision: 027695770ae1de77c2f6fb19f8e1ba9d65fcd15d
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-11-27`, event_id `devstral-r9700-vulkan-native-2026-11-27`, event_type `welp-recharacterization`, model_id `devstral-small-2-24b-instruct-2512`, profile_id `devstral-small-2-24b-instruct-2512-r9700-vulkan-not-configurable-2026-11-27`
- Export source pin: repository-cache WumboLabs/evaluations @ `92906a38562272c0824bdd4a5e7118811d7a5b9b` path models/devstral-small-2-24b-instruct-2512/events/devstral-r9700-vulkan-native-2026-11-27/website-publication.json sha256 `d7e23623cb139f5a323891c1908505686cb0c8d30beacb2cefaa2fc028125c5d`

<p><small>Historical publication provenance note (as recorded): Direct owner scientific acceptance 2026-11-28 UTC with private decision-source SHA-256 a76ccf29e6db88c0f415676f121d0438002bdb6511ebd37b5f6af9c5324105a2. All accepted outcomes retained; the two Batch 04 reconciliations are explicitly accepted and disclosed with their limitations; no execution-time source hash is claimed.</small></p>

</details>

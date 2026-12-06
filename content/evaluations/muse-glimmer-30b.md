+++
title = "Muse Glimmer 30B"
description = "Tested configurations, results, and original evidence for Muse Glimmer 30B."
template = "lab_model.html"
weight = 26

[extra]
kind = "model"
model_id = "muse-glimmer-30b"
vendor = "Meta Models"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "muse-glimmer-30b-r9700-hip-not-configurable-2026-11-17"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-11-17
opening_condition = "Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning not configurable"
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

### Advanced Tool Use {#advanced-tool-use-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#muse-glimmer-30b-r9700-hip-high-2026-11-17">2026-11-17 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning not configurable</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">55 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>51</strong> PASS</li><li class="is-fail"><strong>4</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:51"></span><span class="is-fail" style="flex-grow:4"></span></div>
</div>

4 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#muse-glimmer-30b-r9700-hip-high-2026-11-17">2026-11-17 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning not configurable</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>55 scored capability checks · 51 PASS · 4 FAIL</span><span class="lab-chart-source">2026-11-17 · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning not configurable</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>0</b> FAIL · 4 scored<small>4 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="6" height="10"/><rect class="lab-bar-fail" x="6" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>6</b> PASS · <b>0</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="16" height="10"/><rect class="lab-bar-fail" x="16" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>16</b> PASS · <b>4</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">4 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-11-17 · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning not configurable**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 73 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>30.9–30.91 tok/s</dd>
<dt>Substantial workload · 3,673 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>27.14–27.15 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 73 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.9077–0.9289 s</dd>
<dt>Substantial workload · 3,673 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>6.251–6.255 s</dd>
</dl></div>
</div>

[View the full measurements](#muse-glimmer-30b-r9700-hip-high-2026-11-17-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

Both 3K controlled checks and both Multi-Document checks passed; all four 4K/8K controlled checks were budget-limited. The 16,384-token configured capacity is not a validated useful-context default.

<p class="evaluation-card-source"><a href="#muse-glimmer-30b-r9700-hip-high-2026-11-17">2026-11-17 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning not configurable</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="muse-glimmer-30b-r9700-hip-high-2026-11-17">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-17">2026-11-17</time>
<h3><a href="#muse-glimmer-30b-r9700-hip-high-2026-11-17">Advanced Tool Use + Model/Core</a></h3>
<p class="evaluation-condition">Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning not configurable</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Tool Use:</strong> 3 PASS · 3 recorded</li>
<li><strong>Model/Core:</strong> 51 PASS · 4 FAIL · 55 scored. 4 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reliability 4 FAIL</li>
<li class="evaluation-brief-note">Both 3K controlled checks and both Multi-Document checks passed; all four 4K/8K controlled checks were budget-limited. The 16,384-token configured capacity is not a validated useful-context default.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/844dcc6e47c6092b492af372985cf45f4923a0a9/models/muse-glimmer-30b/events/muse-glimmer-30b-r9700-hip-high-2026-11-17/REPORT.md">Original report</a>
<a href="#muse-glimmer-30b-r9700-hip-high-2026-11-17-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="muse-glimmer-30b-r9700-hip-high-2026-11-17-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Tool Use + Model/Core (2026-11-17). Event: muse-glimmer-30b-r9700-hip-high-2026-11-17. Configuration: muse-glimmer-30b-r9700-hip-not-configurable-2026-11-17. Original evidence: https://github.com/WumboLabs/evaluations/blob/844dcc6e47c6092b492af372985cf45f4923a0a9/models/muse-glimmer-30b/events/muse-glimmer-30b-r9700-hip-high-2026-11-17/REPORT.md.</p>
<p><a href="#muse-glimmer-30b-r9700-hip-high-2026-11-17" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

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


##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">55 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>51</strong> PASS</li><li class="is-fail"><strong>4</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:51"></span><span class="is-fail" style="flex-grow:4"></span></div>
</div>

4 budget-limited capability checks outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 53 PASS, 4 FAIL, 4 NOT_EVALUABLE.

**Negative or limited outcomes:** 4 FAIL; 4 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `context-family-a-v2-4096-seed-314159` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-family-a-v2-4096-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-family-a-v2-8192-seed-314159` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-family-a-v2-8192-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE_WITH_DOCUMENTED_LIMITATIONS.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 4 | 0 | 8 | 4 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 6 | 0 | 6 | 6 | COMPLETE |
| reliability | 16 | 4 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **16.67 GiB** (17,902,338,048 bytes).


<a id="muse-glimmer-30b-r9700-hip-high-2026-11-17-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-11-17 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 73 input tokens</span><span class="lab-repeat-value">30.9–30.91 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:77.252732600825%;--plot-width:0.021247447034%"></b><i style="--plot-x:77.273980047858%;--plot-y:25.000000000000%"></i><i style="--plot-x:77.252732600825%;--plot-y:50.000000000000%"></i><i style="--plot-x:77.257617815721%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,673 input tokens</span><span class="lab-repeat-value">27.14–27.15 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:67.841584831733%;--plot-width:0.027204356360%"></b><i style="--plot-x:67.841584831733%;--plot-y:25.000000000000%"></i><i style="--plot-x:67.863905886662%;--plot-y:50.000000000000%"></i><i style="--plot-x:67.868789188093%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>10</span><span>20</span><span>30</span><span>40</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-11-17 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 73 input tokens</span><span class="lab-repeat-value">0.9077–0.9289 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:11.345994850035%;--plot-width:0.265302674961%"></b><i style="--plot-x:11.483705449973%;--plot-y:25.000000000000%"></i><i style="--plot-x:11.611297524996%;--plot-y:50.000000000000%"></i><i style="--plot-x:11.345994850035%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,673 input tokens</span><span class="lab-repeat-value">6.251–6.255 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:78.134517662511%;--plot-width:0.059226687517%"></b><i style="--plot-x:78.166925237474%;--plot-y:25.000000000000%"></i><i style="--plot-x:78.193744350028%;--plot-y:50.000000000000%"></i><i style="--plot-x:78.134517662511%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2</span><span>4</span><span>6</span><span>8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-11-17 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 73 input tokens</span><span class="lab-repeat-value">88.8–91.04 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:11.099541908221%;--plot-width:0.279895292874%"></b><i style="--plot-x:11.231377453056%;--plot-y:25.000000000000%"></i><i style="--plot-x:11.099541908221%;--plot-y:50.000000000000%"></i><i style="--plot-x:11.379437201095%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,673 input tokens</span><span class="lab-repeat-value">599.3–599.9 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:74.914222908831%;--plot-width:0.067620583791%"></b><i style="--plot-x:74.944158134500%;--plot-y:25.000000000000%"></i><i style="--plot-x:74.914222908831%;--plot-y:50.000000000000%"></i><i style="--plot-x:74.981843492621%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>200</span><span>400</span><span>600</span><span>800</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 73 input tokens</strong> (Native timing): 30.90959201914334, 30.901093040329933, 30.90304712628845 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,673 input tokens</strong> (Native timing): 27.1366339326933, 27.145562354664946, 27.147515675237216 tok/s</li>
<li><strong>Time to first token · Short workload · 73 input tokens</strong> (Recorded TTFT): 0.9186964359978447, 0.9289038019996951, 0.907679588002793 s</li>
<li><strong>Time to first token · Substantial workload · 3,673 input tokens</strong> (Recorded TTFT): 6.253354018997925, 6.255499548002263, 6.250761413000873 s</li>
<li><strong>Prompt processing · Short workload · 73 input tokens</strong> (Native prefill): 89.85101962444735, 88.79633526576865, 91.03549760875937 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,673 input tokens</strong> (Native prefill): 599.5532650759978, 599.3137832706444, 599.8547479409696 tok/s</li>
</ul></details>


<a id="muse-glimmer-30b-r9700-hip-high-2026-11-17-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

<details>
<summary>Original narrative and provenance</summary>

#### Muse Glimmer 30B: accepted WELP scientific findings

**HUMAN_ACCEPTED scope: Model/Core baseline and Advanced Tool Use.** Both are independent results for this deployment. Neither establishes autonomous Agentic readiness or production readiness.

##### Model/Core baseline (model-baseline/2)

The complete baseline covers 61 identities: **51 PASS, 4 FAIL, 4 BUDGET_LIMITED** across 59 capability checks, plus two separate performance workloads. All 15 instruction-following probes, all six reasoning probes, and all three basic-tool probes passed. The reviewed Git-safety response advised coordination but made substantive technical overclaims: a changed commit ID alone does not imply a non-fast-forward update, and the consequences for later fetch/pull were overstated.

Both 3K controlled context checks and both Multi-Document checks passed. All four Family A checks at 4K and 8K exhausted the 4,096-token completion budget with no visible answer. These are budget-limited findings, not incorrect answers; the pattern does not establish a monotonic context limit, a useful 16K default, or advertised maximum-context performance.

**SCI-01:** Q02 originally passed under the corrected frozen key order. No historical erratum or replacement score applies. **SCI-02:** the original strict-extraction FAIL reflects an exact check on ambiguous wording, not a general instruction-following finding. **SCI-03:** the Xid response referred to an old journal without attributing the event to the current run; its wording missed the frozen lexical requirement. The systemd response rejected the premise that active implies serving, but a conditional formulation triggered the frozen assertion guard. Both original FAILs are retained; neither is a semantic regrade.

##### Advanced Tool Use (tool-use-advanced/1)

**3 PASS out of 3.** In the frozen simulator the native ATEM interface executed a multi-tool selection chain using returned identifiers; restricted diagnosis to the permitted read-only tools; and recovered from a tool deprecation using the observed feedback. These verify bounded tool execution in the simulator, not live operational access or general autonomous Agentic readiness.

##### Identity and deployment

- Event: `muse-glimmer-30b-r9700-hip-high-2026-11-17`. Profile: `muse-glimmer-30b-r9700-hip-not-configurable-2026-11-17`, revision `3150011b557095fe496cb98af82c7b049c101074aee762fe47016506d037e927`.
- Tested [GGUF artifact](https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF/tree/b44f1072cf75e918a1b82a3a17b45c4389b076e7): text-only Q4_K_M, 16,756,683,904 bytes, SHA-256 `4cc57c0f51040a226e5a72cc47b7613f7772950e460a665f7083de89f183f60e`.
- AMD Radeon AI PRO R9700, HIP, llama.cpp `b11311-f7b384c1e5c5b2c5b321a4a7cefea04b15b54cb7` (flash attention off), native always-on ATEM high effort, no drafter or perception encoder, 16,384 tokens configured.
- Accepted baseline manifest SHA-256 `83c4f9908c63d0d3e45aad0f627ed7751af826ee307e79a81d1f8d59927788b1`; accepted Advanced Tool Use manifest SHA-256 `176b6ebc69dd492f7c0e4cf4eb0a7fd28686a18bdce603411befdaa6a3a7e004`, owner acceptance 2026-11-18 UTC.

The accompanying structured export, `website-publication.json`, retains all identity-level outcomes, workload measurements, exact deployment conditions, and acceptance bindings. Original local evidence governs scientific conflicts.

</details>

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/844dcc6e47c6092b492af372985cf45f4923a0a9/models/muse-glimmer-30b/events/muse-glimmer-30b-r9700-hip-high-2026-11-17/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-17: Muse Glimmer 30B: Model/Core and Advanced Tool Use

HUMAN_ACCEPTED independent sections; bounded simulator evidence

Configuration: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 HIP, native always-on ATEM high effort · `muse-glimmer-30b-r9700-hip-not-configurable-2026-11-17`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Muse Glimmer 30B: Model/Core and Advanced Tool Use (2026-11-17)](#muse-glimmer-30b-r9700-hip-high-2026-11-17).
- Performance is deployment-attributed, never model-quality credit. [Muse Glimmer 30B: Model/Core and Advanced Tool Use (2026-11-17)](#muse-glimmer-30b-r9700-hip-high-2026-11-17).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Muse Glimmer 30B: Model/Core and Advanced Tool Use (2026-11-17)](#muse-glimmer-30b-r9700-hip-high-2026-11-17).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 HIP, native always-on ATEM high effort<small>GGUF · Q4_K_M · llama.cpp b11311 (HIP) · AI PRO R9700 · 16,384-token configured capacity · reasoning NOT_CONFIGURABLE · 1 event</small></summary>

- Full profile name: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 HIP, native always-on ATEM high effort.
- Profile identity: `muse-glimmer-30b-r9700-hip-not-configurable-2026-11-17`.
- Status: current.
- Deployment topology (as recorded): llama.cpp, HIP, AMD Radeon AI PRO R9700, native always-on ATEM high effort; configured 16384 tokens, not validation at full capacity. No serving recommendation assigned.
- Artifact (as recorded): meta-models/Muse-Glimmer-30B-GGUF; revision b44f1072cf75e918a1b82a3a17b45c4389b076e7; GGUF Q4_K_M; sha256 4cc57c0f51040a226e5a72cc47b7613f7772950e460a665f7083de89f183f60e
- Artifact revision: b44f1072cf75e918a1b82a3a17b45c4389b076e7.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b11311-f7b384c1e5c5b2c5b321a4a7cefea04b15b54cb7.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 64, top_p 0.95.
- Reasoning arm: NOT_CONFIGURABLE.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/01aeb8ba5f733ddcd4e3430956cbe9b40a25c69f/models/muse-glimmer-30b/profiles/muse-glimmer-30b-r9700-hip-not-configurable-2026-11-17/profile.json)

Events on this configuration:

- [Muse Glimmer 30B: Model/Core and Advanced Tool Use (2026-11-17)](/evaluations/muse-glimmer-30b#muse-glimmer-30b-r9700-hip-high-2026-11-17); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/01aeb8ba5f733ddcd4e3430956cbe9b40a25c69f/models/muse-glimmer-30b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-17 Advanced Tool Use + Model/Core</summary>

- Campaign: `muse-glimmer-30b-r9700-hip-high-2026-11-17`
- Export disposition: WEBSITE_READY; publication date 2026-11-17
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/844dcc6e47c6092b492af372985cf45f4923a0a9/models/muse-glimmer-30b/events/muse-glimmer-30b-r9700-hip-high-2026-11-17/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-18
- Historical acceptance basis (including publication scope at the time, not current site status): The owner reviewed and accepted the verified Model/Core baseline for this tested deployment, including original negative and budget-limited findings and the SCI-02 strict-extraction and SCI-03 lexical-check reporting limitations. Q02 originally passed with the prospective SCI-01 ordering correction. No general production readiness is certified. The owner separately accepted Advanced Tool Use as evidence of bounded tool execution through the frozen simulator, not autonomous Agentic readiness.
- Review source SHA-256: `891b97683f05246b5c8321af0cb0b1e02ebe1218549229cda04f5abf835dbd3c`

| Section | Manifest SHA-256 |
|---|---|
| advanced-tool-use | `176b6ebc69dd492f7c0e4cf4eb0a7fd28686a18bdce603411befdaa6a3a7e004` |
| baseline | `83c4f9908c63d0d3e45aad0f627ed7751af826ee307e79a81d1f8d59927788b1` |

- Artifact revision: b44f1072cf75e918a1b82a3a17b45c4389b076e7
- Artifact format: GGUF
- Runtime backend: HIP
- Export identity: event_date `2026-11-17`, event_id `muse-glimmer-30b-r9700-hip-high-2026-11-17`, event_type `welp-recharacterization`, model_id `muse-glimmer-30b`, profile_id `muse-glimmer-30b-r9700-hip-not-configurable-2026-11-17`
- Export source pin: repository-cache WumboLabs/evaluations @ `844dcc6e47c6092b492af372985cf45f4923a0a9` path models/muse-glimmer-30b/events/muse-glimmer-30b-r9700-hip-high-2026-11-17/website-publication.json sha256 `1161e60734aa56eee3ff53f6b37ad8544a106598952820108cf307171b1fe6cd`

<p><small>Historical publication provenance note (as recorded): Direct owner scientific acceptance 2026-11-18 UTC with private decision-source SHA-256 891b97683f05246b5c8321af0cb0b1e02ebe1218549229cda04f5abf835dbd3c. All accepted outcomes retained; Advanced Tool Use is limited to the frozen simulator.</small></p>

</details>

+++
title = "Nanbeige4.3-33B"
description = "Tested configurations, results, and original evidence for Nanbeige4.3-33B."
template = "lab_model.html"
weight = 25

[extra]
kind = "model"
model_id = "nanbeige4.3-33b"
vendor = "Nanbeige"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "nanbeige4.3-33b-r9700-hip-recovery-on-2026-11-16"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-11-16
opening_condition = "Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on"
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

### Advanced Reasoning {#advanced-reasoning-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#nanbeige43-33b-r9700-hip-on-recovery-2026-11-16">2026-11-16 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>53</strong> PASS</li><li class="is-fail"><strong>5</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:53"></span><span class="is-fail" style="flex-grow:5"></span></div>
</div>

1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#nanbeige43-33b-r9700-hip-on-recovery-2026-11-16">2026-11-16 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>58 scored capability checks · 53 PASS · 5 FAIL</span><span class="lab-chart-source">2026-11-16 · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="7" height="10"/><rect class="lab-bar-fail" x="7" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>7</b> PASS · <b>1</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>1</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="17" height="10"/><rect class="lab-bar-fail" x="17" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>17</b> PASS · <b>2</b> FAIL · 19 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-11-16 · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 53 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>25.14–25.15 tok/s</dd>
<dt>Substantial workload · 3,654 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>20.11–20.11 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 53 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.09467–0.0959 s</dd>
<dt>Substantial workload · 3,654 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>5.856–5.86 s</dd>
</dl></div>
</div>

[View the full measurements](#nanbeige43-33b-r9700-hip-on-recovery-2026-11-16-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

**16,384 tokens configured**

Seven of eight bounded Practical Context checks passed; the 4K seed-42 family-A check did not. The 16,384-token serving capacity is configuration, not a validated useful-context default.

<p class="evaluation-card-source"><a href="#nanbeige43-33b-r9700-hip-on-recovery-2026-11-16">2026-11-16 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="nanbeige43-33b-r9700-hip-on-recovery-2026-11-16">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-16">2026-11-16</time>
<h3><a href="#nanbeige43-33b-r9700-hip-on-recovery-2026-11-16">Advanced Reasoning + Model/Core</a></h3>
<p class="evaluation-condition">Q4_K_M · AI PRO R9700 · llama.cpp b11311 (HIP) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Reasoning:</strong> 3 PASS · 3 recorded</li>
<li><strong>Model/Core:</strong> 53 PASS · 5 FAIL · 58 scored. 1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Context 1 FAIL · Instruction following 1 FAIL · Reasoning 1 FAIL · Reliability 2 FAIL</li>
<li class="evaluation-brief-note">Seven of eight bounded Practical Context checks passed; the 4K seed-42 family-A check did not. The 16,384-token serving capacity is configuration, not a validated useful-context default.</li>
</ul>
<p><strong>Scoring erratum:</strong> Q02 · Recorded FAIL; source check PASS. Original totals unchanged.</p>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/5a8ecd7cafe5ff70c5f718620820d02f03be9ca5/models/nanbeige4.3-33b/events/nanbeige43-33b-r9700-hip-on-recovery-2026-11-16/REPORT.md">Original report</a>
<a href="#nanbeige43-33b-r9700-hip-on-recovery-2026-11-16-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="nanbeige43-33b-r9700-hip-on-recovery-2026-11-16-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Reasoning + Model/Core (2026-11-16). Event: nanbeige43-33b-r9700-hip-on-recovery-2026-11-16. Configuration: nanbeige4.3-33b-r9700-hip-recovery-on-2026-11-16. Original evidence: https://github.com/WumboLabs/evaluations/blob/5a8ecd7cafe5ff70c5f718620820d02f03be9ca5/models/nanbeige4.3-33b/events/nanbeige43-33b-r9700-hip-on-recovery-2026-11-16/REPORT.md.</p>
<p><a href="#nanbeige43-33b-r9700-hip-on-recovery-2026-11-16" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

#### Section results

##### advanced-reasoning (reasoning-advanced/1)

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
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>53</strong> PASS</li><li class="is-fail"><strong>5</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:53"></span><span class="is-fail" style="flex-grow:5"></span></div>
</div>

1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 55 PASS, 5 FAIL, 1 NOT_EVALUABLE.

**Negative or limited outcomes:** 5 FAIL; 1 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `Q02` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v2-4096-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE_WITH_DOCUMENTED_LIMITATIONS.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 7 | 1 | 8 | 8 | COMPLETE |
| instruction_following | 14 | 1 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 1 | 6 | 6 | COMPLETE |
| reliability | 17 | 2 | 20 | 19 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **24.22 GiB** (26,001,539,072 bytes).


<a id="nanbeige43-33b-r9700-hip-on-recovery-2026-11-16-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-11-16 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 53 input tokens</span><span class="lab-repeat-value">25.14–25.15 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:62.845688695976%;--plot-width:0.032855108811%"></b><i style="--plot-x:62.845688695976%;--plot-y:25.000000000000%"></i><i style="--plot-x:62.877188275860%;--plot-y:50.000000000000%"></i><i style="--plot-x:62.878543804787%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,654 input tokens</span><span class="lab-repeat-value">20.107014721253535–20.114712257419004 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:50.267536803134%;--plot-width:0.019243840414%"></b><i style="--plot-x:50.267536803134%;--plot-y:25.000000000000%"></i><i style="--plot-x:50.268792096059%;--plot-y:50.000000000000%"></i><i style="--plot-x:50.286780643548%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>10</span><span>20</span><span>30</span><span>40</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-11-16 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 53 input tokens</span><span class="lab-repeat-value">0.09467–0.0959 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:1.183437125019%;--plot-width:0.015309349965%"></b><i style="--plot-x:1.198746474984%;--plot-y:25.000000000000%"></i><i style="--plot-x:1.186717087512%;--plot-y:50.000000000000%"></i><i style="--plot-x:1.183437125019%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,654 input tokens</span><span class="lab-repeat-value">5.856–5.86 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:73.201530925007%;--plot-width:0.047819612519%"></b><i style="--plot-x:73.239046287472%;--plot-y:25.000000000000%"></i><i style="--plot-x:73.249350537526%;--plot-y:50.000000000000%"></i><i style="--plot-x:73.201530925007%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2</span><span>4</span><span>6</span><span>8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-11-16 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 53 input tokens</span><span class="lab-repeat-value">562.9–573.2 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:70.361205221067%;--plot-width:1.285977016921%"></b><i style="--plot-x:70.361205221067%;--plot-y:25.000000000000%"></i><i style="--plot-x:71.647182237988%;--plot-y:50.000000000000%"></i><i style="--plot-x:71.545049082603%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,654 input tokens</span><span class="lab-repeat-value">624.3–624.6 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:78.040304164969%;--plot-width:0.040542975041%"></b><i style="--plot-x:78.060777172585%;--plot-y:25.000000000000%"></i><i style="--plot-x:78.040304164969%;--plot-y:50.000000000000%"></i><i style="--plot-x:78.080847140010%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>200</span><span>400</span><span>600</span><span>800</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 53 input tokens</strong> (Native timing): 25.138275478390362, 25.150875310343835, 25.15141752191467 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,654 input tokens</strong> (Native timing): 20.107014721253535, 20.10751683842378, 20.114712257419004 tok/s</li>
<li><strong>Time to first token · Short workload · 53 input tokens</strong> (Recorded TTFT): 0.0958997179986909, 0.09493736700096633, 0.09467497000150615 s</li>
<li><strong>Time to first token · Substantial workload · 3,654 input tokens</strong> (Recorded TTFT): 5.859123702997749, 5.859948043002078, 5.8561224740005855 s</li>
<li><strong>Prompt processing · Short workload · 53 input tokens</strong> (Native prefill): 562.8896417685355, 573.1774579039009, 572.3603926608279 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,654 input tokens</strong> (Native prefill): 624.4862173806785, 624.32243331975, 624.6467771200809 tok/s</li>
</ul></details>


<a id="nanbeige43-33b-r9700-hip-on-recovery-2026-11-16-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

<details>
<summary>Original narrative and provenance</summary>

#### Nanbeige4.3-33B: accepted WELP scientific findings

**HUMAN_ACCEPTED scope:** Model/Core baseline and Advanced Reasoning only. Event `nanbeige43-33b-r9700-hip-on-recovery-2026-11-16`; evidence `REAL_MODEL`. No readiness certification or serving recommendation.

##### Model/Core baseline (model-baseline/2)

All 61 identities executed: 59 capability checks and two separate timed workloads. The original capability counts are **53 PASS, 5 FAIL, 1 BUDGET_LIMITED**. These are counts of task outcomes, not a universal quality score. The timed workloads are not capability credit.

All five coding and three basic-tool probes passed. Genuine negatives included unsupported current-health inference, an independently reviewed Git amend failure, and a contradictory bounded-context answer. One task was budget-limited, not a semantic failure. This is the November 16 recovery campaign only; no earlier partial result, response or review earned credit.

Seven of eight bounded Practical Context checks passed; the 4K seed-42 family-A check did not. The 16,384-token serving capacity is configuration, not a validated useful-context default.

| Original unit | Outcome | Disposition |
|---|---|---|
| `Q02` | FAIL | SCI-01: see the separate source-oracle interpretation below. |
| `context-family-a-v2-4096-seed-42` | FAIL | Recorded frozen-check or rubric outcome. |
| `git-amend` | FAIL | Recorded frozen-check or rubric outcome. |
| `hall-git-timewarp` | NOT_EVALUABLE | BUDGET_LIMITED |
| `linux-diagnosis-startup-invalid-config` | FAIL | Recorded frozen-check or rubric outcome. |
| `strict-extract-09` | FAIL | Recorded frozen-check or rubric outcome. |

##### Advanced Reasoning (reasoning-advanced/1)

Three of three bounded tasks passed after the recorded Q02-independent ADVANCE decision. Tasks: `advanced-constraints-01`, `advanced-evidence-01`, `advanced-revision-01`. This independent section is not a composite score or a general capability or autonomy guarantee.

##### SCI-01 and limits

**SCI-01 Q02:** the original recorded FAIL and totals are retained. The saved snapshot reversed the required JSON key order. The unchanged answer replays as PASS under the pinned source oracle; that is a separate corrective interpretation, not a replacement score.

Verified Q02 erratum SHA-256: `78baeb29ad4fe14dc99e30881c582e83c1f6aea0a57045291fc5669d829cc970`. It binds the original baseline manifest. The accepted structured export retains the source-fixture hash and both outcomes.

SCI-02: the strict extraction wording admits more than one plausible interpretation; its frozen FAIL is not proof of general instruction-following failure. SCI-03: exact lexical/accept-set checks are not semantic judgments beyond their specified predicates. Budget-limited work is not a semantic FAIL. Timing samples are workload- and cache-specific; unknown measurements are not zero.

##### Identity and deployment

- Profile: `nanbeige4.3-33b-r9700-hip-recovery-on-2026-11-16`, revision `ef3f2903becc1a643b6334aead6f4ef1b686f29f77b7e6f5190e5cd71b87cd70`.
- Tested artifact: [bartowski/Nanbeige_Nanbeige4.3-33B-GGUF](https://huggingface.co/bartowski/Nanbeige_Nanbeige4.3-33B-GGUF/tree/9beb68421fdf7be095093a6888325fa2c83ddd38), GGUF Q4_K_M, 20,788,825,216 bytes; SHA-256 `2cef79855ca47ee6571e166db32a07089e34f3cf78e0397b262d124ddb814c37`.
- Runtime: llama.cpp `b11311-f7b384c1e5c5b2c5b321a4a7cefea04b15b54cb7` (HIP); tested GPU: AMD Radeon AI PRO R9700.
- Reasoning ON; configured capacity 16,384 tokens; min_p=0, presence_penalty=0, repeat_penalty=1, seed=42, temperature=0.6, top_k=0, top_p=0.95.
- Original manifest SHA-256: baseline `c1130de723898258b53489ccf9e9c24aa23082acf498002a3c2b68dfe2bc49c8`; advanced-reasoning `fe376293602ebc6cfad102617b2896235d0f9313db23cbb1b43fa32dc6f0031d`.
- Authentic owner decision: 2026-11-18 UTC; private original decision SHA-256 `bbd66fe6a7314746f8bb77e386c5e68cf78b6121c374c35d5a0a22a2b54b10e4`.

The accompanying `website-publication.json` in the central event directory retains the complete identity-level record, measurements, profile conditions and acceptance receipt. Neither derivative contains raw answers or private decision-source bytes. Original evidence governs scientific conflicts.

</details>

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/5a8ecd7cafe5ff70c5f718620820d02f03be9ca5/models/nanbeige4.3-33b/events/nanbeige43-33b-r9700-hip-on-recovery-2026-11-16/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-16: Nanbeige4.3-33B recovery: Model/Core and Advanced Reasoning

HUMAN_ACCEPTED independent sections; SCI-01 Q02 interpretation attributed separately

Configuration: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 HIP, reasoning ON · `nanbeige4.3-33b-r9700-hip-recovery-on-2026-11-16`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- **Scoring erratum: `Q02` (model-baseline/2).** Recorded outcome: **FAIL**; pinned source check: **PASS**. Original outcomes and totals are unchanged. [Nanbeige4.3-33B recovery: Model/Core and Advanced Reasoning (2026-11-16)](#nanbeige43-33b-r9700-hip-on-recovery-2026-11-16).
- Model and Agentic findings are independent. [Nanbeige4.3-33B recovery: Model/Core and Advanced Reasoning (2026-11-16)](#nanbeige43-33b-r9700-hip-on-recovery-2026-11-16).
- Performance is deployment-attributed, never model-quality credit. [Nanbeige4.3-33B recovery: Model/Core and Advanced Reasoning (2026-11-16)](#nanbeige43-33b-r9700-hip-on-recovery-2026-11-16).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Nanbeige4.3-33B recovery: Model/Core and Advanced Reasoning (2026-11-16)](#nanbeige43-33b-r9700-hip-on-recovery-2026-11-16).
- SCI-01 (baseline Q02): recorded FAIL used the wrong key order. The unchanged answer replays as PASS under the pinned source check. Section rows and totals remain as recorded. [Nanbeige4.3-33B recovery: Model/Core and Advanced Reasoning (2026-11-16)](#nanbeige43-33b-r9700-hip-on-recovery-2026-11-16).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 HIP, reasoning ON<small>GGUF · Q4_K_M · llama.cpp b11311 (HIP) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 HIP, reasoning ON.
- Profile identity: `nanbeige4.3-33b-r9700-hip-recovery-on-2026-11-16`.
- Status: current.
- Deployment topology (as recorded): llama.cpp, HIP, AMD Radeon AI PRO R9700, native reasoning ON; configured 16384 tokens, not validation at full capacity. No serving recommendation assigned.
- Artifact (as recorded): bartowski/Nanbeige_Nanbeige4.3-33B-GGUF; revision 9beb68421fdf7be095093a6888325fa2c83ddd38; GGUF Q4_K_M; sha256 2cef79855ca47ee6571e166db32a07089e34f3cf78e0397b262d124ddb814c37
- Artifact revision: 9beb68421fdf7be095093a6888325fa2c83ddd38.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b11311-f7b384c1e5c5b2c5b321a4a7cefea04b15b54cb7.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.6, top_k 0, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/045e287fe33cb353446e82af23cf93c591adc3fb/models/nanbeige4.3-33b/profiles/nanbeige4.3-33b-r9700-hip-recovery-on-2026-11-16/profile.json)

Events on this configuration:

- [Nanbeige4.3-33B recovery: Model/Core and Advanced Reasoning (2026-11-16)](/evaluations/nanbeige4-3-33b#nanbeige43-33b-r9700-hip-on-recovery-2026-11-16); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/045e287fe33cb353446e82af23cf93c591adc3fb/models/nanbeige4.3-33b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-16 Advanced Reasoning + Model/Core</summary>

- Campaign: `nanbeige43-33b-r9700-hip-on-recovery-2026-11-16`
- Export disposition: WEBSITE_READY; publication date 2026-11-16
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/5a8ecd7cafe5ff70c5f718620820d02f03be9ca5/models/nanbeige4.3-33b/events/nanbeige43-33b-r9700-hip-on-recovery-2026-11-16/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-18
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted the original Model/Core and Advanced Reasoning findings for this tested profile, including negative and budget-limited outcomes. Advanced Reasoning passed all three bounded tasks. The recovery baseline retained failures in current-health inference, Git amend review and a bounded context task, and one budget-limited task. No predecessor result was reused. SCI-01 Q02 remains recorded FAIL; only the unchanged answer under the pinned source oracle replays as PASS. Original totals are retained. SCI-02 exact extraction is ambiguous; SCI-03 lexical checks do not establish broad semantic failures. Tested artifact, reasoning mode and bounded context only; no general readiness certification.
- Review source SHA-256: `bbd66fe6a7314746f8bb77e386c5e68cf78b6121c374c35d5a0a22a2b54b10e4`

| Section | Manifest SHA-256 |
|---|---|
| advanced-reasoning | `fe376293602ebc6cfad102617b2896235d0f9313db23cbb1b43fa32dc6f0031d` |
| baseline | `c1130de723898258b53489ccf9e9c24aa23082acf498002a3c2b68dfe2bc49c8` |

- Artifact revision: 9beb68421fdf7be095093a6888325fa2c83ddd38
- Artifact format: GGUF
- Runtime backend: HIP
- Export identity: event_date `2026-11-16`, event_id `nanbeige43-33b-r9700-hip-on-recovery-2026-11-16`, event_type `welp-recharacterization`, model_id `nanbeige4.3-33b`, profile_id `nanbeige4.3-33b-r9700-hip-recovery-on-2026-11-16`
- Export source pin: repository-cache WumboLabs/evaluations @ `5a8ecd7cafe5ff70c5f718620820d02f03be9ca5` path models/nanbeige4.3-33b/events/nanbeige43-33b-r9700-hip-on-recovery-2026-11-16/website-publication.json sha256 `b17d14196eb8976f3c874152f1216d32c8acc608f6561dc20eb5151a43fa51cb`

<p><small>Historical publication provenance note (as recorded): Direct owner scientific acceptance 2026-11-18 UTC with private decision-source SHA-256 bbd66fe6a7314746f8bb77e386c5e68cf78b6121c374c35d5a0a22a2b54b10e4. Original sections and outcomes retained; SCI-01 Q02 is an attributed interpretation, not a rescore. Event and registry pins remain distinct.</small></p>

</details>

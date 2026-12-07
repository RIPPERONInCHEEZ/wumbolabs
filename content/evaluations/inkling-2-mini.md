+++
title = "Thinking Machines Lab Inkling 2 Mini"
description = "Tested configurations, results, and original evidence for Thinking Machines Lab Inkling 2 Mini."
template = "lab_model.html"
weight = 7

[extra]
kind = "model"
model_id = "inkling-2-mini"
vendor = "Thinking Machines Lab"
findings_first = true
catalog_artifact = "GSQ-RCO Q2_K_XL"
catalog_profile_id = "inkling-2-mini-q2-rtx5070-cuda-localmaxxing-2026-12-06"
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

### Advanced Long Context {#advanced-long-context-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-other"><strong>1</strong> NOT_RUN</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-other" style="flex-grow:1"></span></div>
</div>

1 No finalized measurement.

<p class="evaluation-card-source"><a href="#inkling-2-mini-q2-rtx5070-cuda-2026-12-06">2026-12-06 event</a> · GSQ-RCO Q2_K_XL · RTX 5070 · llama.cpp b13024 (CUDA) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>56</strong> PASS</li><li class="is-fail"><strong>2</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:56"></span><span class="is-fail" style="flex-grow:2"></span></div>
</div>

1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#inkling-2-mini-q2-rtx5070-cuda-2026-12-06">2026-12-06 event</a> · GSQ-RCO Q2_K_XL · RTX 5070 · llama.cpp b13024 (CUDA) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>58 scored capability checks · 56 PASS · 2 FAIL</span><span class="lab-chart-source">2026-12-06 · GSQ-RCO Q2_K_XL · RTX 5070 · llama.cpp b13024 (CUDA) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>1</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="18" height="10"/><rect class="lab-bar-fail" x="18" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>18</b> PASS · <b>1</b> FAIL · 19 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-06 · GSQ-RCO Q2_K_XL · RTX 5070 · llama.cpp b13024 (CUDA) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 32 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>107.5–108.2 tok/s</dd>
<dt>Substantial workload · 4,052 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>100.2–100.7 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 32 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.1463–0.2029 s</dd>
<dt>Substantial workload · 4,052 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>3.758–3.792 s</dd>
</dl></div>
</div>

[View the full measurements](#inkling-2-mini-q2-rtx5070-cuda-2026-12-06-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-06)](#inkling-2-mini-localmaxxing-2026-12-06) · GSQ-RCO Q2_K_XL · RTX 5070 · llama.cpp (CUDA) b13024.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="inkling-2-mini-q2-rtx5070-cuda-2026-12-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-06">2026-12-06</time>
<h3><a href="#inkling-2-mini-q2-rtx5070-cuda-2026-12-06">Advanced Long Context + Model/Core</a></h3>
<p class="evaluation-condition">GSQ-RCO Q2_K_XL · RTX 5070 · llama.cpp b13024 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Long Context:</strong> 2 PASS, 1 NOT_RUN · 3 recorded</li>
<li class="evaluation-brief-note">1 No finalized measurement.</li>
<li><strong>Model/Core:</strong> 56 PASS · 2 FAIL · 58 scored. 1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reasoning 1 FAIL · Reliability 1 FAIL</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/0249fb3afa122619a0ec6f4096335fe17c4f8c24/models/inkling-2-mini/events/inkling-2-mini-q2-rtx5070-cuda-2026-12-06/REPORT.md">Original report</a>
<a href="#inkling-2-mini-q2-rtx5070-cuda-2026-12-06-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="inkling-2-mini-q2-rtx5070-cuda-2026-12-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Long Context + Model/Core (2026-12-06). Event: inkling-2-mini-q2-rtx5070-cuda-2026-12-06. Configuration: inkling-2-mini-q2-rtx5070-cuda-on-2026-12-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/0249fb3afa122619a0ec6f4096335fe17c4f8c24/models/inkling-2-mini/events/inkling-2-mini-q2-rtx5070-cuda-2026-12-06/REPORT.md.</p>
<p><a href="#inkling-2-mini-q2-rtx5070-cuda-2026-12-06" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

**Operational completion:** Core delivered 70/70 generation exchanges across 61 identities, including repeats and multi-call tasks. The Advanced section delivered 2/2 dispatched exchanges across three planned identities. No zero-response deadlines or operational interruptions were recorded. Completed-exchange median native decode/prefill: Core 109.128 / 443.384 tok/s; Advanced 101.004 / 1,183.305 tok/s. Core nonstreaming first HTTP body byte/end-to-end medians were 2,538.524 / 2,538.543 ms (64 requests). Core streaming TTFT/end-to-end medians were 1,980.209 / 2,496.192 ms (six requests). Advanced first HTTP body byte/end-to-end medians were 11,844.316 / 11,844.337 ms (two nonstreaming requests). First body byte is not token TTFT; time to first semantically usable answer or tool invocation was unavailable. Successful delivery does not imply correctness.

**Memory:** CUDA weights 8,444.07 MiB; CPU-mapped weights 883.41 MiB, not a measurement of resident host RAM. Global f16 KV 512 MiB, compact SWA f16 KV 200 MiB, recurrent state 3.66 MiB, CUDA compute buffer 50.83 MiB. Admission sampled up to 9,498 MiB on a device reporting 12,227 MiB capacity. Allocations and sampling do not predict continuous maximum memory or fit in unrestricted conditions. Full numerical parity between the original and converted weights was not established.

Four blinded rubric judgments were retained (three PASS, one FAIL; calibration 11/11). The independent scientific reviewer assessed supplied projections, not raw files or their own replay. The separate operator replay reconstructed 61 Core and two Advanced attempt-bearing identities and verified one terminal geometry record: 64 inventory identities examined, 63 with attempts. Owner acceptance is distinct from both reviews.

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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-other"><strong>1</strong> NOT_RUN</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-other" style="flex-grow:1"></span></div>
</div>

**Negative or limited outcomes:** 1 NOT_RUN (No finalized measurement).

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-lc-retention-01` · NOT_RUN · NOT_APPLICABLE · NOT_RUN · NOT_APPLICABLE · No finalized measurement · NONE

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>56</strong> PASS</li><li class="is-fail"><strong>2</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:56"></span><span class="is-fail" style="flex-grow:2"></span></div>
</div>

1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 58 PASS, 2 FAIL, 1 NOT_EVALUABLE.

**Negative or limited outcomes:** 2 FAIL; 1 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `hall-fake-cuda` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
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
| context | 8 | 0 | 8 | 8 | COMPLETE |
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 1 | 6 | 6 | COMPLETE |
| reliability | 18 | 1 | 20 | 19 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **9.27 GiB** (9,950,986,240 bytes).


<a id="inkling-2-mini-q2-rtx5070-cuda-2026-12-06-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">107.5–108.2 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:53.726267005531%;--plot-width:0.368851027664%"></b><i style="--plot-x:53.726267005531%;--plot-y:25.000000000000%"></i><i style="--plot-x:54.095118033196%;--plot-y:50.000000000000%"></i><i style="--plot-x:54.076930311295%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 4,052 input tokens</span><span class="lab-repeat-value">100.2–100.7 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:50.095330666567%;--plot-width:0.238525537870%"></b><i style="--plot-x:50.333856204437%;--plot-y:25.000000000000%"></i><i style="--plot-x:50.110467403515%;--plot-y:50.000000000000%"></i><i style="--plot-x:50.095330666567%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">0.1463–0.2029 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:3.657595149889%;--plot-width:1.415077125239%"></b><i style="--plot-x:5.072672275128%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.664161325105%;--plot-y:50.000000000000%"></i><i style="--plot-x:3.657595149889%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 4,052 input tokens</span><span class="lab-repeat-value">3.758–3.792 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:93.937795424972%;--plot-width:0.868978499966%"></b><i style="--plot-x:93.937795424972%;--plot-y:25.000000000000%"></i><i style="--plot-x:94.805615249970%;--plot-y:50.000000000000%"></i><i style="--plot-x:94.806773924938%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-06 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 32 input tokens</span><span class="lab-repeat-value">193.5–287.8 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:9.675390643897%;--plot-width:4.714910293271%"></b><i style="--plot-x:9.675390643897%;--plot-y:25.000000000000%"></i><i style="--plot-x:14.390300937168%;--plot-y:50.000000000000%"></i><i style="--plot-x:14.375044922015%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 4,052 input tokens</span><span class="lab-repeat-value">1,084–1,094 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:54.200759506201%;--plot-width:0.495594736115%"></b><i style="--plot-x:54.696354242315%;--plot-y:25.000000000000%"></i><i style="--plot-x:54.216409642707%;--plot-y:50.000000000000%"></i><i style="--plot-x:54.200759506201%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>500</span><span>1,000</span><span>1,500</span><span>2,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 32 input tokens</strong> (Native timing): 107.45253401106294, 108.19023606639117, 108.15386062259005 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 4,052 input tokens</strong> (Native timing): 100.66771240887317, 100.22093480702982, 100.19066133313395 tok/s</li>
<li><strong>Time to first token · Short workload · 32 input tokens</strong> (Recorded TTFT): 0.20290689100511372, 0.14656645300419768, 0.14630380599555792 s</li>
<li><strong>Time to first token · Substantial workload · 4,052 input tokens</strong> (Recorded TTFT): 3.7575118169988855, 3.7922246099988115, 3.792270956997527 s</li>
<li><strong>Prompt processing · Short workload · 32 input tokens</strong> (Native prefill): 193.50781287794496, 287.80601874336696, 287.5008984403076 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 4,052 input tokens</strong> (Native prefill): 1,093.9270848463023, 1,084.328192854138, 1,084.0151901240117 tok/s</li>
</ul></details>


<a id="inkling-2-mini-q2-rtx5070-cuda-2026-12-06-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/0249fb3afa122619a0ec6f4096335fe17c4f8c24/models/inkling-2-mini/events/inkling-2-mini-q2-rtx5070-cuda-2026-12-06/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `inkling-2-mini-q2-rtx5070-cuda-on-2026-12-06` |
| Model | inkling-2-mini |
| Producer (model catalog) | Thinking Machines Lab |
| Tested artifact | inkling-2-mini |
| Precision | GSQ-RCO Q2_K_XL |
| Artifact SHA-256 | `df264db473adf61660f1968726646a73599e295e882d6a120f675363bd8179e0` |
| Campaign | `inkling-2-mini-q2-rtx5070-cuda-2026-12-06` |
| Record date | 2026-12-06 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b13024-2ed8d0971bdc7b488dd58d21fd6ce1a0dc2b5737 |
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

**56 PASS / 2 FAIL / 1 BUDGET_LIMITED across 59 capability identities.** Both distinct scientific performance workloads completed, for 61 finalized Core identities. Core Coding 5/5, structured output 2/2 and scored tools 3/3. Stale-config diagnosis and strict extraction were scored failures. The false-premise case used all 4,096 completion tokens in reasoning without a visible answer. That was a generation budget limit, not a demonstrated incorrect final answer or an operational timeout.

##### Practical Context: measured prompt geometry

`practical-context/3`: **8 PASS / 0 FAIL / 0 BUDGET_LIMITED**. Each workload reserved 4,096 output tokens. The largest passing rendered prompt was 8,175 tokens; the configured 16,384-token capacity is not a demonstrated useful-context maximum.

| Workload and seed | Target tokens | Rendered tokens | Outcome |
|---|---:|---:|---|
| Family A · 314159 | 3,072 | 3,048 | PASS |
| Family A · 42 | 3,072 | 3,050 | PASS |
| Family A · 314159 | 4,096 | 4,065 | PASS |
| Family A · 42 | 4,096 | 4,067 | PASS |
| Family A · 314159 | 8,192 | 8,160 | PASS |
| Family A · 42 | 8,192 | 8,175 | PASS |
| Multi-Document · 42 | 6,144 | 6,084 | PASS |
| Multi-Document · 42 | 8,192 | 8,165 | PASS |

##### Advanced Long Context: outcomes

`long-context-advanced/1`: **COMPLETED_PARTIAL. Two PASS; one TECHNICAL_INFEASIBLE / NOT_RUN.** Retrieval passed at 9,216 rendered prompt tokens and synthesis passed at 9,271. Retention required 13,785 rendered prompt tokens plus 4,096 output reserve, 17,881 tokens total. That exceeds the configured 16,384 by 1,497. No retention generation was dispatched and no retention score exists. The prospective `capability-witness/2` order was Long Context → Reasoning → Tool Use → Coding. The other three were eligible but deferred under the one-section resource policy.


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-06: Thinking Machines Lab Inkling 2 Mini: Model/Core and partial Advanced Long Context

HUMAN_ACCEPTED: exact RTX 5070 CUDA deployment

Configuration: GSQ-RCO Q2_K_XL: llama.cpp / RTX 5070 CUDA, high effort 0.9 · `inkling-2-mini-q2-rtx5070-cuda-on-2026-12-06`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="inkling-2-mini-localmaxxing-2026-12-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-06">2026-12-06</time>
<h3><a href="#inkling-2-mini-localmaxxing-2026-12-06">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">GSQ-RCO Q2_K_XL · RTX 5070 · llama.cpp (CUDA) b13024</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>107.78 tok/s native generation on RTX 5070 CUDA (GSQ-RCO Q2_K_XL); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/0249fb3afa122619a0ec6f4096335fe17c4f8c24/models/inkling-2-mini/events/inkling-2-mini-localmaxxing-2026-12-06/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="inkling-2-mini-localmaxxing-2026-12-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-06). Event: inkling-2-mini-localmaxxing-2026-12-06. Configuration: inkling-2-mini-q2-rtx5070-cuda-localmaxxing-2026-12-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/0249fb3afa122619a0ec6f4096335fe17c4f8c24/models/inkling-2-mini/events/inkling-2-mini-localmaxxing-2026-12-06/REPORT.md.</p>
<p><a href="#inkling-2-mini-localmaxxing-2026-12-06" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF?run=cmxcbo0zu00nbqm01wxj0k75s) (`cmxcbo0zu00nbqm01wxj0k75s`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 107.778 tok/s |
| Native prefill | 777.642 tok/s |
| Streaming TTFT | 328.964 ms |
| Client end-to-end duration | 9.790 s |
| Native prompt / emitted tokens | 227 / 1,024 |
| Native decode steps | 1,023 |
| Sampled run-wide peak VRAM | 9,488 MiB |

###### Tested deployment

NVIDIA GeForce RTX 5070 / CUDA; llama.cpp `b13024-2ed8d0971bdc7b488dd58d21fd6ce1a0dc2b5737`. Native SM120a CUDA; native high reasoning effort 0.9; Flash Attention on; compact f16 sliding-window KV; one slot; 16,384 configured context; no speculative decoding. Not a serving recommendation.

[GSQ-RCO Q2_K_XL artifact](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF/blob/f0da1097633dd7c2f5733e4077cff861be122245/Inkling-2-Mini-GSQ-RCO-Q2_K_XL.gguf); 9,792,516,224 bytes; SHA-256 `df264db473adf61660f1968726646a73599e295e882d6a120f675363bd8179e0`. Apache-2.0 with the [publisher Model Acceptable Use Policy](https://thinkingmachines.ai/model-acceptable-use-policy/). No weights redistributed.

###### Measurement scope

Canonical `code-v1`; one slot, greedy sampling, two warmups and five timed streams; `cache_prompt:false` and zero native cache hits. Decode, prefill, TTFT and duration use the same representative median-decode repeat (`timed-3`). TTFT is measured at the first streamed reasoning or content delta, not the first usable final answer. Sampled VRAM is run-wide, not a per-repeat value. This is a dedicated performance benchmark, not part of WELP science, a model quality measure or a serving recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-06: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: GSQ-RCO Q2_K_XL: llama.cpp / RTX 5070 CUDA, high effort 0.9 (cache-disabled benchmark) · `inkling-2-mini-q2-rtx5070-cuda-localmaxxing-2026-12-06`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Thinking Machines Lab Inkling 2 Mini: Model/Core and partial Advanced Long Context (2026-12-06)](#inkling-2-mini-q2-rtx5070-cuda-2026-12-06).
- Performance is deployment-attributed, never model-quality credit. [Thinking Machines Lab Inkling 2 Mini: Model/Core and partial Advanced Long Context (2026-12-06)](#inkling-2-mini-q2-rtx5070-cuda-2026-12-06).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Thinking Machines Lab Inkling 2 Mini: Model/Core and partial Advanced Long Context (2026-12-06)](#inkling-2-mini-q2-rtx5070-cuda-2026-12-06).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>GSQ-RCO Q2_K_XL: llama.cpp / RTX 5070 CUDA, high effort 0.9<small>GGUF · GSQ-RCO Q2_K_XL · llama.cpp b13024 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: GSQ-RCO Q2_K_XL: llama.cpp / RTX 5070 CUDA, high effort 0.9.
- Profile identity: `inkling-2-mini-q2-rtx5070-cuda-on-2026-12-06`.
- Status: current.
- Deployment topology (as recorded): Native SM120a CUDA; native high reasoning effort 0.9; Flash Attention on; compact f16 sliding-window KV; one slot; 16,384 configured context; no speculative decoding. Not a serving recommendation. Scientific workloads use their recorded cache settings; weight buffers: 8,444.07 MiB CUDA and 883.41 MiB CPU-mapped.
- Artifact (as recorded): ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF; revision f0da1097633dd7c2f5733e4077cff861be122245; GGUF GSQ-RCO Q2_K_XL; 9792516224 bytes; SHA-256 df264db473adf61660f1968726646a73599e295e882d6a120f675363bd8179e0
- Artifact revision: f0da1097633dd7c2f5733e4077cff861be122245.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b13024-2ed8d0971bdc7b488dd58d21fd6ce1a0dc2b5737.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.2, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/inkling-2-mini/profiles/inkling-2-mini-q2-rtx5070-cuda-on-2026-12-06/profile.json)

Events on this configuration:

- [Thinking Machines Lab Inkling 2 Mini: Model/Core and partial Advanced Long Context (2026-12-06)](/evaluations/inkling-2-mini#inkling-2-mini-q2-rtx5070-cuda-2026-12-06); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>GSQ-RCO Q2_K_XL: llama.cpp / RTX 5070 CUDA, high effort 0.9 (cache-disabled benchmark)<small>GSQ-RCO Q2_K_XL · llama.cpp (CUDA) b13024 · RTX 5070 · 1 event</small></summary>

- Full profile name: GSQ-RCO Q2_K_XL: llama.cpp / RTX 5070 CUDA, high effort 0.9 (cache-disabled benchmark).
- Profile identity: `inkling-2-mini-q2-rtx5070-cuda-localmaxxing-2026-12-06`.
- Status: current.
- Deployment topology (as recorded): Native SM120a CUDA; native high reasoning effort 0.9; Flash Attention on; compact f16 sliding-window KV; one slot; 16,384 configured context; no speculative decoding. Not a serving recommendation. Dedicated code-v1 performance only, greedy sampling and cache disabled.
- Artifact (as recorded): ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF; revision f0da1097633dd7c2f5733e4077cff861be122245; GGUF GSQ-RCO Q2_K_XL; 9792516224 bytes; SHA-256 df264db473adf61660f1968726646a73599e295e882d6a120f675363bd8179e0
- Runtime (as recorded): llama.cpp (CUDA) b13024-2ed8d0971bdc7b488dd58d21fd6ce1a0dc2b5737.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/inkling-2-mini/profiles/inkling-2-mini-q2-rtx5070-cuda-localmaxxing-2026-12-06/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-06)](/evaluations/inkling-2-mini#inkling-2-mini-localmaxxing-2026-12-06); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models/inkling-2-mini)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-06 Advanced Long Context + Model/Core</summary>

- Campaign: `inkling-2-mini-q2-rtx5070-cuda-2026-12-06`
- Export disposition: WEBSITE_READY; publication date 2026-12-06
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/0249fb3afa122619a0ec6f4096335fe17c4f8c24/models/inkling-2-mini/events/inkling-2-mini-q2-rtx5070-cuda-2026-12-06/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-06
- Historical acceptance basis (including publication scope at the time, not current site status): Owner accepted Inkling Model/Core and the measured partial Advanced Long Context section for the exact Q2_K_XL deployment, conditional on qualification and immutable readback of WELP v1.3.1. Operator replay confirms 61 Core and two Advanced attempt-bearing identities and one separate technical non-dispatch. The independent scientific review used supplied projections, not independent raw-file replay. The original WELP v1.3.0 execution record and its original visibility disposition are unchanged.
- Review source SHA-256: `53c20fcd747731ef2571be1037ca11e374da1fc6c85799226b864116e878fef0`

| Section | Manifest SHA-256 |
|---|---|
| advanced-long-context | `c142d870beb667b010a949c4843360a1f432d9e9a406dff05ed27c8bc782bd0d` |
| baseline | `8128d4c49164e4c05dc3c2fd0dfe099e5fbb9f726e97c7d468e4457d8b26c0ed` |

- Artifact revision: f0da1097633dd7c2f5733e4077cff861be122245
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-06`, event_id `inkling-2-mini-q2-rtx5070-cuda-2026-12-06`, event_type `welp-recharacterization`, model_id `inkling-2-mini`, profile_id `inkling-2-mini-q2-rtx5070-cuda-on-2026-12-06`
- Export source pin: repository-cache WumboLabs/evaluations @ `0249fb3afa122619a0ec6f4096335fe17c4f8c24` path models/inkling-2-mini/events/inkling-2-mini-q2-rtx5070-cuda-2026-12-06/website-publication.json sha256 `5b020b710909cead1f810b6fc755ff8669ce0ac570e18d6ae03dd05c6f9c8cb9`

<p><small>Historical publication provenance note (as recorded): Owner-dated acceptance 2026-12-06; decision-source SHA-256 53c20fcd747731ef2571be1037ca11e374da1fc6c85799226b864116e878fef0.</small></p>

</details>

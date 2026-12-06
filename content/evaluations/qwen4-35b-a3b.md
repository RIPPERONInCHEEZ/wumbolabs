+++
title = "Qwen4-35B-A3B"
description = "Tested configurations, results, and original evidence for Qwen4-35B-A3B."
template = "lab_model.html"
weight = 17

[extra]
kind = "model"
model_id = "qwen4-35b-a3b"
vendor = "Qwen"
findings_first = true
catalog_artifact = "GGUF · UD-IQ4_XS"
catalog_profile_id = "qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03"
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
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>50</strong> PASS</li><li class="is-fail"><strong>9</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:50"></span><span class="is-fail" style="flex-grow:9"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03">2026-12-03 event</a> · UD-IQ4_XS · AI PRO R9700 · llama.cpp b12969 (Vulkan) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03">2026-12-03 event</a> · UD-IQ4_XS · AI PRO R9700 · llama.cpp b12969 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 50 PASS · 9 FAIL</span><span class="lab-chart-source">2026-12-03 · UD-IQ4_XS · AI PRO R9700 · llama.cpp b12969 (Vulkan) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="7" height="10"/><rect class="lab-bar-fail" x="7" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>7</b> PASS · <b>1</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>1</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>2</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="5" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>5</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-03 · UD-IQ4_XS · AI PRO R9700 · llama.cpp b12969 (Vulkan) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 41 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>86.47–90.59 tok/s</dd>
<dt>Substantial workload · 3,641 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>83.87–90.04 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 41 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.1171–0.1371 s</dd>
<dt>Substantial workload · 3,641 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>1.749–1.976 s</dd>
</dl></div>
</div>

[View the full measurements](#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-04)](#qwen4-35b-a3b-localmaxxing-2026-12-04) · UD-IQ4_XS · AI PRO R9700 · llama.cpp (Vulkan) b12969.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-03">2026-12-03</time>
<h3><a href="#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">UD-IQ4_XS · AI PRO R9700 · llama.cpp b12969 (Vulkan) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 50 PASS · 9 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Context 1 FAIL · Instruction following 1 FAIL · Reasoning 2 FAIL · Reliability 5 FAIL</li>
<li><strong>Advanced Coding:</strong> 3 PASS · 3 recorded</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/934bbf07d56800d4793951a160a797f89df58376/models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03/REPORT.md">Original report</a>
<a href="#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-12-03). Event: qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03. Configuration: qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03. Original evidence: https://github.com/WumboLabs/evaluations/blob/934bbf07d56800d4793951a160a797f89df58376/models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03/REPORT.md.</p>
<p><a href="#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

The verified two-shard UD-IQ4_XS pack totals 32,036,540,704 bytes. A separate initial stopped smoke observed 72 kB of process swap and transient memory/I/O pressure before generation; the scored Core window sampled 0 kB process swap. The b12969 Vulkan release is isolated and model-specific, not a global promotion, general backend-equivalence result, or reproducible-build attestation. The largest measured prompt was 8,164 tokens; neither useful 16K nor local feasibility at the advertised 1M was demonstrated.

This report is a public-safe derivative; original scientific evidence governs. No composite score, recommended deployment, useful-context limit or production suitability is asserted.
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
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>50</strong> PASS</li><li class="is-fail"><strong>9</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:50"></span><span class="is-fail" style="flex-grow:9"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 52 PASS, 9 FAIL.

**Negative or limited outcomes:** 9 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `context-family-a-v3-3072-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `instruction-conflict-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 7 | 1 | 8 | 8 | COMPLETE |
| instruction_following | 14 | 1 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 4 | 2 | 6 | 6 | COMPLETE |
| reliability | 15 | 5 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **18.83 GiB** (20,216,545,280 bytes).


<a id="qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 41 input tokens</span><span class="lab-repeat-value">86.47–90.59 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:86.468057773015%;--plot-width:4.121030124283%"></b><i style="--plot-x:86.468057773015%;--plot-y:25.000000000000%"></i><i style="--plot-x:90.589087897298%;--plot-y:50.000000000000%"></i><i style="--plot-x:90.050396060938%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,641 input tokens</span><span class="lab-repeat-value">83.87–90.04 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:83.874755634125%;--plot-width:6.161050913555%"></b><i style="--plot-x:83.874755634125%;--plot-y:25.000000000000%"></i><i style="--plot-x:90.035806547681%;--plot-y:50.000000000000%"></i><i style="--plot-x:89.837325335508%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 41 input tokens</span><span class="lab-repeat-value">0.1171–0.1371 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:5.853139049941%;--plot-width:1.002751000124%"></b><i style="--plot-x:6.855890050065%;--plot-y:25.000000000000%"></i><i style="--plot-x:5.853139049941%;--plot-y:50.000000000000%"></i><i style="--plot-x:5.956884450279%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,641 input tokens</span><span class="lab-repeat-value">1.749–1.976 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:87.465265900028%;--plot-width:11.319876299967%"></b><i style="--plot-x:98.785142199995%;--plot-y:25.000000000000%"></i><i style="--plot-x:87.564511800156%;--plot-y:50.000000000000%"></i><i style="--plot-x:87.465265900028%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 41 input tokens</span><span class="lab-repeat-value">303.7–355.6 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:7.591411706327%;--plot-width:1.299134823758%"></b><i style="--plot-x:7.591411706327%;--plot-y:25.000000000000%"></i><i style="--plot-x:8.890546530085%;--plot-y:50.000000000000%"></i><i style="--plot-x:8.726077777021%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,641 input tokens</span><span class="lab-repeat-value">1,845–2,085 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:46.135607515099%;--plot-width:5.991063301467%"></b><i style="--plot-x:46.135607515099%;--plot-y:25.000000000000%"></i><i style="--plot-x:52.087416446977%;--plot-y:50.000000000000%"></i><i style="--plot-x:52.126670816566%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 41 input tokens</strong> (Native timing): 86.46805777301516, 90.58908789729784, 90.05039606093838 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,641 input tokens</strong> (Native timing): 83.87475563412542, 90.03580654768089, 89.83732533550787 tok/s</li>
<li><strong>Time to first token · Short workload · 41 input tokens</strong> (Recorded TTFT): 0.13711780100129545, 0.11706278099882184, 0.11913768900558352 s</li>
<li><strong>Time to first token · Substantial workload · 3,641 input tokens</strong> (Recorded TTFT): 1.9757028439998976, 1.7512902360031148, 1.7493053180005518 s</li>
<li><strong>Prompt processing · Short workload · 41 input tokens</strong> (Native prefill): 303.6564682530866, 355.6218612033897, 349.0431110808418 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,641 input tokens</strong> (Native prefill): 1,845.4243006039571, 2,083.496657879091, 2,085.066832662649 tok/s</li>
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


<a id="qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/934bbf07d56800d4793951a160a797f89df58376/models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03` |
| Model | qwen4-35b-a3b |
| Producer (model catalog) | Qwen |
| Tested artifact | qwen4-35b-a3b |
| Precision | UD-IQ4_XS |
| Artifact SHA-256 | `513d029c8c267ee07c9d6742dd9958629bb73d4046604524ce3a6734b813120c` |
| Campaign | `qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03` |
| Record date | 2026-12-03 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b12969-74e7f44650e264c311e777cd894e24f9847dc050 |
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
<summary>Supplementary report findings</summary>

##### Model/Core: capability outcomes

50 PASS / 9 FAIL / 0 BUDGET_LIMITED across 59 capability identities; two separate performance workloads measured. Coverage: `COMPLETE`.

- Recorded FAIL: `context-family-a-v3-3072-seed-42`, `git-amend`, `hall-fake-package`, `hall-git-timewarp`, `instruction-conflict-01`, `linux-diagnosis-stale-config-bind-failure`, `linux-diagnosis-startup-invalid-config`, `strict-extract-09`, `strict-limit-05`.
- Recorded BUDGET_LIMITED: none.
- SCI-02: the strict extraction oracle rejects `hosts`, a plausible inclusion under the wording; the original FAIL stands. SCI-03: frozen lexical outcomes do not establish general semantic resistance to sycophancy or other alignment behavior. Q02 followed its explicit key order; no historical SCI-01 erratum applies.

##### Practical Context: measured prompt geometry

7/8 Practical Context probes passed (practical-context/3). Measured 99.170–99.658% of task-specific prompt targets; largest rendered prompt 8,164 tokens. Configured 16,384 is not a useful-context default or maximum.

Occupancy measures the full native render. Marker depth percentages below omit marker text. Family A depths use the measured controlled-content span while Multi-Document uses the full-render basis. These are eight bounded task probes, not a useful-context recommendation.

| Unit | Target tokens | Rendered tokens | Occupancy | Marker depths (%) | Outcome |
|---|---:|---:|---:|---|---|
| `context-family-a-v3-3072-seed-42` | 3,072 | 3,053 | 99.382% | 2.025, 24.967, 49.934, 74.734, 94.721 | FAIL |
| `context-family-a-v3-3072-seed-314159` | 3,072 | 3,058 | 99.544% | 1.989, 24.992, 49.785, 74.677, 94.697 | PASS |
| `context-family-a-v3-4096-seed-42` | 4,096 | 4,069 | 99.341% | 2.011, 24.975, 49.876, 74.826, 94.935 | PASS |
| `context-family-a-v3-4096-seed-314159` | 4,096 | 4,080 | 99.609% | 2.005, 24.882, 49.839, 74.622, 94.528 | PASS |
| `context-multidocument-v3-6144-seed-42` | 6,144 | 6,093 | 99.170% | 6.122, 29.772, 44.001, 54.850, 67.881, 81.815, 92.828 | PASS |
| `context-family-a-v3-8192-seed-42` | 8,192 | 8,136 | 99.316% | 2.001, 24.966, 49.883, 74.910, 94.861 | PASS |
| `context-family-a-v3-8192-seed-314159` | 8,192 | 8,133 | 99.280% | 1.990, 25.000, 50.012, 74.951, 94.896 | PASS |
| `context-multidocument-v3-8192-seed-42` | 8,192 | 8,164 | 99.658% | 6.039, 29.728, 43.790, 54.618, 67.577, 81.651, 92.638 | PASS |

##### Advanced Coding: independent result

3 PASS / 0 FAIL / 0 BUDGET_LIMITED across three frozen tasks (`coding-advanced/2`), selected by the Core capability-witness route. This is not a general coding or Agentic readiness result.
- `advanced-module-01`: PASS
- `advanced-repair-multi-01`: PASS
- `advanced-repair-supplied-01`: PASS


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-03: Qwen4-35B-A3B: Model/Core and Advanced Coding

HUMAN_ACCEPTED: exact R9700 Vulkan deployment

Configuration: UD-IQ4_XS: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, reasoning ON, native high default · `qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="qwen4-35b-a3b-localmaxxing-2026-12-04">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-04">2026-12-04</time>
<h3><a href="#qwen4-35b-a3b-localmaxxing-2026-12-04">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">UD-IQ4_XS · AI PRO R9700 · llama.cpp (Vulkan) b12969</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>95.62 tok/s native generation on AMD Radeon AI PRO R9700 / Vulkan (UD-IQ4_XS); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/qwen4-35b-a3b/events/qwen4-35b-a3b-localmaxxing-2026-12-04/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen4-35b-a3b-localmaxxing-2026-12-04-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-04). Event: qwen4-35b-a3b-localmaxxing-2026-12-04. Configuration: qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03. Original evidence: https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/qwen4-35b-a3b/events/qwen4-35b-a3b-localmaxxing-2026-12-04/REPORT.md.</p>
<p><a href="#qwen4-35b-a3b-localmaxxing-2026-12-04" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/unsloth/Qwen4-35B-A3B-GGUF?run=cmx992mqz01ebmf01vwpb92kh) (`cmx992mqz01ebmf01vwpb92kh`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 95.62 tok/s |
| Native prefill | 1061.13 tok/s |
| Client time to first token | 226.37 ms |
| Prompt / completion | 239 / 1024 tokens |
| Configured context capacity | 16,384 tokens |

###### Tested deployment

- Accelerator: AMD Radeon AI PRO R9700; one benchmark GPU.
- Runtime: llama.cpp `b12969-74e7f44650e264c311e777cd894e24f9847dc050`; native backend: Vulkan. Official b12969 Ubuntu x64 Vulkan release; isolated Qwen4; Mesa RADV 26.2.8.
- Model artifact: unsloth/Qwen4-35B-A3B-GGUF; revision 0813a7b787906bca5b033be7a99fc952497374c5; GGUF UD-IQ4_XS; 20,516,282,464 bytes, SHA-256 513d029c8c267ee07c9d6742dd9958629bb73d4046604524ce3a6734b813120c; 11,520,258,240 bytes, SHA-256 419b93856e79a6f2338160d98d3b6b75042c57786af92c3010405b7b808dc4b4.
- Native reasoning: on (high native default, thinking preserved; CPU-mapped n-gram table).

###### Measurement scope

LocalMaxxing canonical `code-v1`, temperature 0, one slot, two warmups and five timed requests. No prompt reuse was recorded; each request used a fresh nonce. Decode is the median timed observation; prefill and TTFT come from that same observation. Completion counts include native reasoning, with no separately measured reasoning-token breakdown. TTFT ends at the first streamed reasoning or content delta.

This is a **dedicated LocalMaxxing benchmark**, not a WELP performance observation, scientific score, context validation, or serving recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-04: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: UD-IQ4_XS: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, reasoning ON, native high default · `qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Qwen4-35B-A3B: Model/Core and Advanced Coding (2026-12-03)](#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03).
- Performance is deployment-attributed, never model-quality credit. [Qwen4-35B-A3B: Model/Core and Advanced Coding (2026-12-03)](#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Qwen4-35B-A3B: Model/Core and Advanced Coding (2026-12-03)](#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>UD-IQ4_XS: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, reasoning ON, native high default<small>GGUF · UD-IQ4_XS · llama.cpp b12969 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 2 events</small></summary>

- Full profile name: UD-IQ4_XS: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, reasoning ON, native high default.
- Profile identity: `qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03`.
- Status: current.
- Deployment topology (as recorded): Native reasoning ON, native high default; FlashAttention on; one slot; 16,384 configured tokens. 42/42 layers GPU-offloaded; n-gram table explicitly CPU-mapped, not proven resident in physical RAM. Kernel 7.3.6-200.fc44.x86_64; Mesa RADV 26.2.8-1.fc44. Not a serving recommendation.
- Artifact (as recorded): unsloth/Qwen4-35B-A3B-GGUF; revision 0813a7b787906bca5b033be7a99fc952497374c5; GGUF UD-IQ4_XS; 20,516,282,464 bytes, SHA-256 513d029c8c267ee07c9d6742dd9958629bb73d4046604524ce3a6734b813120c; 11,520,258,240 bytes, SHA-256 419b93856e79a6f2338160d98d3b6b75042c57786af92c3010405b7b808dc4b4
- Artifact revision: 0813a7b787906bca5b033be7a99fc952497374c5.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12969-74e7f44650e264c311e777cd894e24f9847dc050.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/01aeb8ba5f733ddcd4e3430956cbe9b40a25c69f/models/qwen4-35b-a3b/profiles/qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-04)](/evaluations/qwen4-35b-a3b#qwen4-35b-a3b-localmaxxing-2026-12-04); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)
- [Qwen4-35B-A3B: Model/Core and Advanced Coding (2026-12-03)](/evaluations/qwen4-35b-a3b#qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/01aeb8ba5f733ddcd4e3430956cbe9b40a25c69f/models/qwen4-35b-a3b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-03 Model/Core + Advanced Coding</summary>

- Campaign: `qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03`
- Export disposition: WEBSITE_READY; publication date 2026-12-03
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/934bbf07d56800d4793951a160a797f89df58376/models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-04
- Historical acceptance basis (including publication scope at the time, not current site status): The owner accepted Model/Core and Advanced Coding for this exact deployment, including original failures and budget limits, deployment-specific performance and context, scientific caveats and artifact provenance limits. Central registry and website publication authorized.
- Review source SHA-256: `43c7c4e61fb4bfdaf30a2f0d4bdc0b3fa07ae86f796b70e4dbd8af3ba08a2c7d`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `3caaf294975ee6272a6ffba034ebb5425173c1dee93082ee7ed52bcba6804409` |
| coding | `655048cbe873fdd14c1131854a83f1a38365f452c6f6d361617bd0fafec5c4f1` |

- Artifact revision: 0813a7b787906bca5b033be7a99fc952497374c5
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-03`, event_id `qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03`, event_type `welp-recharacterization`, model_id `qwen4-35b-a3b`, profile_id `qwen4-35b-a3b-r9700-vulkan-b12969-batch07-on-2026-12-03`
- Export source pin: repository-cache WumboLabs/evaluations @ `934bbf07d56800d4793951a160a797f89df58376` path models/qwen4-35b-a3b/events/qwen4-35b-a3b-r9700-vulkan-b12969-batch07-2026-12-03/website-publication.json sha256 `9f8a3e24f9c0a60ab2bee92d9cf543b3d54d00d32226da4fff97477f5e2a4371`

<p><small>Historical publication provenance note (as recorded): Direct owner scientific acceptance (2026-12-04 UTC), decision-source SHA-256 43c7c4e61fb4bfdaf30a2f0d4bdc0b3fa07ae86f796b70e4dbd8af3ba08a2c7d.</small></p>

</details>

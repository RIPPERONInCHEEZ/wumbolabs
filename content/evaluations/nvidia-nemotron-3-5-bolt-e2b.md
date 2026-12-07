+++
title = "NVIDIA Nemotron 3.5 Bolt E2B"
description = "Tested configurations, results, and original evidence for NVIDIA Nemotron 3.5 Bolt E2B."
template = "lab_model.html"
weight = 12

[extra]
kind = "model"
model_id = "nvidia-nemotron-3.5-bolt-e2b"
vendor = "NVIDIA"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "nvidia-nemotron-3.5-bolt-e2b-rtx5070-cuda-batch09-on-2026-12-05"
profile_count = 1
event_count = 2
latest_evidence_date = 2026-12-05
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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

<p class="evaluation-card-source"><a href="#nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05">2026-12-05 event</a> · Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>49</strong> PASS</li><li class="is-fail"><strong>10</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:49"></span><span class="is-fail" style="flex-grow:10"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05">2026-12-05 event</a> · Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 49 PASS · 10 FAIL</span><span class="lab-chart-source">2026-12-05 · Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>1</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>1</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="5" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>5</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>1</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>2</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-05 · Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 35 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>181.2–181.3 tok/s</dd>
<dt>Substantial workload · 3,635 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>156.7–156.8 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 35 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.04311–0.04851 s</dd>
<dt>Substantial workload · 3,635 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.2438–0.2622 s</dd>
</dl></div>
</div>

[View the full measurements](#nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-05)](#nemotron-3-5-bolt-e2b-localmaxxing-2026-12-05) · Q4_K_M · RTX 5070 · llama.cpp (CUDA) b12556.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-05">2026-12-05</time>
<h3><a href="#nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05">Advanced Long Context + Model/Core</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Long Context:</strong> 2 PASS, 1 FAIL · 3 recorded</li>
<li><strong>Model/Core:</strong> 49 PASS · 10 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Coding 1 FAIL · Reasoning 1 FAIL · Reliability 5 FAIL · Structured output 1 FAIL · Tool use 2 FAIL</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/nvidia-nemotron-3.5-bolt-e2b/events/nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05/REPORT.md">Original report</a>
<a href="#nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Long Context + Model/Core (2026-12-05). Event: nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05. Configuration: nvidia-nemotron-3.5-bolt-e2b-rtx5070-cuda-batch09-on-2026-12-05. Original evidence: https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/nvidia-nemotron-3.5-bolt-e2b/events/nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05/REPORT.md.</p>
<p><a href="#nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

Core Coding 4/5, Structured Output 1/2 and Tool Use 1/3. Advanced synthesis is a valid scored failure. Sampled device VRAM is not total memory use. Bolt E4B used a different reasoning arm and Advanced section; no relative ranking. No demonstrated maximum context.

The independent reviewers used supplied evidence projections, without disk inspection or independent replay. Canonical offline replay is a separate verification.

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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-fail"><strong>1</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-fail" style="flex-grow:1"></span></div>
</div>

**Negative or limited outcomes:** 1 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-lc-synthesis-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>49</strong> PASS</li><li class="is-fail"><strong>10</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:49"></span><span class="is-fail" style="flex-grow:10"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 51 PASS, 10 FAIL.

**Negative or limited outcomes:** 10 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `repository-timeout-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-limit-05` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-semantics-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-permission-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-recovery-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 4 | 1 | 5 | 5 | COMPLETE |
| context | 8 | 0 | 8 | 8 | COMPLETE |
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 1 | 6 | 6 | COMPLETE |
| reliability | 15 | 5 | 20 | 20 | COMPLETE |
| structured_output | 1 | 1 | 2 | 2 | COMPLETE |
| tool_use | 1 | 2 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **1.92 GiB** (2,065,694,720 bytes).


<a id="nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 35 input tokens</span><span class="lab-repeat-value">181.2–181.3 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:90.624106522893%;--plot-width:0.046524110498%"></b><i style="--plot-x:90.670630633392%;--plot-y:25.000000000000%"></i><i style="--plot-x:90.624106522893%;--plot-y:50.000000000000%"></i><i style="--plot-x:90.659979109898%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,635 input tokens</span><span class="lab-repeat-value">156.7–156.8 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:78.354223774841%;--plot-width:0.066456120389%"></b><i style="--plot-x:78.354223774841%;--plot-y:25.000000000000%"></i><i style="--plot-x:78.363292222745%;--plot-y:50.000000000000%"></i><i style="--plot-x:78.420679895230%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 35 input tokens</span><span class="lab-repeat-value">0.04311–0.04851 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:10.776753493701%;--plot-width:1.350424754492%"></b><i style="--plot-x:12.127178248193%;--plot-y:25.000000000000%"></i><i style="--plot-x:10.776753493701%;--plot-y:50.000000000000%"></i><i style="--plot-x:10.868973251490%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,635 input tokens</span><span class="lab-repeat-value">0.2438–0.2622 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:60.940811999899%;--plot-width:4.607550748915%"></b><i style="--plot-x:65.548362748814%;--plot-y:25.000000000000%"></i><i style="--plot-x:60.940811999899%;--plot-y:50.000000000000%"></i><i style="--plot-x:64.347546249337%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.1</span><span>0.2</span><span>0.3</span><span>0.4</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 35 input tokens</span><span class="lab-repeat-value">1,721–2,312 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:8.604582554823%;--plot-width:2.956492955515%"></b><i style="--plot-x:8.604582554823%;--plot-y:25.000000000000%"></i><i style="--plot-x:11.458878994238%;--plot-y:50.000000000000%"></i><i style="--plot-x:11.561075510339%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,635 input tokens</span><span class="lab-repeat-value">1.709e+04–1.761e+04 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:85.459837402961%;--plot-width:2.612694627819%"></b><i style="--plot-x:85.459837402961%;--plot-y:25.000000000000%"></i><i style="--plot-x:87.619497567866%;--plot-y:50.000000000000%"></i><i style="--plot-x:88.072532030781%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5,000</span><span>10,000</span><span>15,000</span><span>20,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 35 input tokens</strong> (Native timing): 181.34126126678365, 181.24821304578685, 181.31995821979555 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,635 input tokens</strong> (Native timing): 156.70844754968257, 156.7265844454893, 156.84135979045993 tok/s</li>
<li><strong>Time to first token · Short workload · 35 input tokens</strong> (Recorded TTFT): 0.0485087129927706, 0.04310701397480443, 0.04347589300596155 s</li>
<li><strong>Time to first token · Substantial workload · 3,635 input tokens</strong> (Recorded TTFT): 0.26219345099525526, 0.24376324799959548, 0.2573901849973481 s</li>
<li><strong>Prompt processing · Short workload · 35 input tokens</strong> (Native prefill): 1,720.9165109646967, 2,291.7757988475637, 2,312.215102067781 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,635 input tokens</strong> (Native prefill): 17,091.96748059227, 17,523.899513573186, 17,614.506406156113 tok/s</li>
</ul></details>


<a id="nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/nvidia-nemotron-3.5-bolt-e2b/events/nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `nvidia-nemotron-3.5-bolt-e2b-rtx5070-cuda-batch09-on-2026-12-05` |
| Model | nvidia-nemotron-3.5-bolt-e2b |
| Producer (model catalog) | NVIDIA |
| Tested artifact | nvidia-nemotron-3.5-bolt-e2b |
| Precision | Q4_K_M |
| Artifact SHA-256 | `ca72b685d193c997f7a118aa00d95bf82b6ca69de7b91e540b4b602ac570c014` |
| Campaign | `nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05` |
| Record date | 2026-12-05 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7 |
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

49 PASS / 10 FAIL / 0 BUDGET_LIMITED across 59 capability identities; both separate performance workloads measured. Coverage: `COMPLETE`.

- `coding`: `NOT_ELIGIBLE`.
- `long-context`: `ADVANCE`.
- `reasoning`: `DEFERRED`.
- `tool-use`: `NOT_ELIGIBLE`.

##### Practical Context: measured prompt geometry

8/8 Practical Context cases passed. Measured 98.975–99.646% of task-specific targets; largest rendered prompt 8,163 tokens. Configured 16,384 is not a useful-context default or maximum.

Occupancy is the full native render against each frozen target. Depths use the controlled span for family A and full render for Multi-Document.

| Unit | Target tokens | Rendered tokens | Occupancy | Marker depths (%) | Outcome |
|---|---:|---:|---:|---|---|
| `context-family-a-v3-3072-seed-314159` | 3,072 | 3,042 | 99.023% | 1.992, 24.967, 49.900, 74.867, 94.821 | PASS |
| `context-family-a-v3-3072-seed-42` | 3,072 | 3,042 | 99.023% | 1.992, 24.967, 49.900, 74.867, 94.821 | PASS |
| `context-family-a-v3-4096-seed-314159` | 4,096 | 4,054 | 98.975% | 1.988, 25.000, 49.975, 74.975, 94.955 | PASS |
| `context-family-a-v3-4096-seed-42` | 4,096 | 4,054 | 98.975% | 1.988, 25.000, 49.975, 74.975, 94.955 | PASS |
| `context-family-a-v3-8192-seed-314159` | 8,192 | 8,111 | 99.011% | 2.005, 25.009, 50.031, 75.040, 95.050 | PASS |
| `context-family-a-v3-8192-seed-42` | 8,192 | 8,111 | 99.011% | 1.992, 25.009, 50.031, 75.040, 95.050 | PASS |
| `context-multidocument-v3-6144-seed-42` | 6,144 | 6,086 | 99.056% | 6.014, 29.938, 43.838, 54.798, 67.795, 81.893, 92.967 | PASS |
| `context-multidocument-v3-8192-seed-42` | 8,192 | 8,163 | 99.646% | 5.966, 29.732, 43.722, 54.723, 67.610, 81.698, 92.527 | PASS |

##### Advanced Long Context: independent result

2 PASS / 1 FAIL / 0 BUDGET_LIMITED over three witness-selected tasks, `long-context-advanced/1`.

- `advanced-lc-retention-01`: PASS (9,864 native prompt tokens).
- `advanced-lc-retrieval-01`: PASS (6,604 native prompt tokens).
- `advanced-lc-synthesis-01`: FAIL (6,639 native prompt tokens).


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-05: NVIDIA Nemotron 3.5 Bolt E2B: Model/Core and Advanced Long Context

HUMAN_ACCEPTED: exact RTX 5070 CUDA deployment

Configuration: Q4_K_M: llama.cpp / RTX 5070 CUDA, reasoning ON · `nvidia-nemotron-3.5-bolt-e2b-rtx5070-cuda-batch09-on-2026-12-05`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="nemotron-3-5-bolt-e2b-localmaxxing-2026-12-05">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-05">2026-12-05</time>
<h3><a href="#nemotron-3-5-bolt-e2b-localmaxxing-2026-12-05">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp (CUDA) b12556</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>171.32 tok/s native generation on RTX 5070 CUDA (Q4_K_M); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/nvidia-nemotron-3.5-bolt-e2b/events/nemotron-3-5-bolt-e2b-localmaxxing-2026-12-05/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="nemotron-3-5-bolt-e2b-localmaxxing-2026-12-05-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-05). Event: nemotron-3-5-bolt-e2b-localmaxxing-2026-12-05. Configuration: nvidia-nemotron-3.5-bolt-e2b-rtx5070-cuda-batch09-on-2026-12-05. Original evidence: https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/nvidia-nemotron-3.5-bolt-e2b/events/nemotron-3-5-bolt-e2b-localmaxxing-2026-12-05/REPORT.md.</p>
<p><a href="#nemotron-3-5-bolt-e2b-localmaxxing-2026-12-05" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-2GB?run=cmxbbt7pb003mnx01hhlb7rms) (`cmxbbt7pb003mnx01hhlb7rms`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 171.32 tok/s |
| Native prefill | 9163.52 tok/s |
| Client time to first token | 46.20 ms |
| Prompt / completion | 226 / 1024 tokens |
| Configured context capacity | 16,384 tokens |
| Sampled peak VRAM | 1,954 MiB |

###### Tested deployment

- Accelerator: NVIDIA GeForce RTX 5070 / CUDA; one GPU.
- Runtime: llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7`; native SM120a, CUDA 12.8.1; NVIDIA driver 595.112.07.
- Model artifact: nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-2GB; revision 2d9e14bfc11f514814d65fd3c1f7126ded6cc524; GGUF Q4_K_M; 4094252352 bytes; SHA-256 ca72b685d193c997f7a118aa00d95bf82b6ca69de7b91e540b4b602ac570c014.
- Native reasoning: ON. FlashAttention off. No MTP or speculative decoding.

###### Measurement scope

LocalMaxxing canonical `code-v1`, greedy, one slot, two warmups and five timed requests. No reported prompt reuse. Decode is the median timed observation (timed-2); prefill and TTFT are from that same observation, not separately selected medians. TTFT ends at the first streamed reasoning or content delta. Native token counts are inclusive.

This is a **dedicated LocalMaxxing benchmark**, not WELP science, context validation, or a deployment recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-05: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: Q4_K_M: llama.cpp / RTX 5070 CUDA, reasoning ON · `nvidia-nemotron-3.5-bolt-e2b-rtx5070-cuda-batch09-on-2026-12-05`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [NVIDIA Nemotron 3.5 Bolt E2B: Model/Core and Advanced Long Context (2026-12-05)](#nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05).
- Performance is deployment-attributed, never model-quality credit. [NVIDIA Nemotron 3.5 Bolt E2B: Model/Core and Advanced Long Context (2026-12-05)](#nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [NVIDIA Nemotron 3.5 Bolt E2B: Model/Core and Advanced Long Context (2026-12-05)](#nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / RTX 5070 CUDA, reasoning ON<small>GGUF · Q4_K_M · llama.cpp b12556 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning ON · 2 events</small></summary>

- Full profile name: Q4_K_M: llama.cpp / RTX 5070 CUDA, reasoning ON.
- Profile identity: `nvidia-nemotron-3.5-bolt-e2b-rtx5070-cuda-batch09-on-2026-12-05`.
- Status: current.
- Deployment topology (as recorded): Native reasoning ON; FlashAttention off; FP16 KV; no speculative decoding; one slot; 16,384 configured tokens; NVIDIA 595.112.07; CUDA 12.8.1 native SM120a. Not a serving recommendation. 36/36 reported layer offload; 1,509.51 MiB CUDA weight buffer plus 2,788 MiB CPU-mapped model buffers.
- Artifact (as recorded): nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-2GB; revision 2d9e14bfc11f514814d65fd3c1f7126ded6cc524; GGUF Q4_K_M; 4094252352 bytes; SHA-256 ca72b685d193c997f7a118aa00d95bf82b6ca69de7b91e540b4b602ac570c014
- Artifact revision: 2d9e14bfc11f514814d65fd3c1f7126ded6cc524.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.2, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/nvidia-nemotron-3.5-bolt-e2b/profiles/nvidia-nemotron-3.5-bolt-e2b-rtx5070-cuda-batch09-on-2026-12-05/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-05)](/evaluations/nvidia-nemotron-3-5-bolt-e2b#nemotron-3-5-bolt-e2b-localmaxxing-2026-12-05); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)
- [NVIDIA Nemotron 3.5 Bolt E2B: Model/Core and Advanced Long Context (2026-12-05)](/evaluations/nvidia-nemotron-3-5-bolt-e2b#nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models/nvidia-nemotron-3.5-bolt-e2b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-05 Advanced Long Context + Model/Core</summary>

- Campaign: `nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05`
- Export disposition: WEBSITE_READY; publication date 2026-12-05
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/nvidia-nemotron-3.5-bolt-e2b/events/nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-05
- Historical acceptance basis (including publication scope at the time, not current site status): Accepted exact official Q4_K_M Nemotron Bolt E2B Core and Advanced Long Context. Both performance workloads measured; all eight bounded Practical Context cases passed. Advanced retrieval and retention passed; synthesis failed. Host-mapped weights are additional to device-memory samples. No E4B comparison under unmatched conditions.
- Review source SHA-256: `891975db68ca4b72aa8a62154f5fc944d30ec946380a2593655be5df56c7a1cd`

| Section | Manifest SHA-256 |
|---|---|
| advanced-long-context | `d6fe155823ff09bbeece976d6b758f202a9a9c6b507353c8c86d68d105138b66` |
| baseline | `30b54a4adff20d5de55b078f08f36adf5f695f150a495ff41bb0104b76c10b5a` |

- Artifact revision: 2d9e14bfc11f514814d65fd3c1f7126ded6cc524
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-05`, event_id `nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05`, event_type `welp-recharacterization`, model_id `nvidia-nemotron-3.5-bolt-e2b`, profile_id `nvidia-nemotron-3.5-bolt-e2b-rtx5070-cuda-batch09-on-2026-12-05`
- Export source pin: repository-cache WumboLabs/evaluations @ `c68c3dfb781ea9b84b1c553b60314283c6403129` path models/nvidia-nemotron-3.5-bolt-e2b/events/nvidia-nemotron-35-bolt-e2b-rtx5070-cuda-batch09-2026-12-05/website-publication.json sha256 `5c4a2b62d75f39f6f5a956e31e75172547dcd774a753761a95899870a32762dc`

<p><small>Historical publication provenance note (as recorded): Owner-dated acceptance 2026-12-05; decision-source SHA-256 891975db68ca4b72aa8a62154f5fc944d30ec946380a2593655be5df56c7a1cd.</small></p>

</details>

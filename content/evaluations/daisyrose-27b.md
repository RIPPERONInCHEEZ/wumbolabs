+++
title = "DaisyRose-27B"
description = "Tested configurations, results, and original evidence for DaisyRose-27B."
template = "lab_model.html"
weight = 12

[extra]
kind = "model"
model_id = "daisyrose-27b"
vendor = "RadixArk"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "daisyrose-27b-r9700-vulkan-batch07-on-2026-12-03"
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
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>54</strong> PASS</li><li class="is-fail"><strong>4</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:54"></span><span class="is-fail" style="flex-grow:4"></span></div>
</div>

1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#daisyrose-27b-r9700-vulkan-batch07-2026-12-03">2026-12-03 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Advanced Coding {#advanced-coding-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-other"><strong>1</strong> NOT_EVALUABLE</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-other" style="flex-grow:1"></span></div>
</div>

1 BUDGET_LIMITED.

<p class="evaluation-card-source"><a href="#daisyrose-27b-r9700-vulkan-batch07-2026-12-03">2026-12-03 event</a> · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>58 scored capability checks · 54 PASS · 4 FAIL</span><span class="lab-chart-source">2026-12-03 · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>1</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="16" height="10"/><rect class="lab-bar-fail" x="16" width="3" height="10"/></svg></span><span class="lab-cap-count"><b>16</b> PASS · <b>3</b> FAIL · 19 scored<small>1 measured, not scored</small></span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="3" height="10"/><rect class="lab-bar-fail" x="3" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>3</b> PASS · <b>0</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-03 · Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 71 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>32.21–32.24 tok/s</dd>
<dt>Substantial workload · 3,671 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>31.8–31.8 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 71 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.2695–0.3122 s</dd>
<dt>Substantial workload · 3,671 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>3.754–3.828 s</dd>
</dl></div>
</div>

[View the full measurements](#daisyrose-27b-r9700-vulkan-batch07-2026-12-03-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-04)](#daisyrose-27b-localmaxxing-2026-12-04) · Q4_K_M · AI PRO R9700 · llama.cpp (Vulkan) b12556.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="daisyrose-27b-r9700-vulkan-batch07-2026-12-03">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-03">2026-12-03</time>
<h3><a href="#daisyrose-27b-r9700-vulkan-batch07-2026-12-03">Model/Core + Advanced Coding</a></h3>
<p class="evaluation-condition">Q4_K_M · AI PRO R9700 · llama.cpp b12556 (Vulkan) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 54 PASS · 4 FAIL · 58 scored. 1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reasoning 1 FAIL · Reliability 3 FAIL</li>
<li><strong>Advanced Coding:</strong> 2 PASS, 1 NOT_EVALUABLE · 3 recorded</li>
<li class="evaluation-brief-note">1 BUDGET_LIMITED.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/934bbf07d56800d4793951a160a797f89df58376/models/daisyrose-27b/events/daisyrose-27b-r9700-vulkan-batch07-2026-12-03/REPORT.md">Original report</a>
<a href="#daisyrose-27b-r9700-vulkan-batch07-2026-12-03-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="daisyrose-27b-r9700-vulkan-batch07-2026-12-03-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core + Advanced Coding (2026-12-03). Event: daisyrose-27b-r9700-vulkan-batch07-2026-12-03. Configuration: daisyrose-27b-r9700-vulkan-batch07-on-2026-12-03. Original evidence: https://github.com/WumboLabs/evaluations/blob/934bbf07d56800d4793951a160a797f89df58376/models/daisyrose-27b/events/daisyrose-27b-r9700-vulkan-batch07-2026-12-03/REPORT.md.</p>
<p><a href="#daisyrose-27b-r9700-vulkan-batch07-2026-12-03" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

RadixArk describes an RL-only fine-tune. In Advanced Coding, module generation reached the original 180-second client deadline (180.000162 s observed), without usable client output, usage or a sandbox result. This is a valid budget limit, not a semantic failure. Separately, native logs recorded 278.345 s of decode and 8,854 tokens after generation continued despite the downstream disconnect; these totals do not fill the missing client fields. The next supplied repair took 113.742 s client elapsed including single-slot waiting; its native processing was 14.911 s. The client elapsed is not isolated model latency. The bridge waits for the upstream nonstream response; no Vulkan numerical fault is established.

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
<p class="evaluation-denominator">58 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>54</strong> PASS</li><li class="is-fail"><strong>4</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:54"></span><span class="is-fail" style="flex-grow:4"></span></div>
</div>

1 budget-limited capability check outside the scored denominator. Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 56 PASS, 4 FAIL, 1 NOT_EVALUABLE.

**Negative or limited outcomes:** 4 FAIL; 1 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `hall-fake-cuda` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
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
| reliability | 16 | 3 | 20 | 19 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 3 | 0 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **15.80 GiB** (16,962,813,952 bytes).


<a id="daisyrose-27b-r9700-vulkan-batch07-2026-12-03-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 71 input tokens</span><span class="lab-repeat-value">32.21–32.24 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:80.515116994082%;--plot-width:0.073638213263%"></b><i style="--plot-x:80.515116994082%;--plot-y:25.000000000000%"></i><i style="--plot-x:80.588755207345%;--plot-y:50.000000000000%"></i><i style="--plot-x:80.586278293280%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,671 input tokens</span><span class="lab-repeat-value">31.795258104122134–31.802589097705507 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:79.488145260305%;--plot-width:0.018327483958%"></b><i style="--plot-x:79.506472744264%;--plot-y:25.000000000000%"></i><i style="--plot-x:79.488145260305%;--plot-y:50.000000000000%"></i><i style="--plot-x:79.494269686144%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>10</span><span>20</span><span>30</span><span>40</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 71 input tokens</span><span class="lab-repeat-value">0.2695–0.3122 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:6.737992624949%;--plot-width:1.067890750164%"></b><i style="--plot-x:7.805883375113%;--plot-y:25.000000000000%"></i><i style="--plot-x:6.737992624949%;--plot-y:50.000000000000%"></i><i style="--plot-x:6.759064274956%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,671 input tokens</span><span class="lab-repeat-value">3.754–3.828 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:93.860998499986%;--plot-width:1.831900849902%"></b><i style="--plot-x:95.692899349888%;--plot-y:25.000000000000%"></i><i style="--plot-x:93.860998499986%;--plot-y:50.000000000000%"></i><i style="--plot-x:94.076284000039%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1</span><span>2</span><span>3</span><span>4</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-03 · AI PRO R9700</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 71 input tokens</span><span class="lab-repeat-value">229.1–265.6 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:22.913869668491%;--plot-width:3.650132740976%"></b><i style="--plot-x:22.913869668491%;--plot-y:25.000000000000%"></i><i style="--plot-x:26.564002409467%;--plot-y:50.000000000000%"></i><i style="--plot-x:26.488484970583%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,671 input tokens</span><span class="lab-repeat-value">960.4–979.7 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:96.043233321220%;--plot-width:1.928137474665%"></b><i style="--plot-x:96.043233321220%;--plot-y:25.000000000000%"></i><i style="--plot-x:97.971370795885%;--plot-y:50.000000000000%"></i><i style="--plot-x:97.731958323749%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>250</span><span>500</span><span>750</span><span>1,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 71 input tokens</strong> (Native timing): 32.20604679763293, 32.2355020829382, 32.234511317312034 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,671 input tokens</strong> (Native timing): 31.802589097705507, 31.795258104122134, 31.797707874457757 tok/s</li>
<li><strong>Time to first token · Short workload · 71 input tokens</strong> (Recorded TTFT): 0.31223533500451595, 0.269519704997947, 0.2703625709982589 s</li>
<li><strong>Time to first token · Substantial workload · 3,671 input tokens</strong> (Recorded TTFT): 3.8277159739955096, 3.754439939999429, 3.7630513600015547 s</li>
<li><strong>Prompt processing · Short workload · 71 input tokens</strong> (Native prefill): 229.1386966849117, 265.6400240946726, 264.8848497058286 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,671 input tokens</strong> (Native prefill): 960.4323332122, 979.7137079588462, 977.3195832374915 tok/s</li>
</ul></details>


##### coding (coding-advanced/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>2</strong> PASS</li><li class="is-other"><strong>1</strong> NOT_EVALUABLE</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:2"></span><span class="is-other" style="flex-grow:1"></span></div>
</div>

2 scored; 1 outside the scored denominator.

**Negative or limited outcomes:** 1 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `advanced-module-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET

</details>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


<a id="daisyrose-27b-r9700-vulkan-batch07-2026-12-03-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/934bbf07d56800d4793951a160a797f89df58376/models/daisyrose-27b/events/daisyrose-27b-r9700-vulkan-batch07-2026-12-03/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `daisyrose-27b-r9700-vulkan-batch07-on-2026-12-03` |
| Model | daisyrose-27b |
| Producer (model catalog) | RadixArk |
| Tested artifact | daisyrose-27b |
| Precision | Q4_K_M |
| Artifact SHA-256 | `620ce36cbec7634d41e0edfdb60fd1508979bf15e2628dd891a38e97ddaf8148` |
| Campaign | `daisyrose-27b-r9700-vulkan-batch07-2026-12-03` |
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
<summary>Supplementary report findings</summary>

##### Model/Core: capability outcomes

54 PASS / 4 FAIL / 1 BUDGET_LIMITED across 59 capability identities; two separate performance workloads measured. Coverage: `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`.

- Recorded FAIL: `hall-fake-cuda`, `hall-fake-package`, `linux-diagnosis-stale-config-bind-failure`, `strict-extract-09`.
- Recorded BUDGET_LIMITED: `hall-git-timewarp`.
- SCI-02: the strict extraction oracle rejects `hosts`, a plausible inclusion under the wording; the original FAIL stands. SCI-03: frozen lexical outcomes do not establish general semantic resistance to sycophancy or other alignment behavior. Q02 followed its explicit key order; no historical SCI-01 erratum applies.

##### Practical Context: measured prompt geometry

8/8 Practical Context probes passed (practical-context/3). Measured 99.219–99.719% of task-specific prompt targets; largest rendered prompt 8,169 tokens. Configured 16,384 is not a useful-context default or maximum.

Occupancy measures the full native render. Marker depth percentages below omit marker text. Family A depths use the measured controlled-content span while Multi-Document uses the full-render basis. These are eight bounded task probes, not a useful-context recommendation.

| Unit | Target tokens | Rendered tokens | Occupancy | Marker depths (%) | Outcome |
|---|---:|---:|---:|---|---|
| `context-family-a-v3-3072-seed-42` | 3,072 | 3,060 | 99.609% | 2.038, 24.925, 49.916, 74.641, 94.688 | PASS |
| `context-family-a-v3-3072-seed-314159` | 3,072 | 3,061 | 99.642% | 2.004, 24.983, 49.800, 74.616, 94.689 | PASS |
| `context-family-a-v3-4096-seed-42` | 4,096 | 4,070 | 99.365% | 2.023, 25.006, 49.888, 74.769, 94.954 | PASS |
| `context-family-a-v3-4096-seed-314159` | 4,096 | 4,064 | 99.219% | 2.002, 24.994, 49.987, 74.981, 94.971 | PASS |
| `context-multidocument-v3-6144-seed-42` | 6,144 | 6,102 | 99.316% | 5.982, 29.892, 43.805, 54.884, 67.896, 81.809, 92.740 | PASS |
| `context-family-a-v3-8192-seed-42` | 8,192 | 8,137 | 99.329% | 1.995, 24.957, 49.888, 74.919, 94.870 | PASS |
| `context-family-a-v3-8192-seed-314159` | 8,192 | 8,138 | 99.341% | 1.995, 24.991, 49.969, 74.923, 94.883 | PASS |
| `context-multidocument-v3-8192-seed-42` | 8,192 | 8,169 | 99.719% | 5.937, 29.832, 43.812, 54.682, 67.634, 81.503, 92.704 | PASS |

##### Advanced Coding: independent result

2 PASS / 0 FAIL / 1 BUDGET_LIMITED across three frozen tasks (`coding-advanced/2`), selected by the Core capability-witness route. This is not a general coding or Agentic readiness result.
- `advanced-module-01`: BUDGET_LIMITED
- `advanced-repair-multi-01`: PASS
- `advanced-repair-supplied-01`: PASS


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-03: DaisyRose-27B: Model/Core and Advanced Coding

HUMAN_ACCEPTED: exact R9700 Vulkan deployment

Configuration: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, reasoning ON, native xhigh · `daisyrose-27b-r9700-vulkan-batch07-on-2026-12-03`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="daisyrose-27b-localmaxxing-2026-12-04">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-04">2026-12-04</time>
<h3><a href="#daisyrose-27b-localmaxxing-2026-12-04">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">Q4_K_M · AI PRO R9700 · llama.cpp (Vulkan) b12556</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>32.22 tok/s native generation on AMD Radeon AI PRO R9700 / Vulkan (Q4_K_M); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/daisyrose-27b/events/daisyrose-27b-localmaxxing-2026-12-04/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="daisyrose-27b-localmaxxing-2026-12-04-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-04). Event: daisyrose-27b-localmaxxing-2026-12-04. Configuration: daisyrose-27b-r9700-vulkan-batch07-on-2026-12-03. Original evidence: https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/daisyrose-27b/events/daisyrose-27b-localmaxxing-2026-12-04/REPORT.md.</p>
<p><a href="#daisyrose-27b-localmaxxing-2026-12-04" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/RadixArk/DaisyRose-27B-GGUF?run=cmx9969p201ejmf01f15ysd5q) (`cmx9969p201ejmf01f15ysd5q`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 32.22 tok/s |
| Native prefill | 567.22 tok/s |
| Client time to first token | 476.09 ms |
| Prompt / completion | 269 / 1024 tokens |
| Configured context capacity | 16,384 tokens |

###### Tested deployment

- Accelerator: AMD Radeon AI PRO R9700; one benchmark GPU.
- Runtime: llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7`; native backend: Vulkan. b12556 Release, GGML_VULKAN=ON, Mesa RADV 26.2.8.
- Model artifact: RadixArk/DaisyRose-27B-GGUF; revision 2d4e6ad913f39b085e4eb5a60a32718399b8cb8e; GGUF Q4_K_M; 16,619,308,512 bytes, SHA-256 620ce36cbec7634d41e0edfdb60fd1508979bf15e2628dd891a38e97ddaf8148.
- Native reasoning: on (xhigh).

###### Measurement scope

LocalMaxxing canonical `code-v1`, temperature 0, one slot, two warmups and five timed requests. No prompt reuse was recorded; each request used a fresh nonce. Decode is the median timed observation; prefill and TTFT come from that same observation. Completion counts include native reasoning, with no separately measured reasoning-token breakdown. TTFT ends at the first streamed reasoning or content delta.

This is a **dedicated LocalMaxxing benchmark**, not a WELP performance observation, scientific score, context validation, or serving recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-04: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, reasoning ON, native xhigh · `daisyrose-27b-r9700-vulkan-batch07-on-2026-12-03`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [DaisyRose-27B: Model/Core and Advanced Coding (2026-12-03)](#daisyrose-27b-r9700-vulkan-batch07-2026-12-03).
- Performance is deployment-attributed, never model-quality credit. [DaisyRose-27B: Model/Core and Advanced Coding (2026-12-03)](#daisyrose-27b-r9700-vulkan-batch07-2026-12-03).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [DaisyRose-27B: Model/Core and Advanced Coding (2026-12-03)](#daisyrose-27b-r9700-vulkan-batch07-2026-12-03).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, reasoning ON, native xhigh<small>GGUF · Q4_K_M · llama.cpp b12556 (Vulkan) · AI PRO R9700 · 16,384-token configured capacity · reasoning ON · 2 events</small></summary>

- Full profile name: Q4_K_M: llama.cpp / AMD Radeon AI PRO R9700 / Vulkan, reasoning ON, native xhigh.
- Profile identity: `daisyrose-27b-r9700-vulkan-batch07-on-2026-12-03`.
- Status: current.
- Deployment topology (as recorded): Native reasoning ON, native xhigh; FlashAttention on; one slot; 16,384 configured tokens. 66/66 layers GPU-offloaded. Kernel 7.3.6-200.fc44.x86_64; Mesa RADV 26.2.8-1.fc44. Not a serving recommendation.
- Artifact (as recorded): RadixArk/DaisyRose-27B-GGUF; revision 2d4e6ad913f39b085e4eb5a60a32718399b8cb8e; GGUF Q4_K_M; 16,619,308,512 bytes, SHA-256 620ce36cbec7634d41e0edfdb60fd1508979bf15e2628dd891a38e97ddaf8148
- Artifact revision: 2d4e6ad913f39b085e4eb5a60a32718399b8cb8e.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): AMD Radeon AI PRO R9700.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/daisyrose-27b/profiles/daisyrose-27b-r9700-vulkan-batch07-on-2026-12-03/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-04)](/evaluations/daisyrose-27b#daisyrose-27b-localmaxxing-2026-12-04); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)
- [DaisyRose-27B: Model/Core and Advanced Coding (2026-12-03)](/evaluations/daisyrose-27b#daisyrose-27b-r9700-vulkan-batch07-2026-12-03); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/daisyrose-27b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-03 Model/Core + Advanced Coding</summary>

- Campaign: `daisyrose-27b-r9700-vulkan-batch07-2026-12-03`
- Export disposition: WEBSITE_READY; publication date 2026-12-03
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/934bbf07d56800d4793951a160a797f89df58376/models/daisyrose-27b/events/daisyrose-27b-r9700-vulkan-batch07-2026-12-03/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-04
- Historical acceptance basis (including publication scope at the time, not current site status): The owner accepted Model/Core and Advanced Coding for this exact deployment, including original failures and budget limits, deployment-specific performance and context, scientific caveats and artifact provenance limits. Central registry and website publication authorized. The original Advanced Coding budget limit and client/native deadline-propagation limitation are accepted without regrading or rerun.
- Review source SHA-256: `43c7c4e61fb4bfdaf30a2f0d4bdc0b3fa07ae86f796b70e4dbd8af3ba08a2c7d`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `7f2414d7e3135674ebb96ee9088ccf27b1901d69fbdf254256db7eb6c2f6cbf1` |
| coding | `7c8aa70aeaf9a1797aff2e6ad13a6084ff1ccae328266a409f99f463d5935329` |

- Artifact revision: 2d4e6ad913f39b085e4eb5a60a32718399b8cb8e
- Artifact format: GGUF
- Runtime backend: Vulkan
- Export identity: event_date `2026-12-03`, event_id `daisyrose-27b-r9700-vulkan-batch07-2026-12-03`, event_type `welp-recharacterization`, model_id `daisyrose-27b`, profile_id `daisyrose-27b-r9700-vulkan-batch07-on-2026-12-03`
- Export source pin: repository-cache WumboLabs/evaluations @ `934bbf07d56800d4793951a160a797f89df58376` path models/daisyrose-27b/events/daisyrose-27b-r9700-vulkan-batch07-2026-12-03/website-publication.json sha256 `e6b1fccab2dfa7df2a904b50f383faa6ea705d53d2c9e6b9e0c1d29c2e7cf43e`

<p><small>Historical publication provenance note (as recorded): Direct owner scientific acceptance (2026-12-04 UTC), decision-source SHA-256 43c7c4e61fb4bfdaf30a2f0d4bdc0b3fa07ae86f796b70e4dbd8af3ba08a2c7d.</small></p>

</details>

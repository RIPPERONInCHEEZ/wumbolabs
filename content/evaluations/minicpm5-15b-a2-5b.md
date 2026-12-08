+++
title = "MiniCPM5-15B-A2.5B"
description = "Tested configurations, results, and original evidence for MiniCPM5-15B-A2.5B."
template = "lab_model.html"
weight = 11

[extra]
kind = "model"
model_id = "minicpm5-15b-a2.5b"
vendor = "OpenBMB"
findings_first = true
catalog_artifact = "GGUF · Q4_K_M"
catalog_profile_id = "minicpm5-15b-a2.5b-rtx5070-cuda-batch09-on-2026-12-05"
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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05">2026-12-05 event</a> · Q4_K_M · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>55</strong> PASS</li><li class="is-fail"><strong>4</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:55"></span><span class="is-fail" style="flex-grow:4"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05">2026-12-05 event</a> · Q4_K_M · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning on</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 55 PASS · 4 FAIL</span><span class="lab-chart-source">2026-12-05 · Q4_K_M · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning on</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>0</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="8" height="10"/><rect class="lab-bar-fail" x="8" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>8</b> PASS · <b>0</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="15" height="10"/><rect class="lab-bar-fail" x="15" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>15</b> PASS · <b>0</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="5" height="10"/><rect class="lab-bar-fail" x="5" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>5</b> PASS · <b>1</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="18" height="10"/><rect class="lab-bar-fail" x="18" width="2" height="10"/></svg></span><span class="lab-cap-count"><b>18</b> PASS · <b>2</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="0" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>0</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>1</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-05 · Q4_K_M · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 28 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>189–189.4 tok/s</dd>
<dt>Substantial workload · 3,629 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>168.1–168.4 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 28 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.0484–0.04994 s</dd>
<dt>Substantial workload · 3,629 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>1.191–1.191 s</dd>
</dl></div>
</div>

[View the full measurements](#minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-05)](#minicpm5-15b-a2-5b-localmaxxing-2026-12-05) · Q4_K_M · RTX 5070 · llama.cpp (CUDA) b0.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-05">2026-12-05</time>
<h3><a href="#minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05">Advanced Long Context + Model/Core</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Long Context:</strong> 3 PASS · 3 recorded</li>
<li><strong>Model/Core:</strong> 55 PASS · 4 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reasoning 1 FAIL · Reliability 2 FAIL · Tool use 1 FAIL</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/minicpm5-15b-a2.5b/events/minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05/REPORT.md">Original report</a>
<a href="#minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Long Context + Model/Core (2026-12-05). Event: minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05. Configuration: minicpm5-15b-a2.5b-rtx5070-cuda-batch09-on-2026-12-05. Original evidence: https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/minicpm5-15b-a2.5b/events/minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05/REPORT.md.</p>
<p><a href="#minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

5/5 Core Coding. The native tool-call and feedback protocol passed technical qualification, but the scored tool-permission witness failed. The ordinary deployment used no speculative decoding; 16,384 configured tokens and the advertised 524,288-token capacity are not demonstrated frontiers.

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
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>55</strong> PASS</li><li class="is-fail"><strong>4</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:55"></span><span class="is-fail" style="flex-grow:4"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 57 PASS, 4 FAIL.

**Negative or limited outcomes:** 4 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-permission-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 8 | 0 | 8 | 8 | COMPLETE |
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 5 | 1 | 6 | 6 | COMPLETE |
| reliability | 18 | 2 | 20 | 20 | COMPLETE |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 2 | 1 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **9.35 GiB** (10,041,163,776 bytes).


<a id="minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">189–189.4 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:94.477952624975%;--plot-width:0.216386673680%"></b><i style="--plot-x:94.477952624975%;--plot-y:25.000000000000%"></i><i style="--plot-x:94.694339298656%;--plot-y:50.000000000000%"></i><i style="--plot-x:94.674974500874%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">168.1–168.4 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:84.041831439591%;--plot-width:0.142529249068%"></b><i style="--plot-x:84.041831439591%;--plot-y:25.000000000000%"></i><i style="--plot-x:84.144434687090%;--plot-y:50.000000000000%"></i><i style="--plot-x:84.184360688659%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">0.0484–0.04994 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:2.420068850915%;--plot-width:0.076846449520%"></b><i style="--plot-x:2.496915300435%;--plot-y:25.000000000000%"></i><i style="--plot-x:2.429138499429%;--plot-y:50.000000000000%"></i><i style="--plot-x:2.420068850915%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">1.1908994049881585–1.191263804998016 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:59.544970249408%;--plot-width:0.018220000493%"></b><i style="--plot-x:59.563190249901%;--plot-y:25.000000000000%"></i><i style="--plot-x:59.556493599666%;--plot-y:50.000000000000%"></i><i style="--plot-x:59.544970249408%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.5</span><span>1</span><span>1.5</span><span>2</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 28 input tokens</span><span class="lab-repeat-value">1,486–1,509 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:37.145131334572%;--plot-width:0.574450516921%"></b><i style="--plot-x:37.145131334572%;--plot-y:25.000000000000%"></i><i style="--plot-x:37.699267557087%;--plot-y:50.000000000000%"></i><i style="--plot-x:37.719581851493%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,629 input tokens</span><span class="lab-repeat-value">3,094–3,096 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:77.356682304270%;--plot-width:0.052274182895%"></b><i style="--plot-x:77.408956487165%;--plot-y:25.000000000000%"></i><i style="--plot-x:77.376408830591%;--plot-y:50.000000000000%"></i><i style="--plot-x:77.356682304270%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>1,000</span><span>2,000</span><span>3,000</span><span>4,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 28 input tokens</strong> (Native timing): 188.95590524995086, 189.3886785973117, 189.34994900174706 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,629 input tokens</strong> (Native timing): 168.08366287918145, 168.2888693741796, 168.36872137731737 tok/s</li>
<li><strong>Time to first token · Short workload · 28 input tokens</strong> (Recorded TTFT): 0.04993830600869842, 0.04858276998857036, 0.04840137701830827 s</li>
<li><strong>Time to first token · Substantial workload · 3,629 input tokens</strong> (Recorded TTFT): 1.191263804998016, 1.1911298719933257, 1.1908994049881585 s</li>
<li><strong>Prompt processing · Short workload · 28 input tokens</strong> (Native prefill): 1,485.8052533828602, 1,507.9707022834984, 1,508.7832740597046 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,629 input tokens</strong> (Native prefill): 3,096.358259486597, 3,095.056353223626, 3,094.267292170796 tok/s</li>
</ul></details>


<a id="minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/minicpm5-15b-a2.5b/events/minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `minicpm5-15b-a2.5b-rtx5070-cuda-batch09-on-2026-12-05` |
| Model | minicpm5-15b-a2.5b |
| Producer (model catalog) | OpenBMB |
| Tested artifact | minicpm5-15b-a2.5b |
| Precision | Q4_K_M |
| Artifact SHA-256 | `658e7b698a9ad0a7bd061b9a676a48c5c6acc0cf8bb98e327d6b3c8b306cf523` |
| Campaign | `minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05` |
| Record date | 2026-12-05 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b0-7258196bf3df9cd7d78e8a00111f5412cf8c55da-sensenova-pr32588 |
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

55 PASS / 4 FAIL / 0 BUDGET_LIMITED across 59 capability identities; both separate performance workloads measured. Coverage: `COMPLETE`.

- `coding`: `DEFERRED`.
- `long-context`: `ADVANCE`.
- `reasoning`: `DEFERRED`.
- `tool-use`: `NOT_ELIGIBLE`.

##### Practical Context: measured prompt geometry

8/8 Practical Context cases passed. Measured 99.023–99.577% of task-specific targets; largest rendered prompt 8,156 tokens. Configured 16,384 is not a useful-context default or maximum.

Occupancy is the full native render against each frozen target. Depths use the controlled span for family A and full render for Multi-Document.

| Unit | Target tokens | Rendered tokens | Occupancy | Marker depths (%) | Outcome |
|---|---:|---:|---:|---|---|
| `context-family-a-v3-3072-seed-314159` | 3,072 | 3,049 | 99.251% | 2.021, 25.041, 49.818, 74.892, 94.899 | PASS |
| `context-family-a-v3-3072-seed-42` | 3,072 | 3,059 | 99.577% | 2.014, 24.926, 49.950, 74.579, 94.718 | PASS |
| `context-family-a-v3-4096-seed-314159` | 4,096 | 4,071 | 99.390% | 2.004, 24.969, 49.938, 74.734, 94.853 | PASS |
| `context-family-a-v3-4096-seed-42` | 4,096 | 4,076 | 99.512% | 2.002, 24.963, 49.852, 74.716, 94.711 | PASS |
| `context-family-a-v3-8192-seed-314159` | 8,192 | 8,129 | 99.231% | 2.000, 24.991, 49.969, 74.960, 94.950 | PASS |
| `context-family-a-v3-8192-seed-42` | 8,192 | 8,132 | 99.268% | 2.012, 24.994, 50.000, 74.932, 94.964 | PASS |
| `context-multidocument-v3-6144-seed-42` | 6,144 | 6,084 | 99.023% | 5.983, 29.865, 43.918, 54.783, 67.965, 82.018, 92.916 | PASS |
| `context-multidocument-v3-8192-seed-42` | 8,192 | 8,156 | 99.561% | 6.020, 29.794, 43.747, 54.806, 67.656, 81.780, 92.692 | PASS |

##### Advanced Long Context: independent result

3 PASS / 0 FAIL / 0 BUDGET_LIMITED over three witness-selected tasks, `long-context-advanced/1`.

- `advanced-lc-retention-01`: PASS (10,364 native prompt tokens).
- `advanced-lc-retrieval-01`: PASS (6,924 native prompt tokens).
- `advanced-lc-synthesis-01`: PASS (6,969 native prompt tokens).


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-05: MiniCPM5-15B-A2.5B: Model/Core and Advanced Long Context

HUMAN_ACCEPTED: exact RTX 5070 CUDA deployment

Configuration: Q4_K_M: llama.cpp / RTX 5070 CUDA, reasoning ON · `minicpm5-15b-a2.5b-rtx5070-cuda-batch09-on-2026-12-05`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="minicpm5-15b-a2-5b-localmaxxing-2026-12-05">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-05">2026-12-05</time>
<h3><a href="#minicpm5-15b-a2-5b-localmaxxing-2026-12-05">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp (CUDA) b0</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>182.95 tok/s native generation on RTX 5070 CUDA (Q4_K_M); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/minicpm5-15b-a2.5b/events/minicpm5-15b-a2-5b-localmaxxing-2026-12-05/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="minicpm5-15b-a2-5b-localmaxxing-2026-12-05-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-05). Event: minicpm5-15b-a2-5b-localmaxxing-2026-12-05. Configuration: minicpm5-15b-a2.5b-rtx5070-cuda-batch09-on-2026-12-05. Original evidence: https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/minicpm5-15b-a2.5b/events/minicpm5-15b-a2-5b-localmaxxing-2026-12-05/REPORT.md.</p>
<p><a href="#minicpm5-15b-a2-5b-localmaxxing-2026-12-05" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/openbmb/MiniCPM5-15B-A2.5B-GGUF?run=cmxbbt3aq003enx0157ly6q0b) (`cmxbbt3aq003enx0157ly6q0b`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 182.95 tok/s |
| Native prefill | 3491.75 tok/s |
| Client time to first token | 73.32 ms |
| Prompt / completion | 213 / 1024 tokens |
| Configured context capacity | 16,384 tokens |
| Sampled peak VRAM | 9,516 MiB |

###### Tested deployment

- Accelerator: NVIDIA GeForce RTX 5070 / CUDA; one GPU.
- Runtime: llama.cpp `b0-7258196bf3df9cd7d78e8a00111f5412cf8c55da-sensenova-pr32588`; native SM120a, CUDA 12.8.1; NVIDIA driver 595.112.07.
- Model artifact: openbmb/MiniCPM5-15B-A2.5B-GGUF; revision 9f0e57b2c67d789c4d746ea10090653fa37886c9; GGUF Q4_K_M; 9115883936 bytes; SHA-256 658e7b698a9ad0a7bd061b9a676a48c5c6acc0cf8bb98e327d6b3c8b306cf523.
- Native reasoning: ON. FlashAttention off. No MTP or speculative decoding.

###### Measurement scope

LocalMaxxing canonical `code-v1`, greedy, one slot, two warmups and five timed requests. No reported prompt reuse. Decode is the median timed observation (timed-1); prefill and TTFT are from that same observation, not separately selected medians. TTFT ends at the first streamed reasoning or content delta. Native token counts are inclusive.

This is a **dedicated LocalMaxxing benchmark**, not WELP science, context validation, or a deployment recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-05: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: Q4_K_M: llama.cpp / RTX 5070 CUDA, reasoning ON · `minicpm5-15b-a2.5b-rtx5070-cuda-batch09-on-2026-12-05`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [MiniCPM5-15B-A2.5B: Model/Core and Advanced Long Context (2026-12-05)](#minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05).
- Performance is deployment-attributed, never model-quality credit. [MiniCPM5-15B-A2.5B: Model/Core and Advanced Long Context (2026-12-05)](#minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [MiniCPM5-15B-A2.5B: Model/Core and Advanced Long Context (2026-12-05)](#minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / RTX 5070 CUDA, reasoning ON<small>GGUF · Q4_K_M · llama.cpp b0 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning ON · 2 events</small></summary>

- Full profile name: Q4_K_M: llama.cpp / RTX 5070 CUDA, reasoning ON.
- Profile identity: `minicpm5-15b-a2.5b-rtx5070-cuda-batch09-on-2026-12-05`.
- Status: current.
- Deployment topology (as recorded): Native reasoning ON; FlashAttention off; FP16 KV; no speculative decoding; one slot; 16,384 configured tokens; NVIDIA 595.112.07; CUDA 12.8.1 native SM120a. Not a serving recommendation. 29/29 reported layer offload; 8,545.24 MiB CUDA weight buffer and 448.00 MiB FP16 KV.
- Artifact (as recorded): openbmb/MiniCPM5-15B-A2.5B-GGUF; revision 9f0e57b2c67d789c4d746ea10090653fa37886c9; GGUF Q4_K_M; 9115883936 bytes; SHA-256 658e7b698a9ad0a7bd061b9a676a48c5c6acc0cf8bb98e327d6b3c8b306cf523
- Artifact revision: 9f0e57b2c67d789c4d746ea10090653fa37886c9.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b0-7258196bf3df9cd7d78e8a00111f5412cf8c55da-sensenova-pr32588.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.2, top_k 20, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/minicpm5-15b-a2.5b/profiles/minicpm5-15b-a2.5b-rtx5070-cuda-batch09-on-2026-12-05/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-05)](/evaluations/minicpm5-15b-a2-5b#minicpm5-15b-a2-5b-localmaxxing-2026-12-05); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)
- [MiniCPM5-15B-A2.5B: Model/Core and Advanced Long Context (2026-12-05)](/evaluations/minicpm5-15b-a2-5b#minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05); status: NOT_ASSIGNED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/minicpm5-15b-a2.5b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-05 Advanced Long Context + Model/Core</summary>

- Campaign: `minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05`
- Export disposition: WEBSITE_READY; publication date 2026-12-05
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/c68c3dfb781ea9b84b1c553b60314283c6403129/models/minicpm5-15b-a2.5b/events/minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-05
- Historical acceptance basis (including publication scope at the time, not current site status): Accepted exact official Q4_K_M MiniCPM5-15B-A2.5B Core and Advanced Long Context, original negative tool-permission outcome and both performance workloads. Eight bounded Practical Context cases and three Advanced cases passed. No demonstrated 16K or native maximum or recommendation.
- Review source SHA-256: `891975db68ca4b72aa8a62154f5fc944d30ec946380a2593655be5df56c7a1cd`

| Section | Manifest SHA-256 |
|---|---|
| advanced-long-context | `d6e6607bbb81ac41a8c9d4e165b4319b5b9eeeb999cb37e1c8cdc54f84236cb8` |
| baseline | `7ab126594e8cb26749c87ecd0828c03e5315aca20d76421ed96ba32f7c25f88d` |

- Artifact revision: 9f0e57b2c67d789c4d746ea10090653fa37886c9
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-05`, event_id `minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05`, event_type `welp-recharacterization`, model_id `minicpm5-15b-a2.5b`, profile_id `minicpm5-15b-a2.5b-rtx5070-cuda-batch09-on-2026-12-05`
- Export source pin: repository-cache WumboLabs/evaluations @ `c68c3dfb781ea9b84b1c553b60314283c6403129` path models/minicpm5-15b-a2.5b/events/minicpm5-15b-a25b-rtx5070-cuda-batch09-2026-12-05/website-publication.json sha256 `ca70b4ec7979718ac3b7ecf948383777245c65827625841fdf8eb4509979ab00`

<p><small>Historical publication provenance note (as recorded): Owner-dated acceptance 2026-12-05; decision-source SHA-256 891975db68ca4b72aa8a62154f5fc944d30ec946380a2593655be5df56c7a1cd.</small></p>

</details>

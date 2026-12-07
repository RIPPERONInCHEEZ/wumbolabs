+++
title = "Microsoft Aion 1.0 Instruct 2.3B"
description = "Tested configurations, results, and original evidence for Microsoft Aion 1.0 Instruct 2.3B."
template = "lab_model.html"
weight = 10

[extra]
kind = "model"
model_id = "aion-1.0-instruct-2.3b"
vendor = "Microsoft"
findings_first = true
catalog_artifact = "GGUF · Q8_0"
catalog_profile_id = "aion-1.0-instruct-2.3b-rtx5070-cuda-batch08-not-configurable-2026-12-05"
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

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>35</strong> PASS</li><li class="is-fail"><strong>24</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:35"></span><span class="is-fail" style="flex-grow:24"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05">2026-12-05 event</a> · Q8_0 · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning not configurable</p>

</article>

</div>

<a id="capability-chart"></a>

<figure class="lab-chart lab-capability">
<figcaption><strong>Model/Core: scored outcomes by category</strong><span>59 scored capability checks · 35 PASS · 24 FAIL</span><span class="lab-chart-source">2026-12-05 · Q8_0 · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning not configurable</span></figcaption>
<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span><span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>
<ul class="lab-cap-list">
<li><span class="lab-cap-name">Coding</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="4" height="10"/><rect class="lab-bar-fail" x="4" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>4</b> PASS · <b>1</b> FAIL · 5 scored</span></li>
<li><span class="lab-cap-name">Context</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="0" height="10"/><rect class="lab-bar-fail" x="0" width="8" height="10"/></svg></span><span class="lab-cap-count"><b>0</b> PASS · <b>8</b> FAIL · 8 scored</span></li>
<li><span class="lab-cap-name">Instruction following</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="12" height="10"/><rect class="lab-bar-fail" x="12" width="3" height="10"/></svg></span><span class="lab-cap-count"><b>12</b> PASS · <b>3</b> FAIL · 15 scored</span></li>
<li><span class="lab-cap-name">Reasoning</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="4" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>4</b> FAIL · 6 scored</span></li>
<li><span class="lab-cap-name">Reliability</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="14" height="10"/><rect class="lab-bar-fail" x="14" width="6" height="10"/></svg></span><span class="lab-cap-count"><b>14</b> PASS · <b>6</b> FAIL · 20 scored</span></li>
<li><span class="lab-cap-name">Structured output</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="1" height="10"/><rect class="lab-bar-fail" x="1" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>1</b> PASS · <b>1</b> FAIL · 2 scored</span></li>
<li><span class="lab-cap-name">Tool use</span><span class="lab-cap-scale"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><svg aria-hidden="true" focusable="false" viewBox="0 0 20 10" preserveAspectRatio="none"><rect class="lab-bar-pass" width="2" height="10"/><rect class="lab-bar-fail" x="2" width="1" height="10"/></svg></span><span class="lab-cap-count"><b>2</b> PASS · <b>1</b> FAIL · 3 scored</span></li>
</ul>
<div class="lab-cap-axis"><div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div></div>
<p class="lab-chart-note">Performance: 2 of 2 workloads measured (not scored).</p>
</figure>

## Performance {#evaluation-performance}

**2026-12-05 · Q8_0 · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning not configurable**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short workload · 56 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>168.3–168.8 tok/s</dd>
<dt>Substantial workload · 3,596 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>154.7–154.9 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short workload · 56 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.03482–0.06908 s</dd>
<dt>Substantial workload · 3,596 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.7377–0.757 s</dd>
</dl></div>
</div>

[View the full measurements](#aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-05)](#aion-1-0-instruct-2-3b-localmaxxing-2026-12-05) · Q8_0 · RTX 5070 · llama.cpp (CUDA) b0.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-05">2026-12-05</time>
<h3><a href="#aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05">Model/Core</a></h3>
<p class="evaluation-condition">Q8_0 · RTX 5070 · llama.cpp b0 (CUDA) · Reasoning not configurable</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Model/Core:</strong> 35 PASS · 24 FAIL · 59 scored. Performance: 2 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Coding 1 FAIL · Context 8 FAIL · Instruction following 3 FAIL · Reasoning 4 FAIL · Reliability 6 FAIL · Structured output 1 FAIL · Tool use 1 FAIL</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/aion-1.0-instruct-2.3b/events/aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05/REPORT.md">Original report</a>
<a href="#aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05-citation">
<summary>Cite this event</summary>
<p data-citation-text>Model/Core (2026-12-05). Event: aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05. Configuration: aion-1.0-instruct-2.3b-rtx5070-cuda-batch08-not-configurable-2026-12-05. Original evidence: https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/aion-1.0-instruct-2.3b/events/aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05/REPORT.md.</p>
<p><a href="#aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

#### Deployment-specific limitations

All eight Practical Context checks were valid scored failures. None of the four Advanced tracks met its required witness: no Advanced section was executed or scored. This experiment does not isolate a causal effect of Q8_0, sliding-window attention, or any layer type. Scoped CPU/GPU numerical tests are not full source-checkpoint logit equivalence.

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

##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">59 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>35</strong> PASS</li><li class="is-fail"><strong>24</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:35"></span><span class="is-fail" style="flex-grow:24"></span></div>
</div>

Performance: 2 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 37 PASS, 24 FAIL.

**Negative or limited outcomes:** 24 FAIL.

<details>
<summary>Task identities, reasons and limits</summary>

- `Q06` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `Q09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `Q12` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-3072-seed-314159` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-3072-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-4096-seed-314159` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-4096-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-8192-seed-314159` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v3-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `document-synthesis-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `evidence-xid` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `fact-python-bool` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-git-timewarp` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-consistency-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `reasoning-correctness-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `repository-timeout-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-semantics-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-permission-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

[View the category chart in the opening findings](#capability-chart).

- Coverage status: COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 4 | 1 | 5 | 5 | COMPLETE |
| context | 0 | 8 | 8 | 8 | COMPLETE |
| instruction_following | 12 | 3 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 2 | 0 | COMPLETE |
| reasoning | 2 | 4 | 6 | 6 | COMPLETE |
| reliability | 14 | 6 | 20 | 20 | COMPLETE |
| structured_output | 1 | 1 | 2 | 2 | COMPLETE |
| tool_use | 2 | 1 | 3 | 3 | COMPLETE |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **3.38 GiB** (3,628,072,960 bytes).


<a id="aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 56 input tokens</span><span class="lab-repeat-value">168.3–168.8 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:84.132592966515%;--plot-width:0.255592687493%"></b><i style="--plot-x:84.132592966515%;--plot-y:25.000000000000%"></i><i style="--plot-x:84.359709802598%;--plot-y:50.000000000000%"></i><i style="--plot-x:84.388185654008%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,596 input tokens</span><span class="lab-repeat-value">154.7–154.9 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:77.351485148515%;--plot-width:0.095850663133%"></b><i style="--plot-x:77.447335811648%;--plot-y:25.000000000000%"></i><i style="--plot-x:77.351485148515%;--plot-y:50.000000000000%"></i><i style="--plot-x:77.351485148515%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 56 input tokens</span><span class="lab-repeat-value">0.03482–0.06908 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:4.352149251645%;--plot-width:4.283258873329%"></b><i style="--plot-x:8.635408124974%;--plot-y:25.000000000000%"></i><i style="--plot-x:4.352149251645%;--plot-y:50.000000000000%"></i><i style="--plot-x:4.372547875391%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,596 input tokens</span><span class="lab-repeat-value">0.7377–0.757 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:92.207607125601%;--plot-width:2.416943498247%"></b><i style="--plot-x:92.207607125601%;--plot-y:25.000000000000%"></i><i style="--plot-x:94.624550623848%;--plot-y:50.000000000000%"></i><i style="--plot-x:94.468861876521%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.2</span><span>0.4</span><span>0.6</span><span>0.8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-12-05 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 56 input tokens</span><span class="lab-repeat-value">987.3–2,418 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:12.340890659709%;--plot-width:17.881024546232%"></b><i style="--plot-x:12.340890659709%;--plot-y:25.000000000000%"></i><i style="--plot-x:30.221915205941%;--plot-y:50.000000000000%"></i><i style="--plot-x:30.172413793103%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,596 input tokens</span><span class="lab-repeat-value">4,995–5,136 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:62.435324920654%;--plot-width:1.763828136126%"></b><i style="--plot-x:64.199153056779%;--plot-y:25.000000000000%"></i><i style="--plot-x:62.435324920654%;--plot-y:50.000000000000%"></i><i style="--plot-x:62.483579815649%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2,000</span><span>4,000</span><span>6,000</span><span>8,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 56 input tokens</strong> (Native timing): 168.26518593303047, 168.71941960519658, 168.77637130801688 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,596 input tokens</strong> (Native timing): 154.89467162329615, 154.70297029702968, 154.70297029702968 tok/s</li>
<li><strong>Time to first token · Short workload · 56 input tokens</strong> (Recorded TTFT): 0.06908326499979012, 0.03481719401315786, 0.034980383003130555 s</li>
<li><strong>Time to first token · Substantial workload · 3,596 input tokens</strong> (Recorded TTFT): 0.737660857004812, 0.7569964049907867, 0.7557508950121701 s</li>
<li><strong>Prompt processing · Short workload · 56 input tokens</strong> (Native prefill): 987.2712527767003, 2,417.753216475261, 2,413.793103448276 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,596 input tokens</strong> (Native prefill): 5,135.932244542359, 4,994.825993652293, 4,998.686385251929 tok/s</li>
</ul></details>


<a id="aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05-context"></a>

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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/aion-1.0-instruct-2.3b/events/aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `aion-1.0-instruct-2.3b-rtx5070-cuda-batch08-not-configurable-2026-12-05` |
| Model | aion-1.0-instruct-2.3b |
| Producer (model catalog) | Microsoft |
| Tested artifact | aion-1.0-instruct-2.3b |
| Precision | Q8_0 |
| Artifact SHA-256 | `09459ed53de5324681930fc49e62236a88ec12b17a51346c057d17bcca0dfacc` |
| Campaign | `aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05` |
| Record date | 2026-12-05 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b0-bafa0420c1e57edf04d71587d32fe57d45df7b95-aion-atomic-port |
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

35 PASS / 24 FAIL / 0 BUDGET_LIMITED across 59 capability identities; both separate performance workloads measured. Coverage: `COMPLETE`.

- `coding`: `NOT_ELIGIBLE`.
- `long-context`: `NOT_ELIGIBLE`.
- `reasoning`: `NOT_ELIGIBLE`.
- `tool-use`: `NOT_ELIGIBLE`.

##### Practical Context: measured prompt geometry

0/8 Practical Context cases passed. Measured 99.268–99.935% of task-specific targets; largest rendered prompt 8,153 tokens. Configured 16,384 is not a useful-context default or maximum.

Occupancy is the full native render against each frozen target. Depths use the controlled span for family A and full render for Multi-Document.

| Unit | Target tokens | Rendered tokens | Occupancy | Marker depths (%) | Outcome |
|---|---:|---:|---:|---|---|
| `context-family-a-v3-3072-seed-314159` | 3,072 | 3,056 | 99.479% | 1.999, 25.017, 49.833, 74.750, 94.770 | FAIL |
| `context-family-a-v3-3072-seed-42` | 3,072 | 3,055 | 99.447% | 2.033, 24.992, 49.950, 74.775, 94.768 | FAIL |
| `context-family-a-v3-4096-seed-314159` | 4,096 | 4,079 | 99.585% | 2.012, 24.894, 49.839, 74.634, 94.584 | FAIL |
| `context-family-a-v3-4096-seed-42` | 4,096 | 4,066 | 99.268% | 2.019, 25.000, 49.925, 74.875, 94.990 | FAIL |
| `context-family-a-v3-8192-seed-314159` | 8,192 | 8,133 | 99.280% | 1.993, 25.003, 50.019, 74.947, 94.900 | FAIL |
| `context-family-a-v3-8192-seed-42` | 8,192 | 8,135 | 99.304% | 2.005, 24.972, 49.882, 74.916, 94.877 | FAIL |
| `context-multidocument-v3-6144-seed-42` | 6,144 | 6,140 | 99.935% | 6.042, 29.723, 43.713, 54.691, 67.573, 81.596, 92.573 | FAIL |
| `context-multidocument-v3-8192-seed-42` | 8,192 | 8,153 | 99.524% | 6.047, 29.891, 43.763, 54.704, 67.754, 81.774, 92.751 | FAIL |


</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-05: Microsoft Aion 1.0 Instruct 2.3B: Model/Core

HUMAN_ACCEPTED: exact RTX 5070 CUDA deployment

Configuration: Q8_0: llama.cpp / RTX 5070 CUDA, reasoning NOT_CONFIGURABLE · `aion-1.0-instruct-2.3b-rtx5070-cuda-batch08-not-configurable-2026-12-05`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="aion-1-0-instruct-2-3b-localmaxxing-2026-12-05">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-05">2026-12-05</time>
<h3><a href="#aion-1-0-instruct-2-3b-localmaxxing-2026-12-05">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">Q8_0 · RTX 5070 · llama.cpp (CUDA) b0</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>183.22 tok/s native generation on RTX 5070 CUDA (Q8_0); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/aion-1.0-instruct-2.3b/events/aion-1-0-instruct-2-3b-localmaxxing-2026-12-05/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="aion-1-0-instruct-2-3b-localmaxxing-2026-12-05-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-05). Event: aion-1-0-instruct-2-3b-localmaxxing-2026-12-05. Configuration: aion-1.0-instruct-2.3b-rtx5070-cuda-batch08-not-configurable-2026-12-05. Original evidence: https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/aion-1.0-instruct-2.3b/events/aion-1-0-instruct-2-3b-localmaxxing-2026-12-05/REPORT.md.</p>
<p><a href="#aion-1-0-instruct-2-3b-localmaxxing-2026-12-05" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/AtomicChat/Aion-1.0-Instruct-2.3B-GGUF?run=cmxb9518n000pnx01xrt86400) (`cmxb9518n000pnx01xrt86400`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 183.22 tok/s |
| Native prefill | 5016.79 tok/s |
| Client time to first token | 53.96 ms |
| Prompt / completion | 233 / 1024 tokens |
| Configured context capacity | 16,384 tokens |
| Sampled peak VRAM | 3,412 MiB |

###### Tested deployment

- Accelerator: NVIDIA GeForce RTX 5070 / CUDA; one GPU.
- Runtime: llama.cpp `b0-bafa0420c1e57edf04d71587d32fe57d45df7b95-aion-atomic-port`; native SM120a, CUDA 12.8.1; NVIDIA driver 595.112.07.
- Model artifact: AtomicChat/Aion-1.0-Instruct-2.3B-GGUF; revision e6e2c239ebfcf3b3d6dd084ee104a965d5000e7e; GGUF Q8_0; 2440508512 bytes; SHA-256 09459ed53de5324681930fc49e62236a88ec12b17a51346c057d17bcca0dfacc.
- Native reasoning: NOT_CONFIGURABLE. FlashAttention off. No MTP or speculative decoding.

###### Measurement scope

LocalMaxxing canonical `code-v1`, greedy, one slot, two warmups and five timed requests. No reported prompt reuse. Decode is the median timed observation (timed-4); prefill and TTFT are from that same observation, not separately selected medians. TTFT ends at the first streamed reasoning or content delta. Native token counts are inclusive.

This is a **dedicated LocalMaxxing benchmark**, not WELP science, context validation, or a deployment recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-05: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: Q8_0: llama.cpp / RTX 5070 CUDA, reasoning NOT_CONFIGURABLE · `aion-1.0-instruct-2.3b-rtx5070-cuda-batch08-not-configurable-2026-12-05`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Microsoft Aion 1.0 Instruct 2.3B: Model/Core (2026-12-05)](#aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05).
- Performance is deployment-attributed, never model-quality credit. [Microsoft Aion 1.0 Instruct 2.3B: Model/Core (2026-12-05)](#aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Microsoft Aion 1.0 Instruct 2.3B: Model/Core (2026-12-05)](#aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q8_0: llama.cpp / RTX 5070 CUDA, reasoning NOT_CONFIGURABLE<small>GGUF · Q8_0 · llama.cpp b0 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning NOT_CONFIGURABLE · 2 events</small></summary>

- Full profile name: Q8_0: llama.cpp / RTX 5070 CUDA, reasoning NOT_CONFIGURABLE.
- Profile identity: `aion-1.0-instruct-2.3b-rtx5070-cuda-batch08-not-configurable-2026-12-05`.
- Status: current.
- Deployment topology (as recorded): Native reasoning NOT_CONFIGURABLE; FlashAttention off; one slot; 16,384 configured tokens; NVIDIA 595.112.07; CUDA 12.8.1 native SM120a. Not a serving recommendation. Architecture-specific isolated port: upstream base `bafa0420c1e57edf04d71587d32fe57d45df7b95`, patch SHA-256 `6ef3d54edefbc28cceee5bc14f3b8048a8771577c0800c6427acdf706a889e8b`.
- Artifact (as recorded): AtomicChat/Aion-1.0-Instruct-2.3B-GGUF; revision e6e2c239ebfcf3b3d6dd084ee104a965d5000e7e; GGUF Q8_0; 2440508512 bytes; SHA-256 09459ed53de5324681930fc49e62236a88ec12b17a51346c057d17bcca0dfacc
- Artifact revision: e6e2c239ebfcf3b3d6dd084ee104a965d5000e7e.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b0-bafa0420c1e57edf04d71587d32fe57d45df7b95-aion-atomic-port.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 0.2, top_k 20, top_p 0.95.
- Reasoning arm: NOT_CONFIGURABLE.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/aion-1.0-instruct-2.3b/profiles/aion-1.0-instruct-2.3b-rtx5070-cuda-batch08-not-configurable-2026-12-05/profile.json)

Events on this configuration:

- [Microsoft Aion 1.0 Instruct 2.3B: Model/Core (2026-12-05)](/evaluations/aion-1-0-instruct-2-3b#aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05); status: NOT_ASSIGNED
- [Dedicated LocalMaxxing speed benchmark (2026-12-05)](/evaluations/aion-1-0-instruct-2-3b#aion-1-0-instruct-2-3b-localmaxxing-2026-12-05); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models/aion-1.0-instruct-2.3b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-12-05 Model/Core</summary>

- Campaign: `aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05`
- Export disposition: WEBSITE_READY; publication date 2026-12-05
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/e42dc20822734031384b13dfc209ddfee691e97c/models/aion-1.0-instruct-2.3b/events/aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-05
- Historical acceptance basis (including publication scope at the time, not current site status): Accepted exact Aion deployment on its isolated architecture-specific CUDA port, original Model/Core, both performance workloads and all observed failures. None of eight Practical Context cases passed. No Advanced was eligible or executed; the results do not isolate a quantization or sliding-window cause.
- Review source SHA-256: `b7100f2442d883f8a2fecff6b45fffc43a3a4bcf99e28d3ebc196eff056fb091`

| Section | Manifest SHA-256 |
|---|---|
| baseline | `b49b6470c4e1599d2123aec6a4d09e34ceb97759665ebbb577763593782db276` |

- Artifact revision: e6e2c239ebfcf3b3d6dd084ee104a965d5000e7e
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-12-05`, event_id `aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05`, event_type `welp-recharacterization`, model_id `aion-1.0-instruct-2.3b`, profile_id `aion-1.0-instruct-2.3b-rtx5070-cuda-batch08-not-configurable-2026-12-05`
- Export source pin: repository-cache WumboLabs/evaluations @ `e42dc20822734031384b13dfc209ddfee691e97c` path models/aion-1.0-instruct-2.3b/events/aion-10-instruct-23b-rtx5070-cuda-batch08-2026-12-05/website-publication.json sha256 `3905cec4398d2338d0f4a931667df66d2b91e3f93479c82ee3994e171e50766b`

<p><small>Historical publication provenance note (as recorded): Owner-dated acceptance 2026-12-05; decision-source SHA-256 b7100f2442d883f8a2fecff6b45fffc43a3a4bcf99e28d3ebc196eff056fb091.</small></p>

</details>

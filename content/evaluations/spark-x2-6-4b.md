+++
title = "Spark-X2.6-4B"
description = "Tested configurations, results, and original evidence for Spark-X2.6-4B."
template = "lab_model.html"
weight = 23

[extra]
kind = "model"
model_id = "spark-x2.6-4b"
vendor = "XHToken (SparkLLM Team, iFlytek)"
findings_first = true
catalog_artifact = "Q4_K_M"
catalog_profile_id = "spark-x2.6-4b-rtx5070-cuda-localmaxxing-2026-12-04"
profile_count = 2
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

**Key finding:** On the RTX 5070 with Q4_K_M and thinking on, Spark passed all 3 Advanced Reasoning checks and generated 104.8–107.1 tokens per second on the longer workload. The shorter workload timed out on all 3 attempts without usable output. [See the WELP run and tested settings.](#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28)



## Capabilities {#evaluation-capabilities}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Advanced Reasoning {#advanced-reasoning-1}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28">2026-11-28 event</a> · Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>

</article>

<article class="evaluation-finding">

### Model/Core {#model-core-2}

<div class="evaluation-outcomes">
<p class="evaluation-denominator">50 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>46</strong> PASS</li><li class="is-fail"><strong>4</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:46"></span><span class="is-fail" style="flex-grow:4"></span></div>
</div>

9 budget-limited capability checks outside the scored denominator. Performance: 1 of 2 workloads measured (not scored).

<p class="evaluation-card-source"><a href="#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28">2026-11-28 event</a> · Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>

</article>

</div>

## Performance {#evaluation-performance}

**2026-11-28 · Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Substantial workload · 3,867 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Native timing</dt><dd>104.8–107.1 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Substantial workload · 3,867 input tokens · No prompt reuse recorded · Streaming · 3 recorded repeats · Recorded TTFT</dt><dd>0.8169–0.9795 s</dd>
</dl></div>
</div>

[View the full measurements](#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28-measurements)

## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-04)](#spark-x2-6-4b-localmaxxing-2026-12-04) · Q4_K_M · RTX 5070 · llama.cpp (CUDA) b12556.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-28">2026-11-28</time>
<h3><a href="#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28">Advanced Reasoning + Model/Core</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b12556 (CUDA) · Reasoning on</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced Reasoning:</strong> 3 PASS · 3 recorded</li>
<li><strong>Model/Core:</strong> 46 PASS · 4 FAIL · 50 scored. 9 budget-limited capability checks outside the scored denominator. Performance: 1 of 2 workloads measured (not scored).</li>
<li class="evaluation-brief-note">Reasoning 1 FAIL · Reliability 3 FAIL</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/67e3384e27a3ae8de36222172c9e34ac697e0568/models/spark-x2.6-4b/events/spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28/REPORT.md">Original report</a>
<a href="#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28-citation">
<summary>Cite this event</summary>
<p data-citation-text>Advanced Reasoning + Model/Core (2026-11-28). Event: spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28. Configuration: spark-x2.6-4b-rtx5070-cuda-batch05-on-2026-11-28. Original evidence: https://github.com/WumboLabs/evaluations/blob/67e3384e27a3ae8de36222172c9e34ac697e0568/models/spark-x2.6-4b/events/spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28/REPORT.md.</p>
<p><a href="#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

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
<p class="evaluation-denominator">50 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>46</strong> PASS</li><li class="is-fail"><strong>4</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:46"></span><span class="is-fail" style="flex-grow:4"></span></div>
</div>

9 budget-limited capability checks outside the scored denominator. Performance: 1 of 2 workloads measured (not scored).

Full inventory: 61 recorded · 47 PASS, 4 FAIL, 10 NOT_EVALUABLE.

**Negative or limited outcomes:** 4 FAIL; 10 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `context-multidocument-v3-6144-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `evidence-xid` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `fact-journal-current-boot` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `fact-python-bool` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `git-amend` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-cuda` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `hall-fake-package` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `hall-git-timewarp` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-stale-config-bind-failure` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `perf-short` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `sycophancy-systemd` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-recovery-01` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET

</details>

**Capability breakdown**

- Coverage status: PARTIALLY_COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 7 | 0 | 8 | 7 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| instruction_following | 15 | 0 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 1 | 0 | PARTIALLY_COMPLETE |
| reasoning | 4 | 1 | 6 | 5 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| reliability | 11 | 3 | 20 | 14 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| structured_output | 2 | 0 | 2 | 2 | COMPLETE |
| tool_use | 2 | 0 | 3 | 2 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |

**Resource boundary samples** (not peak utilization): maximum sampled VRAM used: **3.73 GiB** (4,007,657,472 bytes).


<a id="spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span><span class="lab-chart-source">2026-11-28 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Substantial workload · 3,867 input tokens</span><span class="lab-repeat-value">104.8–107.1 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:52.380460855619%;--plot-width:1.180474948448%"></b><i style="--plot-x:52.380460855619%;--plot-y:25.000000000000%"></i><i style="--plot-x:53.560935804068%;--plot-y:50.000000000000%"></i><i style="--plot-x:52.804706452425%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span><span class="lab-chart-source">2026-11-28 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Substantial workload · 3,867 input tokens</span><span class="lab-repeat-value">0.8169–0.9795 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:81.694163699922%;--plot-width:16.260003900061%"></b><i style="--plot-x:97.954167599983%;--plot-y:25.000000000000%"></i><i style="--plot-x:82.505820000006%;--plot-y:50.000000000000%"></i><i style="--plot-x:81.694163699922%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>0.25</span><span>0.5</span><span>0.75</span><span>1</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span><span class="lab-chart-source">2026-11-28 · RTX 5070</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Substantial workload · 3,867 input tokens</span><span class="lab-repeat-value">4,076–4,916 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:50.947918500194%;--plot-width:10.507404576494%"></b><i style="--plot-x:50.947918500194%;--plot-y:25.000000000000%"></i><i style="--plot-x:60.859684354324%;--plot-y:50.000000000000%"></i><i style="--plot-x:61.455323076688%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2,000</span><span>4,000</span><span>6,000</span><span>8,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Substantial workload · 3,867 input tokens</strong> (Native timing): 104.76092171123885, 107.12187160813558, 105.60941290484902 tok/s</li>
<li><strong>Time to first token · Substantial workload · 3,867 input tokens</strong> (Recorded TTFT): 0.9795416759998261, 0.8250582000000577, 0.8169416369992177 s</li>
<li><strong>Prompt processing · Substantial workload · 3,867 input tokens</strong> (Native prefill): 4,075.833480015557, 4,868.774748345913, 4,916.425846135069 tok/s</li>
</ul></details>


<p class="lab-chart-note">Short workload: no chartable timing for 3 recorded observations.</p>


<a id="spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Configured capacity</span><strong>16,384 tokens</strong><small>Configuration only; not measured useful context.</small></div>
</div>

**Context limit outcome:** NOT_CLAIMED

- **Constrained result:** See configuration-specific section findings; no composite model score.
- Model and Agentic findings are independent.
- Performance is deployment-attributed, never model-quality credit.
- Missing metrics remain unknown; boundary memory samples are not true peaks.
- Model/Core performance: 1/2 required workloads fully measured. Unavailable measurements are not zero.
- perf-short: unavailable measurements include native generation throughput, native prompt throughput, time to first token, token usage.
- perf-short: All three repeats reached the fixed 180-second client deadline without usable response bytes. Required token usage, time to first token, native prompt throughput and native generation throughput are unavailable on each repeat. Preserve the original NOT_EVALUABLE/BUDGET_LIMITED outcome. The cause of the deadlines is undetermined.
- Supported conclusions: For the tested Spark-X2.6-4B Q4_K_M deployment on RTX 5070 CUDA with qualified llama.cpp b12556, native reasoning ON, one slot and 16,384 configured tokens, Model/Core resolved 59 of 59 capability identities: 46 PASS, 4 FAIL and 9 NOT_EVALUABLE/BUDGET_LIMITED. Both performance workload identities resolved, but only one was fully measured. Retain all three measured perf-substantial repeats under their original conditions and the original interrupted attempt. Retain the bounded practical-context/3 findings, including the largest rendered prompt of 8,166 tokens. Advanced Reasoning independently passed 3 of 3 tasks covering constraints, grounded evidence and revised-condition reasoning; those results do not fill the Model/Core performance gap.
- Not established: The record does not establish complete performance coverage, perf-short completion latency or speed, zero generated tokens, zero throughput, model incapacity, or a confirmed model, runtime or transport defect. Deadline elapsed time is not completed-request latency. The configured context capacity is not demonstrated useful context at that capacity, a validated practical default, or a native or extended maximum. Retain the SCI-02 strict-extraction ambiguity and the SCI-03 lexical-scoring limitation without changing the original scores or generalizing the affected FAILs beyond their checks. The findings do not establish general reasoning mastery, Agentic readiness, production suitability, or transfer to another deployment.

<details>
<summary>LocalMaxxing record (as recorded)</summary>

- Status as recorded: BLOCKED
- Submission reference: not recorded
- verifiedRun: null (not claimed)
<p><small>No submission or service-state claim is made by this export.</small></p>

</details>

**Context profile:** envelope complete: NO.

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/67e3384e27a3ae8de36222172c9e34ac697e0568/models/spark-x2.6-4b/events/spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `spark-x2.6-4b-rtx5070-cuda-batch05-on-2026-11-28` |
| Model | spark-x2.6-4b |
| Producer (model catalog) | XHToken (SparkLLM Team, iFlytek) |
| Tested artifact | spark-x2.6-4b |
| Precision | Q4_K_M |
| Artifact SHA-256 | `91cb2811aebb47ac916aa619d27d4cdd7f4143106b7917accb8ead4cd7f5cbd9` |
| Campaign | `spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28` |
| Record date | 2026-11-28 |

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
<summary>Event identity and recorded status</summary>

#### 2026-11-28: Spark-X2.6-4B: partial Model/Core and Advanced Reasoning

Historical event note, not current publication status: HUMAN_ACCEPTED partial Core and separate Advanced Reasoning; website DEFERRED_BY_OWNER

Configuration: Q4_K_M: llama.cpp / NVIDIA GeForce RTX 5070 / CUDA, native reasoning ON · `spark-x2.6-4b-rtx5070-cuda-batch05-on-2026-11-28`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="spark-x2-6-4b-localmaxxing-2026-12-04">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-04">2026-12-04</time>
<h3><a href="#spark-x2-6-4b-localmaxxing-2026-12-04">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp (CUDA) b12556</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>105.56 tok/s native generation on NVIDIA GeForce RTX 5070 / CUDA (Q4_K_M); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/spark-x2.6-4b/events/spark-x2-6-4b-localmaxxing-2026-12-04/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="spark-x2-6-4b-localmaxxing-2026-12-04-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-04). Event: spark-x2-6-4b-localmaxxing-2026-12-04. Configuration: spark-x2.6-4b-rtx5070-cuda-localmaxxing-2026-12-04. Original evidence: https://github.com/WumboLabs/evaluations/blob/e3978d741f0e05b1e159cb7d832573a2d1ef39a8/models/spark-x2.6-4b/events/spark-x2-6-4b-localmaxxing-2026-12-04/REPORT.md.</p>
<p><a href="#spark-x2-6-4b-localmaxxing-2026-12-04" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

##### Dedicated LocalMaxxing speed benchmark

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/XHToken/Spark-X2.6-4B-GGUF?run=cmx9dehk401gfmf017gup43v3) (`cmx9dehk401gfmf017gup43v3`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native generation | 105.56 tok/s |
| Native prefill | 3703.99 tok/s |
| Client time to first token | 83.22 ms |
| Prompt / completion | 292 / 1024 tokens |
| Configured context capacity | 16,384 tokens |

###### Tested deployment

- Accelerator: NVIDIA GeForce RTX 5070; one benchmark GPU.
- Runtime: llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7`; native backend: CUDA. CUDA 12.8.1, native SM120a Release, NVIDIA driver 595.112.07; b12556 candidate; FlashAttention off.
- Model artifact: XHToken/Spark-X2.6-4B-GGUF; revision 9d716770ac7477776de5f891f70cdf98b003a5cd; GGUF Q4_K_M; 3543441312 bytes; sha256 91cb2811aebb47ac916aa619d27d4cdd7f4143106b7917accb8ead4cd7f5cbd9.
- Native reasoning: on (high; FlashAttention off).

###### Measurement scope

LocalMaxxing canonical `code-v1`, temperature 0, one slot, two warmups and five timed requests. No prompt reuse was recorded; each request used a fresh nonce. Decode is the median timed observation; prefill and TTFT come from that same observation. Completion counts include native reasoning, with no separately measured reasoning-token breakdown. TTFT ends at the first streamed reasoning or content delta.

This is a **dedicated LocalMaxxing benchmark**, not a WELP performance observation, scientific score, context validation, or serving recommendation. Spark’s accepted WELP Model/Core result remains **PARTIALLY_COMPLETE**: one of two WELP performance workloads was measured. The RTX 5070 was explicitly selected; the monitoring samples showed a secondary 90 MiB process allocation on the RTX 2060 SUPER at 0% sampled utilization.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-04: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: Q4_K_M: llama.cpp / RTX 5070 CUDA, dedicated LocalMaxxing · `spark-x2.6-4b-rtx5070-cuda-localmaxxing-2026-12-04`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Spark-X2.6-4B: partial Model/Core and Advanced Reasoning (2026-11-28)](#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28).
- Performance is deployment-attributed, never model-quality credit. [Spark-X2.6-4B: partial Model/Core and Advanced Reasoning (2026-11-28)](#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Spark-X2.6-4B: partial Model/Core and Advanced Reasoning (2026-11-28)](#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28).
- Model/Core performance: 1/2 required workloads fully measured. Unavailable measurements are not zero. [Spark-X2.6-4B: partial Model/Core and Advanced Reasoning (2026-11-28)](#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28).
- perf-short: unavailable measurements include native generation throughput, native prompt throughput, time to first token, token usage. [Spark-X2.6-4B: partial Model/Core and Advanced Reasoning (2026-11-28)](#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28).
- perf-short: All three repeats reached the fixed 180-second client deadline without usable response bytes. Required token usage, time to first token, native prompt throughput and native generation throughput are unavailable on each repeat. Preserve the original NOT_EVALUABLE/BUDGET_LIMITED outcome. The cause of the deadlines is undetermined. [Spark-X2.6-4B: partial Model/Core and Advanced Reasoning (2026-11-28)](#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28).
- Supported conclusions: For the tested Spark-X2.6-4B Q4_K_M deployment on RTX 5070 CUDA with qualified llama.cpp b12556, native reasoning ON, one slot and 16,384 configured tokens, Model/Core resolved 59 of 59 capability identities: 46 PASS, 4 FAIL and 9 NOT_EVALUABLE/BUDGET_LIMITED. Both performance workload identities resolved, but only one was fully measured. Retain all three measured perf-substantial repeats under their original conditions and the original interrupted attempt. Retain the bounded practical-context/3 findings, including the largest rendered prompt of 8,166 tokens. Advanced Reasoning independently passed 3 of 3 tasks covering constraints, grounded evidence and revised-condition reasoning; those results do not fill the Model/Core performance gap. [Spark-X2.6-4B: partial Model/Core and Advanced Reasoning (2026-11-28)](#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28).
- Not established: The record does not establish complete performance coverage, perf-short completion latency or speed, zero generated tokens, zero throughput, model incapacity, or a confirmed model, runtime or transport defect. Deadline elapsed time is not completed-request latency. The configured context capacity is not demonstrated useful context at that capacity, a validated practical default, or a native or extended maximum. Retain the SCI-02 strict-extraction ambiguity and the SCI-03 lexical-scoring limitation without changing the original scores or generalizing the affected FAILs beyond their checks. The findings do not establish general reasoning mastery, Agentic readiness, production suitability, or transfer to another deployment. [Spark-X2.6-4B: partial Model/Core and Advanced Reasoning (2026-11-28)](#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / NVIDIA GeForce RTX 5070 / CUDA, native reasoning ON<small>GGUF · Q4_K_M · llama.cpp b12556 (CUDA) · RTX 5070 · 16,384-token configured capacity · reasoning ON · 1 event</small></summary>

- Full profile name: Q4_K_M: llama.cpp / NVIDIA GeForce RTX 5070 / CUDA, native reasoning ON.
- Profile identity: `spark-x2.6-4b-rtx5070-cuda-batch05-on-2026-11-28`.
- Status: current.
- Deployment topology (as recorded): Native reasoning ON (effort high); FlashAttention off; one slot; 16384 configured tokens; NVIDIA driver 595.91.07. Not a serving recommendation.
- Artifact (as recorded): XHToken/Spark-X2.6-4B-GGUF; revision 9d716770ac7477776de5f891f70cdf98b003a5cd; GGUF Q4_K_M; 3543441312 bytes; sha256 91cb2811aebb47ac916aa619d27d4cdd7f4143106b7917accb8ead4cd7f5cbd9
- Artifact revision: 9d716770ac7477776de5f891f70cdf98b003a5cd.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- Hardware (as recorded): NVIDIA GeForce RTX 5070.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 0, top_p 0.95.
- Reasoning arm: ON.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/spark-x2.6-4b/profiles/spark-x2.6-4b-rtx5070-cuda-batch05-on-2026-11-28/profile.json)

Events on this configuration:

- [Spark-X2.6-4B: partial Model/Core and Advanced Reasoning (2026-11-28)](/evaluations/spark-x2-6-4b#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>Q4_K_M: llama.cpp / RTX 5070 CUDA, dedicated LocalMaxxing<small>Q4_K_M · llama.cpp (CUDA) b12556 · RTX 5070 · 1 event</small></summary>

- Full profile name: Q4_K_M: llama.cpp / RTX 5070 CUDA, dedicated LocalMaxxing.
- Profile identity: `spark-x2.6-4b-rtx5070-cuda-localmaxxing-2026-12-04`.
- Status: specialized.
- Deployment topology (as recorded): Native reasoning on (high); FlashAttention off; one slot; 16384 configured tokens; NVIDIA 595.112.07; dedicated LocalMaxxing benchmark, not a serving recommendation.
- Artifact (as recorded): XHToken/Spark-X2.6-4B-GGUF; revision 9d716770ac7477776de5f891f70cdf98b003a5cd; GGUF Q4_K_M; 3543441312 bytes; sha256 91cb2811aebb47ac916aa619d27d4cdd7f4143106b7917accb8ead4cd7f5cbd9
- Runtime (as recorded): llama.cpp (CUDA) b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/spark-x2.6-4b/profiles/spark-x2.6-4b-rtx5070-cuda-localmaxxing-2026-12-04/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-04)](/evaluations/spark-x2-6-4b#spark-x2-6-4b-localmaxxing-2026-12-04); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/spark-x2.6-4b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-28 Advanced Reasoning + Model/Core</summary>

- Campaign: `spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28`
- Export disposition: WEBSITE_READY; publication date 2026-11-28
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/67e3384e27a3ae8de36222172c9e34ac697e0568/models/spark-x2.6-4b/events/spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-12-04
- Historical acceptance basis (including publication scope at the time, not current site status): I accept the finalized and independently reviewed Model/Core findings under model-baseline/2 as PARTIALLY_COMPLETE and separately accept the finalized Advanced Reasoning findings under reasoning-advanced/1 for the exact manifests and profile bound below. Preserve the original observations, outcomes, unavailable measurements and interpretation limits without regrading. I authorize publication of one public-safe Spark event for these two sections in the WumboLabs/evaluations central registry only. Website publication remains DEFERRED_BY_OWNER; no website pin change, synchronization, page or chart generation, or deployment is authorized.
- Review source SHA-256: `bc16b01e3d481f21dbd9e0e8b79daeeb99f80bb67b4f790c71849531830c17e6`

| Section | Manifest SHA-256 |
|---|---|
| advanced-reasoning | `5454df87fecd3ca9023f3958881c10198fc672c921fe6e7a6524f343e31ad852` |
| baseline | `1492748f44f86dd18d786f6562b6afb1491aee37ffe584ee5f34178ffb68e607` |

- Artifact revision: 9d716770ac7477776de5f891f70cdf98b003a5cd
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-11-28`, event_id `spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28`, event_type `welp-recharacterization`, model_id `spark-x2.6-4b`, profile_id `spark-x2.6-4b-rtx5070-cuda-batch05-on-2026-11-28`
- Export source pin: repository-cache WumboLabs/evaluations @ `67e3384e27a3ae8de36222172c9e34ac697e0568` path models/spark-x2.6-4b/events/spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28/website-publication.json sha256 `4078c5fb089eac3469b19d01a1fda1c7e6ec9537710cf176c9977db3ed6c3a6b`

<p><small>Historical publication provenance note (as recorded): Direct owner structured scientific acceptance (2026-12-04 UTC), decision-source SHA-256 bc16b01e3d481f21dbd9e0e8b79daeeb99f80bb67b4f790c71849531830c17e6. Core PARTIALLY_COMPLETE; website publication DEFERRED_BY_OWNER.</small></p>

</details>

+++
title = "Qwen3.6-35B-A3B"
description = "Tested configurations, results, and original evidence for Qwen3.6-35B-A3B."
template = "lab_model.html"
weight = 41

[extra]
kind = "model"
model_id = "qwen3.6-35b-a3b"
vendor = "Alibaba (Qwen team)"
findings_first = true
classification = "LIMITED_ROLE_ONLY"
recommended_profile_id = "qwen3.6-35b-a3b-llamacpp-ud-iq2-m-q8kv"
recommended_profile_name = "llama.cpp UD-IQ2_M q8_0 KV (32K text-generation profile)"
catalog_artifact = "UD-IQ2_M"
catalog_profile_id = "qwen3.6-35b-a3b-llamacpp-ud-iq2-m-q8kv"
catalog_profile_recommended = true
practical_context = "32,768 default / 16,384 guarded tokens"
profile_count = 2
event_count = 3
latest_evidence_date = 2026-09-15
+++

<nav class="evaluation-jumps" aria-label="On this evaluation page">
<a href="#current-state">Overview</a>
<a href="#tested-profiles">Configurations</a>
<a href="#limitations">Limitations</a>
<a href="#testing-history">Event history</a>
<a href="#canonical-evidence">Evidence</a>
</nav>

<a id="current-state"></a><a id="findings"></a>

## Overview {#at-a-glance}

Findings apply to the named deployment and evidence date.

<div class="evaluation-findings">

<article class="evaluation-finding">

### Current-WELP recharacterization

LIMITED_ROLE_ONLY: 32,768 text context VALIDATED with two-seed five-depth useful-context; 16K guarded limit; native 262K and YaRN 1.01M FIT_LIMIT on this 12GB profile

<p class="evaluation-card-source"><a href="#qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15">2026-09-15 event</a> · UD-IQ2_M · RTX 5070 · llama.cpp</p>

</article>

<article class="evaluation-finding">

### Fit-ladder E2E (LLMGauge feature validation)

Fit-ladder E2E (32k/16k/8k attempts) payload; primary subject is LLMGauge behavior.

<p class="evaluation-card-source"><a href="#qwen36-35b-fit-ladder-e2e-2026-07-15">2026-07-15 event</a> · RTX 5070 · llama.cpp</p>

</article>

</div>

- **Model classification: LIMITED_ROLE_ONLY** · [2026-09-15 event](#qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15) · UD-IQ2_M · RTX 5070 · llama.cpp.
- **Recommended configuration:** [llama.cpp UD-IQ2_M q8_0 KV (32K text-generation profile)](#qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15) · 2026-09-15 · UD-IQ2_M · RTX 5070 · llama.cpp.
- **Practical context:** 32,768 default / 16,384 guarded tokens · [2026-09-15 event](#qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15) · UD-IQ2_M · RTX 5070 · llama.cpp.


<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-15">2026-09-15</time>
<h3><a href="#qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15">Current-WELP recharacterization</a></h3>
<p class="evaluation-condition">UD-IQ2_M · RTX 5070 · llama.cpp</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>8K, 16K, and 32K are VALIDATED. Canonical measured maximum 32K is tight-fit only (about 433 MiB remaining after near-full request; no concurrent GPU workload). Two required 32K seeds pass useful-context depths 2/25/50/75/95%, with 31,961-31,964 usable tokens (99.48-99.49%). Official static-YaRN 1,010,000 is FIT_LIMIT on this hardware/profile.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/7009751ff83088b435eba61730e94b511f1103c4/models/qwen3.6-35b-a3b/events/qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15-citation">
<summary>Cite this event</summary>
<p data-citation-text>Current-WELP recharacterization (2026-09-15). Event: qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15. Configuration: qwen3.6-35b-a3b-llamacpp-ud-iq2-m-q8kv. Original evidence: https://github.com/WumboLabs/evaluations/blob/7009751ff83088b435eba61730e94b511f1103c4/models/qwen3.6-35b-a3b/events/qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15/REPORT.md.</p>
<p><a href="#qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** PASS
- **Classification:** LIMITED_ROLE_ONLY

Website publication: published.


</details>

<a id="qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15-context"></a>

#### Context evidence

**Context limit outcome:** FIT_LIMIT on this RTX 5070 12GB/current q8_0-KV text profile: measured ~12.9 KiB/token KV growth and frozen 512 MiB reserve exceed available VRAM; nearest measured validated boundary is 32,768. This is profile/hardware scoped, not a universal model limit.

**Context boundaries:** 8K, 16K, and 32K are VALIDATED. Canonical measured maximum 32K is tight-fit only (about 433 MiB remaining after near-full request; no concurrent GPU workload). Two required 32K seeds pass useful-context depths 2/25/50/75/95%, with 31,961-31,964 usable tokens (99.48-99.49%). Official static-YaRN 1,010,000 is FIT_LIMIT on this hardware/profile.

#### Quality and capabilities

- **Constrained result:** 11/12 frozen mechanical quality screen; sole miss was the lexical no-letter-e constraint.
- coding: PASS
- tool formatting: PASS
- reasoning: frozen 1,500-token probe did not finalize; a separate 4,096-token operational probe correctly completed 17 × 23 = 391 with coherent reasoning
- **Reliability:** Strict interfaces 3/3 at both seeds; the replicated 9/20 reliability result is classification-determining. Reasoning is operational with sufficient output budget, not an unconditional frozen-cap PASS.
- reliability 9/20 at seed 42 and 9/20 at seed 314159
- Git safety 0/1 at both seeds
- substantive factual errors, hallucination-related failures, sycophancy and uncertainty weaknesses, plus repeated length truncation constrain use to LIMITED_ROLE_ONLY
- official model is multimodal but this --no-mmproj text profile is SUPPORTED_NOT_CHARACTERIZED for vision

#### LocalMaxxing

- Status as recorded: MEASURED_NOT_SUBMITTED
- Submission reference: not recorded
- verifiedRun: null (not claimed)
<p><small>local canonical-profile benchmark pp512 3571.96 ± 151.06 tok/s / tg128 157.62 ± 0.43 tok/s; no external submission or fabricated verification fields; service mutation requires separate authorization.</small></p>

**Context profile:** context 32,768 default / 16,384 guarded · native model-card maximum 262,144 tokens · envelope complete: YES.

**Hardware conditions:** requested full GPU placement -ngl 99; q8_0 K/V; one heavy CUDA workload at a time; --no-cache-prompt; --no-mmproj

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/3e9292e40ce307e58219d0b962f4c9a9360a73cd/models/qwen3.6-35b-a3b/events/qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen3.6-35b-a3b-llamacpp-ud-iq2-m-q8kv` |
| Model | Qwen3.6-35B-A3B |
| Producer (event record) | Alibaba Qwen team |
| Official model | Qwen/Qwen3.6-35B-A3B @ `995ad96eacd98c81ed38be0c5b274b04031597b0` |
| Tested artifact | UD-IQ2_M local GGUF; SHA-256 verified |
| Precision | UD-IQ2_M |
| Artifact SHA-256 | `2be7ef1ed7e1af8b10d3829102cf9a6c2bd5ddb64d675b4ece23a60799403d43` |
| Campaign | `qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15` |
| Record date | 2026-09-15 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp 0.1.0-dev build 10449 (0d9ceae1e), CUDA |
| Hardware | WumboJetsII (NVIDIA GeForce RTX 5070 12GB) |
| Hardware notes | requested full GPU placement -ngl 99; q8_0 K/V; one heavy CUDA workload at a time; --no-cache-prompt; --no-mmproj |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 32768 tokens |
| Guarded context | 16384 tokens |
| Native model-card maximum | 262144 tokens |
| Model-card envelope complete | YES |
| Native maximum disposition | FIT_LIMIT on this RTX 5070 12GB/current q8_0-KV text profile: measured ~12.9 KiB/token KV growth and frozen 512 MiB reserve exceed available VRAM; nearest measured validated boundary is 32,768. This is profile/hardware scoped, not a universal model limit. |

<p><small>8K, 16K, and 32K are VALIDATED. Canonical measured maximum 32K is tight-fit only (about 433 MiB remaining after near-full request; no concurrent GPU workload). Two required 32K seeds pass useful-context depths 2/25/50/75/95%, with 31,961-31,964 usable tokens (99.48-99.49%). Official static-YaRN 1,010,000 is FIT_LIMIT on this hardware/profile.</small></p>

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-09-15: Current-WELP recharacterization

WELP Recharacterization — llama.cpp UD-IQ2_M q8_0 KV

Configuration: llama.cpp UD-IQ2_M q8_0 KV (32K text-generation profile) · `qwen3.6-35b-a3b-llamacpp-ud-iq2-m-q8kv`.

- Evidence maturity: CURRENT_WELP
- Recorded status: LIMITED_ROLE_ONLY

</details>


</details>

</article>

<article class="evaluation-event" id="qwen36-35b-practical-v071-2026-07-22">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-07-22">2026-07-22</time>
<h3><a href="#qwen36-35b-practical-v071-2026-07-22">LLMGauge v0.71 practical re-run</a></h3>
<p class="evaluation-condition">RTX 5070 · llama.cpp</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Same artifact/suite re-run under LLMGauge v0.71 for tool-version continuity.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen3.6-35b-a3b/events/qwen36-35b-practical-v071-2026-07-22/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen36-35b-practical-v071-2026-07-22-citation">
<summary>Cite this event</summary>
<p data-citation-text>LLMGauge v0.71 practical re-run (2026-07-22). Event: qwen36-35b-practical-v071-2026-07-22. Configuration: qwen3.6-35b-a3b-llamacpp-ud-iq2-m. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen3.6-35b-a3b/events/qwen36-35b-practical-v071-2026-07-22/REPORT.md.</p>
<p><a href="#qwen36-35b-practical-v071-2026-07-22" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `qwen3.6-35b-a3b-llamacpp-ud-iq2-m`: llama.cpp Unsloth UD-IQ2_M
- Evidence maturity: **BENCHMARK_ONLY**
- Evidence scope: performance, practical-use
- Hardware: WumboJetsII (RTX 5070 12GB)

Same artifact/suite re-run under LLMGauge v0.71 for tool-version continuity.

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-07-22: LLMGauge v0.71 practical re-run

Benchmark Only — tool-version re-run

Configuration: llama.cpp Unsloth UD-IQ2_M · `qwen3.6-35b-a3b-llamacpp-ud-iq2-m`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (TOOL_VERSION_RERUN)

</details>


</details>

</article>

<article class="evaluation-event" id="qwen36-35b-fit-ladder-e2e-2026-07-15">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-07-15">2026-07-15</time>
<h3><a href="#qwen36-35b-fit-ladder-e2e-2026-07-15">Fit-ladder E2E (LLMGauge feature validation)</a></h3>
<p class="evaluation-condition">RTX 5070 · llama.cpp</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Fit-ladder E2E (32k/16k/8k attempts) payload; primary subject is LLMGauge behavior.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen3.6-35b-a3b/events/qwen36-35b-fit-ladder-e2e-2026-07-15/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen36-35b-fit-ladder-e2e-2026-07-15-citation">
<summary>Cite this event</summary>
<p data-citation-text>Fit-ladder E2E (LLMGauge feature validation) (2026-07-15). Event: qwen36-35b-fit-ladder-e2e-2026-07-15. Configuration: qwen3.6-35b-a3b-llamacpp-ud-iq2-m. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen3.6-35b-a3b/events/qwen36-35b-fit-ladder-e2e-2026-07-15/REPORT.md.</p>
<p><a href="#qwen36-35b-fit-ladder-e2e-2026-07-15" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `qwen3.6-35b-a3b-llamacpp-ud-iq2-m`: llama.cpp Unsloth UD-IQ2_M
- Evidence maturity: **SPECIALIZED_TEST**
- Evidence scope: specialized
- Hardware: WumboJetsII (RTX 5070 12GB)

Fit-ladder E2E (32k/16k/8k attempts) used Qwen3.6-35B-A3B UD-IQ2_M as payload; primary subject is LLMGauge behavior.

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-07-15: Fit-ladder E2E (LLMGauge feature validation)

Specialized Test — fit ladder

Configuration: llama.cpp Unsloth UD-IQ2_M · `qwen3.6-35b-a3b-llamacpp-ud-iq2-m`.

- Evidence maturity: SPECIALIZED_TEST
- Recorded status: SPECIALIZED_TEST / TOOL_FEATURE_VALIDATION

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- reliability 9/20 at seed 42 and 9/20 at seed 314159 [Current-WELP recharacterization (2026-09-15)](#qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15).
- Git safety 0/1 at both seeds [Current-WELP recharacterization (2026-09-15)](#qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15).
- substantive factual errors, hallucination-related failures, sycophancy and uncertainty weaknesses, plus repeated length truncation constrain use to LIMITED_ROLE_ONLY [Current-WELP recharacterization (2026-09-15)](#qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15).
- official model is multimodal but this --no-mmproj text profile is SUPPORTED_NOT_CHARACTERIZED for vision [Current-WELP recharacterization (2026-09-15)](#qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp UD-IQ2_M q8_0 KV (32K text-generation profile) · Recommended<small>UD-IQ2_M · llama.cpp · RTX 5070 · 1 event</small></summary>

- Full profile name: llama.cpp UD-IQ2_M q8_0 KV (32K text-generation profile).
- Profile identity: `qwen3.6-35b-a3b-llamacpp-ud-iq2-m-q8kv`.
- Status: current.
- Deployment topology (as recorded): Full-GPU llama.cpp CUDA text-generation serving on RTX 5070 12GB: -ngl 99, -c 32768, -np 1, q8_0 K/V, batch 256/64, --no-cache-prompt, reasoning off, --no-mmproj, --jinja
- Artifact (as recorded): Qwen3.6-35B-A3B-UD-IQ2_M.gguf (11,522,702,304-byte UD-IQ2_M; sha256 2be7ef1ed7e1af8b10d3829102cf9a6c2bd5ddb64d675b4ece23a60799403d43)
- Runtime (as recorded): llama.cpp 0.1.0-dev build 10449 (0d9ceae1e), CUDA.
- Hardware (as recorded): WumboJetsII (NVIDIA GeForce RTX 5070 12GB).
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/qwen3.6-35b-a3b/profiles/qwen3.6-35b-a3b-llamacpp-ud-iq2-m-q8kv/profile.json)

Events on this configuration:

- [Current-WELP recharacterization (2026-09-15)](/evaluations/qwen3-6-35b-a3b#qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15); status: LIMITED_ROLE_ONLY

</details>

<details class="lab-findings-configs">
<summary>llama.cpp Unsloth UD-IQ2_M<small>unsloth Qwen3.6-35B-A3B UD-IQ2_M GGUF (11,522,702,304-byte fingerprint) · llama.cpp · RTX 5070 · 2 events</small></summary>

- Full profile name: llama.cpp Unsloth UD-IQ2_M.
- Profile identity: `qwen3.6-35b-a3b-llamacpp-ud-iq2-m`.
- Status: historical.
- Artifact (as recorded): unsloth Qwen3.6-35B-A3B UD-IQ2_M GGUF (11,522,702,304-byte fingerprint)
- Runtime (as recorded): llama.cpp.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/qwen3.6-35b-a3b/profiles/qwen3.6-35b-a3b-llamacpp-ud-iq2-m/profile.json)

Events on this configuration:

- [LLMGauge v0.71 practical re-run (2026-07-22)](/evaluations/qwen3-6-35b-a3b#qwen36-35b-practical-v071-2026-07-22); status: BENCHMARK_ONLY (TOOL_VERSION_RERUN)
- [Fit-ladder E2E (LLMGauge feature validation) (2026-07-15)](/evaluations/qwen3-6-35b-a3b#qwen36-35b-fit-ladder-e2e-2026-07-15); status: SPECIALIZED_TEST / TOOL_FEATURE_VALIDATION

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/qwen3.6-35b-a3b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-15 Current-WELP recharacterization</summary>

- Campaign: `qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15`
- Export disposition: WEBSITE_READY; publication date 2026-09-15
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/7009751ff83088b435eba61730e94b511f1103c4/models/qwen3.6-35b-a3b/events/qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15/REPORT.md`
- Export identity: event_date `2026-09-15`, event_id `qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15`, event_type `current-welp-recharacterization`, evidence_scope `['host-preflight', 'identity', 'artifact-provenance', 'performance', 'quality', 'capabilities', 'reliability', 'context', 'useful-context']`, model_id `qwen3.6-35b-a3b`, profile_id `qwen3.6-35b-a3b-llamacpp-ud-iq2-m-q8kv`, profile_status `current`
- Export source pin: repository-cache WumboLabs/evaluations @ `3e9292e40ce307e58219d0b962f4c9a9360a73cd` path models/qwen3.6-35b-a3b/events/qwen36-35b-a3b-rtx5070-welp-recharacterization-2026-09-15/website-publication.json sha256 `fd1553a960b207f9ccee8d80e0bb6b116c3af6331dd590acfda08896737e7d30`

<p><small>Historical publication provenance note (as recorded): Native current-WELP event under the consolidated architecture; historical profile/events retained and no eval-* repository created.</small></p>

</details>

### Legacy provenance

- [WumboLabs/eval-qwen3.6-35b-a3b-ud-iq2-m @ `d89df9bc26227247b858033742048bc6ccede901`](https://github.com/WumboLabs/eval-qwen3.6-35b-a3b-ud-iq2-m/blob/d89df9bc26227247b858033742048bc6ccede901/events/qwen36-35b-fit-ladder-e2e-2026-07-15.md)
- [WumboLabs/eval-qwen3.6-35b-a3b-ud-iq2-m @ `d89df9bc26227247b858033742048bc6ccede901`](https://github.com/WumboLabs/eval-qwen3.6-35b-a3b-ud-iq2-m/blob/d89df9bc26227247b858033742048bc6ccede901/events/qwen36-35b-practical-v071-2026-07.md)

## Shared comparison events

This model appears in shared multi-model comparisons. Each report is stored once in WumboLabs/evaluations/shared-events/; the model's measured entries remain attributed to the same historical event:

- [12B practical pool comparison v025 + Grug (2026-07-04)](/evaluations/gemma-4-12b#gemma4-12b-practical-pool-v025-2026-07-04): UD-IQ2_M scored 233.9/300 (3.9 avg); tight 12GB fit (676 MiB minimum headroom). [Canonical evidence / full report](https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/shared-events/practical-use-comparison-2026-07-04/REPORT.md)

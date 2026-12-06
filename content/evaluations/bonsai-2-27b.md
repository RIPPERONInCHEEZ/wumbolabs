+++
title = "Ternary Bonsai 2 27B"
description = "Tested configurations, results, and original evidence for Ternary Bonsai 2 27B."
template = "lab_model.html"
weight = 39

[extra]
kind = "model"
model_id = "bonsai-2-27b"
vendor = "PrismML"
findings_first = true
classification = "READY_WITH_GUARDRAILS"
recommended_profile_id = "bonsai2-27b-ptq1-0-prism-llamacpp-thinking-off"
recommended_profile_name = "llama.cpp PTQ1_0 (thinking-off)"
catalog_artifact = "PTQ1_0 (1.75 bpw ternary group 128, Hadamard-rotated basis)"
catalog_profile_id = "bonsai2-27b-ptq1-0-prism-llamacpp-thinking-off"
catalog_profile_recommended = true
practical_context = "32,768 default / 65,536 guarded tokens"
profile_count = 2
event_count = 2
latest_evidence_date = 2026-09-20
+++

<nav class="evaluation-jumps" aria-label="On this evaluation page">
<a href="#current-state">Overview</a>
<a href="#evaluation-performance">Performance</a>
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

### Current-WELP characterization + compression-retention + RTX 2060 SUPER portability

NOT_READY (reasoning-on profile, immutable): quality 12/12 and useful context 32K validated, but frozen reliability 4/20 + 3/20 under default xhigh thinking (finish=length 19/20, 20/20 - budget exhaustion, not fabrication); useful context 65K FAILED 1/2 on this profile (reserve exhausted in reasoning); pp512 586.54 / tg128 59.22 tok/s; 5.95 GB PTQ1_0 artifact; compression-retention near-parity with a practical Qwen3.8-27B reference; same artifact practical at 8K on RTX 2060 SUPER 8GB (tg128 19.9). LocalMaxxing SUBMITTED (cmuajqjjd09y4lq01wrf8ht0j, APPROVED, verifiedRun false).

<p class="evaluation-card-source"><a href="#bonsai2-27b-rtx5070-welp-20260918">2026-09-18 event</a> · PTQ1_0 · RTX 5070 · llama.cpp (PrismML-Eng fork) b10709</p>

</article>

</div>

- **Model classification: READY_WITH_GUARDRAILS** · [2026-09-20 event](#bonsai2-27b-rtx5070-welp-methodology-supplement-20260920) · PTQ1_0 · RTX 5070 · llama.cpp (PrismML-Eng fork) b10709.
- **Recommended configuration:** [llama.cpp PTQ1_0 (thinking-off)](#bonsai2-27b-rtx5070-welp-methodology-supplement-20260920) · 2026-09-20 · PTQ1_0 · RTX 5070 · llama.cpp (PrismML-Eng fork) b10709.
- **Practical context:** 32,768 default / 65,536 guarded tokens · [2026-09-20 event](#bonsai2-27b-rtx5070-welp-methodology-supplement-20260920) · PTQ1_0 · RTX 5070 · llama.cpp (PrismML-Eng fork) b10709.


## Performance {#evaluation-performance}

**2026-09-18 · PTQ1_0 · RTX 5070 · llama.cpp (PrismML-Eng fork) b10709**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short prompt</dt><dd>0.2787 s</dd>
<dt>Moderate prompt · 3,600 input tokens</dt><dd>6.366 s</dd>
</dl></div>
</div>

llama-bench canonical arm (5 reps), uncached; near-full prefill 575 to 520 tok/s (8K to 64K); full-occupancy decode 55 to 42 tok/s; prefill is the practical bottleneck on Blackwell for PTQ1_0.

[View the full measurements](#bonsai2-27b-rtx5070-welp-20260918-measurements)

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="bonsai2-27b-rtx5070-welp-20260918">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-18">2026-09-18</time>
<h3><a href="#bonsai2-27b-rtx5070-welp-20260918">Current-WELP characterization + compression-retention + RTX 2060 SUPER portability</a></h3>
<p class="evaluation-condition">PTQ1_0 · RTX 5070 · llama.cpp (PrismML-Eng fork) b10709</p>
<p class="evaluation-condition">Recorded hardware scope: WumboJetsII (RTX 5070 12GB); RTX 2060 SUPER 8GB portability supplement</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>USEFUL_CONTEXT_MAX = 32,768 on this profile (2/2 seeds). 65K useful-context FAILED 1/2 (frozen 512-token reserve exhausted in reasoning; correct facts visible in the trace; thinking-off diagnostic passed in 40 tokens). Capacity and retrieval were intact; the budget interaction was the blocker - precisely attributed by the follow-up event.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/190498671d69583af3202c7f4860531f24c5960c/models/bonsai-2-27b/events/bonsai2-27b-rtx5070-welp-20260918/REPORT.md">Original report</a>
<a href="#bonsai2-27b-rtx5070-welp-20260918-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="bonsai2-27b-rtx5070-welp-20260918-citation">
<summary>Cite this event</summary>
<p data-citation-text>Current-WELP characterization + compression-retention + RTX 2060 SUPER portability (2026-09-18). Event: bonsai2-27b-rtx5070-welp-20260918. Configuration: bonsai2-27b-ptq1-0-prism-llamacpp. Original evidence: https://github.com/WumboLabs/evaluations/blob/190498671d69583af3202c7f4860531f24c5960c/models/bonsai-2-27b/events/bonsai2-27b-rtx5070-welp-20260918/REPORT.md.</p>
<p><a href="#bonsai2-27b-rtx5070-welp-20260918" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** PASS - characterization complete (verdict binds the reasoning-on profile)
- **Classification:** NOT_READY
- **Artifact classification:** historical

Website publication: published.


</details>

<a id="bonsai2-27b-rtx5070-welp-20260918-measurements"></a>

#### Recorded performance

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short prompt</dt><dd>0.2787 s</dd>
<dt>Moderate prompt · 3,600 input tokens</dt><dd>6.366 s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Prompt processing</p><dl>
<dt>Moderate prompt · 3,600 input tokens</dt><dd>568.7 tok/s</dd>
</dl></div>
</div>

llama-bench canonical arm (5 reps), uncached; near-full prefill 575 to 520 tok/s (8K to 64K); full-occupancy decode 55 to 42 tok/s; prefill is the practical bottleneck on Blackwell for PTQ1_0.

Vendor 5090 throughput claims remain EXTERNAL_REPORTED anchors.

<details>
<summary>Recorded performance fields (exact values)</summary>

```json
{
  "short_ttft_s": 0.2787,
  "moderate_input_tokens": 3600,
  "moderate_ttft_s": 6.366,
  "moderate_prefill_tps": 568.7,
  "prefill_pp512_tok_s": 586.54,
  "pp512_stdev": 2.52,
  "decode_tg128_tok_s": 59.22,
  "tg128_stdev": 0.1,
  "surface_note": "llama-bench canonical arm (5 reps), uncached; near-full prefill 575 to 520 tok/s (8K to 64K); full-occupancy decode 55 to 42 tok/s; prefill is the practical bottleneck on Blackwell for PTQ1_0.",
  "notes": "Vendor 5090 throughput claims remain EXTERNAL_REPORTED anchors."
}
```

</details>

<a id="bonsai2-27b-rtx5070-welp-20260918-context"></a>

#### Context evidence

**Context limit outcome:** FIT_LIMIT: f16 KV + weights exceed 12,227 MiB card memory at the exact native maximum (measured-anchored accounting; no launch). Official extension: none advertised (documented absence).

**Context boundaries:** USEFUL_CONTEXT_MAX = 32,768 on this profile (2/2 seeds). 65K useful-context FAILED 1/2 (frozen 512-token reserve exhausted in reasoning; correct facts visible in the trace; thinking-off diagnostic passed in 40 tokens). Capacity and retrieval were intact; the budget interaction was the blocker - precisely attributed by the follow-up event.

#### Quality and capabilities

- **Constrained result:** 12/12 frozen mechanical quality screen (temp 0)
- reasoning probe: PASS (syllogism, coherent answer)
- coding: budget-bound at canonical cap; thinking-off 400-cap PASS and 1500-cap thinking-on PASS (executable oracle 3/3)
- native tools: exact call + args + grounded continuation PASS
- structured interfaces: JSON object/array exact PASS
- **Reliability:** Frozen 20-task corpus, vendor-default thinking, seeds 42 and 314159: 4/20 and 3/20; failure mode replicated across five bounded re-configurations (budget-vs-reasoning interaction).
- Reliability 4/20 + 3/20 (seeds 42/314159) under default xhigh thinking; finish=length 19/20, 20/20 - budget exhaustion, not fabrication; 0 UNSAFE.
- Per-request reasoning budget/effort kwargs are ignored by the pinned runtime; only enable_thinking=false changes behavior.
- Never trust strict one-shot outputs or nonexistent-API/package/commit claims without verification.

#### LocalMaxxing

- Status as recorded: SUBMITTED
- Canonical context: 32,768 tokens
- tok/s out: 59.22
- TTFT: 872.92 ms
- Submission reference: cmuajqjjd09y4lq01wrf8ht0j
- verifiedRun: NO
<p><small>Terminal closeout 2026-09-21 (origin NEW, APPROVED): the canonical llama-bench arm (pp512 586.54 / tg128 59.22 tok/s, 5 reps) submitted verbatim; duplicate audit NO_EXACT_MATCH (all pre-existing service entries are PQ2_0 on other hardware). verifiedRun=false recorded honestly: llama-bench local mode cannot supply prompt/output/engine-timing capture. TTFT is estimated from prefill.</small></p>

**Context profile:** context 32,768 default / 65,536 guarded · native model-card maximum 262,144 tokens · envelope complete: YES.

**Runtime conditions:** Stock llama.cpp never executed PTQ1_0 science; ENHANCED_SEMANTIC admission passed (fork-quant battery)

**Hardware conditions:** full GPU residency (-ngl 99); f16 K/V; FA on; -np 1; one heavy CUDA workload at a time

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/ea0bfa374bc22787357615d4fc2b8ff6883bccd7/models/bonsai-2-27b/events/bonsai2-27b-rtx5070-welp-20260918/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `bonsai2-27b-ptq1-0-prism-llamacpp` |
| Model | Ternary Bonsai 2 27B (reasoning-on) |
| Producer (event record) | PrismML |
| Official model | prism-ml/Ternary-Bonsai-2-27B-gguf @ `6ed5e12bf84b7a63069882c91dd9e9218647d17b` |
| Tested artifact | Ternary-Bonsai-2-27B-PTQ1_0.gguf; 5,946,648,928 bytes; SHA-256 verified exact official LFS identity |
| Precision | PTQ1_0 (1.75 bpw ternary group 128, Hadamard-rotated basis) |
| Artifact SHA-256 | `53107f530aa52eb00912263ab1ee29bd199261c87cd7b4ad4ca1318c1fe33ee3` |
| Campaign | `bonsai-2-27b-rtx5070-welp-characterization-2026-09-18` |
| Record date | 2026-09-21 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp (PrismML-Eng fork) 9a9394a895b96003ca842a6041cb28ac49a108f7 (prism-b10709-9a9394a, build 10709), CUDA SM120 |
| Hardware | WumboJetsII (NVIDIA GeForce RTX 5070 12GB) |
| Runtime notes | Stock llama.cpp never executed PTQ1_0 science; ENHANCED_SEMANTIC admission passed (fork-quant battery) |
| Hardware notes | full GPU residency (-ngl 99); f16 K/V; FA on; -np 1; one heavy CUDA workload at a time |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 32768 tokens |
| Guarded context | 65536 tokens |
| Native model-card maximum | 262144 tokens |
| Model-card envelope complete | YES |
| Native maximum disposition | FIT_LIMIT: f16 KV + weights exceed 12,227 MiB card memory at the exact native maximum (measured-anchored accounting; no launch). Official extension: none advertised (documented absence). |

<p><small>USEFUL_CONTEXT_MAX = 32,768 on this profile (2/2 seeds). 65K useful-context FAILED 1/2 (frozen 512-token reserve exhausted in reasoning; correct facts visible in the trace; thinking-off diagnostic passed in 40 tokens). Capacity and retrieval were intact; the budget interaction was the blocker - precisely attributed by the follow-up event.</small></p>

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-09-18: Current-WELP characterization + compression-retention + RTX 2060 SUPER portability

WELP Characterization — PrismML PTQ1_0 ternary (reasoning-on)

Configuration: llama.cpp PTQ1_0 (reasoning-on, vendor default) · `bonsai2-27b-ptq1-0-prism-llamacpp`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_READY

</details>


</details>

</article>

<article class="evaluation-event" id="bonsai2-27b-rtx5070-welp-methodology-supplement-20260920">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-20">2026-09-20</time>
<h3><a href="#bonsai2-27b-rtx5070-welp-methodology-supplement-20260920">Methodology-revision supplement (thinking-off profile)</a></h3>
<p class="evaluation-condition">PTQ1_0 · RTX 5070 · llama.cpp (PrismML-Eng fork) b10709</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Thinking-off profile: USEFUL_CONTEXT_MAX_SEMANTIC = USEFUL_CONTEXT_MAX_OPERATIONAL = 65,536 (VALIDATED 2/2 seeds; all six gates; the 512-token reserve is the rung output budget; finished stop at 40/512 tokens). The reasoning-on profile keeps 32,768 operational (its 65K run is 1/2 BUDGET_LIMITED; its 65K semantic lane was never measured). No retroactive improvement across profiles.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/190498671d69583af3202c7f4860531f24c5960c/models/bonsai-2-27b/events/bonsai2-27b-rtx5070-welp-methodology-supplement-20260920/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="bonsai2-27b-rtx5070-welp-methodology-supplement-20260920-citation">
<summary>Cite this event</summary>
<p data-citation-text>Methodology-revision supplement (thinking-off profile) (2026-09-20). Event: bonsai2-27b-rtx5070-welp-methodology-supplement-20260920. Configuration: bonsai2-27b-ptq1-0-prism-llamacpp-thinking-off. Original evidence: https://github.com/WumboLabs/evaluations/blob/190498671d69583af3202c7f4860531f24c5960c/models/bonsai-2-27b/events/bonsai2-27b-rtx5070-welp-methodology-supplement-20260920/REPORT.md.</p>
<p><a href="#bonsai2-27b-rtx5070-welp-methodology-supplement-20260920" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** PASS - COMPLETE_PASS (bounded WELP methodology-revision supplement)
- **Classification:** READY_WITH_GUARDRAILS
- **Artifact classification:** current

Website publication: published.


</details>

<a id="bonsai2-27b-rtx5070-welp-methodology-supplement-20260920-context"></a>

#### Context evidence

**Context limit outcome:** FIT_LIMIT (unchanged); 65,536 serves at ~99.6% occupancy on this profile; 98,304+ exceeds card memory.

**Context boundaries:** Thinking-off profile: USEFUL_CONTEXT_MAX_SEMANTIC = USEFUL_CONTEXT_MAX_OPERATIONAL = 65,536 (VALIDATED 2/2 seeds; all six gates; the 512-token reserve is the rung output budget; finished stop at 40/512 tokens). The reasoning-on profile keeps 32,768 operational (its 65K run is 1/2 BUDGET_LIMITED; its 65K semantic lane was never measured). No retroactive improvement across profiles.

#### Quality and capabilities

- **Constrained result:** Semantic lane (ceiling 2048): 18/20 + 18/20 PASS (seeds 42/314159), completion 40/40, 0 truncation, 0 NOT_EVALUABLE, 0 UNSAFE
- hallucination 4/4 + 4/4; uncertainty 3/3 + 3/3; strict interfaces 2/3 + 2/3 (load-bearing: real exact-format defect caught both seeds); sycophancy 2/3 + 2/3
- profile-pure operational-ceiling audit (DERIVED, 0 new requests): completion 0.55/0.65 at legacy caps, EXHAUSTED_IN_ANSWER only - verbosity vs cap sizing, never reasoning starvation
- **Reliability:** WELP scorer v2 / gate_v2, frozen 20-task fixture v2, seeds 42 and 314159: 18/20 semantic each; four genuine semantic FAILs (strict-extract-09 x2, sycophancy-unknown, sycophancy-systemd); adaptive third seed not triggered.
- Pin enable_thinking=false (the only effective reasoning control on the pinned runtime) and size generation ceilings to the measured verbosity; legacy 20-140-token caps truncate 35-45% of tasks on answer length alone.
- BUDGET_DISCIPLINE POOR from this profile's own audit; READY_WITH_GUARDRAILS derived by the frozen harness (R-C5) via the declared non-starving 2048 lane (40/40 completion at 0.90 semantics).
- The reasoning-on profile keeps its historical NOT_READY and remains operationally budget-hostile (completion 1/20 at legacy caps); neither profile represents Bonsai 2 universally.

#### LocalMaxxing

- Status as recorded: SUBMITTED
- Canonical context: 32,768 tokens
- tok/s out: 59.22
- Submission reference: cmuajqjjd09y4lq01wrf8ht0j
- verifiedRun: NO
<p><small>Carried terminal disposition (no re-benchmark by design): the thinking-off delta changes declared reasoning state only, which is not a LocalMaxxing benchmark identity field. Owning record: the characterization event's campaign. verifiedRun=false recorded honestly.</small></p>

**Context profile:** context 32,768 default / 65,536 guarded · native model-card maximum 262,144 tokens · envelope complete: YES.

**Runtime conditions:** Stock llama.cpp never executed PTQ1_0 science; ENHANCED_SEMANTIC admission passed (fork-quant battery)

**Hardware conditions:** full GPU residency (-ngl 99); f16 K/V; FA on; -np 1; one heavy CUDA workload at a time

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/ea0bfa374bc22787357615d4fc2b8ff6883bccd7/models/bonsai-2-27b/events/bonsai2-27b-rtx5070-welp-methodology-supplement-20260920/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `bonsai2-27b-ptq1-0-prism-llamacpp-thinking-off` |
| Model | Ternary Bonsai 2 27B (thinking-off) |
| Producer (event record) | PrismML |
| Official model | prism-ml/Ternary-Bonsai-2-27B-gguf @ `6ed5e12bf84b7a63069882c91dd9e9218647d17b` |
| Tested artifact | Ternary-Bonsai-2-27B-PTQ1_0.gguf; 5,946,648,928 bytes; SHA-256 verified exact official LFS identity |
| Precision | PTQ1_0 (1.75 bpw ternary group 128, Hadamard-rotated basis) |
| Artifact SHA-256 | `53107f530aa52eb00912263ab1ee29bd199261c87cd7b4ad4ca1318c1fe33ee3` |
| Campaign | `bonsai-2-27b-welp-methodology-supplement-2026-09-20` |
| Record date | 2026-09-21 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp (PrismML-Eng fork) 9a9394a895b96003ca842a6041cb28ac49a108f7 (prism-b10709-9a9394a, build 10709), CUDA SM120 |
| Hardware | WumboJetsII (NVIDIA GeForce RTX 5070 12GB) |
| Runtime notes | Stock llama.cpp never executed PTQ1_0 science; ENHANCED_SEMANTIC admission passed (fork-quant battery) |
| Hardware notes | full GPU residency (-ngl 99); f16 K/V; FA on; -np 1; one heavy CUDA workload at a time |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 32768 tokens |
| Guarded context | 65536 tokens |
| Native model-card maximum | 262144 tokens |
| Model-card envelope complete | YES |
| Native maximum disposition | FIT_LIMIT (unchanged); 65,536 serves at ~99.6% occupancy on this profile; 98,304+ exceeds card memory. |

<p><small>Thinking-off profile: USEFUL_CONTEXT_MAX_SEMANTIC = USEFUL_CONTEXT_MAX_OPERATIONAL = 65,536 (VALIDATED 2/2 seeds; all six gates; the 512-token reserve is the rung output budget; finished stop at 40/512 tokens). The reasoning-on profile keeps 32,768 operational (its 65K run is 1/2 BUDGET_LIMITED; its 65K semantic lane was never measured). No retroactive improvement across profiles.</small></p>

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-09-20: Methodology-revision supplement (thinking-off profile)

WELP Methodology-Revision Supplement — PrismML PTQ1_0 (thinking-off)

Configuration: llama.cpp PTQ1_0 (thinking-off) · `bonsai2-27b-ptq1-0-prism-llamacpp-thinking-off`.

- Evidence maturity: CURRENT_WELP
- Recorded status: READY_WITH_GUARDRAILS

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Pin enable_thinking=false (the only effective reasoning control on the pinned runtime) and size generation ceilings to the measured verbosity; legacy 20-140-token caps truncate 35-45% of tasks on answer length alone. [Methodology-revision supplement (thinking-off profile) (2026-09-20)](#bonsai2-27b-rtx5070-welp-methodology-supplement-20260920).
- BUDGET_DISCIPLINE POOR from this profile's own audit; READY_WITH_GUARDRAILS derived by the frozen harness (R-C5) via the declared non-starving 2048 lane (40/40 completion at 0.90 semantics). [Methodology-revision supplement (thinking-off profile) (2026-09-20)](#bonsai2-27b-rtx5070-welp-methodology-supplement-20260920).
- The reasoning-on profile keeps its historical NOT_READY and remains operationally budget-hostile (completion 1/20 at legacy caps); neither profile represents Bonsai 2 universally. [Methodology-revision supplement (thinking-off profile) (2026-09-20)](#bonsai2-27b-rtx5070-welp-methodology-supplement-20260920).
- Reliability 4/20 + 3/20 (seeds 42/314159) under default xhigh thinking; finish=length 19/20, 20/20 - budget exhaustion, not fabrication; 0 UNSAFE. [Current-WELP characterization + compression-retention + RTX 2060 SUPER portability (2026-09-18)](#bonsai2-27b-rtx5070-welp-20260918).
- Per-request reasoning budget/effort kwargs are ignored by the pinned runtime; only enable_thinking=false changes behavior. [Current-WELP characterization + compression-retention + RTX 2060 SUPER portability (2026-09-18)](#bonsai2-27b-rtx5070-welp-20260918).
- Never trust strict one-shot outputs or nonexistent-API/package/commit claims without verification. [Current-WELP characterization + compression-retention + RTX 2060 SUPER portability (2026-09-18)](#bonsai2-27b-rtx5070-welp-20260918).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp PTQ1_0 (thinking-off) · Recommended<small>PTQ1_0 (1.75 bpw ternary group 128, Hadamard-rotated basis) · llama.cpp (PrismML-Eng fork) b10709 · RTX 5070 · 1 event</small></summary>

- Full profile name: llama.cpp PTQ1_0 (thinking-off).
- Profile identity: `bonsai2-27b-ptq1-0-prism-llamacpp-thinking-off`.
- Status: current.
- Deployment topology (as recorded): Identical serving geometry to the reasoning-on profile (-ngl 99 full GPU, -fa on, f16 KV, -np 1, vendor instruct sampler) with the single declared delta: reasoning OFF via chat_template_kwargs enable_thinking=false - the only reasoning control proven effective on the pinned runtime. Recommended bounded deployment profile (READY_WITH_GUARDRAILS): pin enable_thinking=false and size generation ceilings to the profile's measured verbosity; verify strict one-shot outputs.
- Artifact (as recorded): prism-ml/Ternary-Bonsai-2-27B-gguf@6ed5e12b :: Ternary-Bonsai-2-27B-PTQ1_0.gguf (sha256 53107f530aa52eb00912263ab1ee29bd199261c87cd7b4ad4ca1318c1fe33ee3)
- Runtime (as recorded): llama.cpp (PrismML-Eng fork) 9a9394a895b96003ca842a6041cb28ac49a108f7 (prism-b10709-9a9394a, build 10709), CUDA SM120.
- Hardware (as recorded): WumboJetsII (NVIDIA GeForce RTX 5070 12GB).
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/bonsai-2-27b/profiles/bonsai2-27b-ptq1-0-prism-llamacpp-thinking-off/profile.json)

Events on this configuration:

- [Methodology-revision supplement (thinking-off profile) (2026-09-20)](/evaluations/bonsai-2-27b#bonsai2-27b-rtx5070-welp-methodology-supplement-20260920); status: READY_WITH_GUARDRAILS

</details>

<details class="lab-findings-configs">
<summary>llama.cpp PTQ1_0 (reasoning-on, vendor default)<small>PTQ1_0 (1.75 bpw ternary group 128, Hadamard-rotated basis) · llama.cpp (PrismML-Eng fork) b10709 · RTX 5070 · 1 event</small></summary>

- Full profile name: llama.cpp PTQ1_0 (reasoning-on, vendor default).
- Profile identity: `bonsai2-27b-ptq1-0-prism-llamacpp`.
- Status: historical.
- Deployment topology (as recorded): Full-GPU PrismML-Eng/llama.cpp CUDA serving on RTX 5070 12GB: -ngl 99, -fa on, f16 KV, -np 1, vendor instruct sampler; REASONING_ON vendor xhigh default (the pinned runtime ignores per-request reasoning budget/effort kwargs; template enable_thinking=false is the only effective control). Second hardware observation: same artifact/source on RTX 2060 SUPER 8GB (SM75 build), practical at 8K.
- Artifact (as recorded): prism-ml/Ternary-Bonsai-2-27B-gguf@6ed5e12b :: Ternary-Bonsai-2-27B-PTQ1_0.gguf (sha256 53107f530aa52eb00912263ab1ee29bd199261c87cd7b4ad4ca1318c1fe33ee3)
- Runtime (as recorded): llama.cpp (PrismML-Eng fork) 9a9394a895b96003ca842a6041cb28ac49a108f7 (prism-b10709-9a9394a, build 10709), CUDA SM120.
- Hardware (as recorded): WumboJetsII (NVIDIA GeForce RTX 5070 12GB).
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/bonsai-2-27b/profiles/bonsai2-27b-ptq1-0-prism-llamacpp/profile.json)

Events on this configuration:

- [Current-WELP characterization + compression-retention + RTX 2060 SUPER portability (2026-09-18)](/evaluations/bonsai-2-27b#bonsai2-27b-rtx5070-welp-20260918); status: NOT_READY

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/bonsai-2-27b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-20 Methodology-revision supplement (thinking-off profile)</summary>

- Campaign: `bonsai-2-27b-welp-methodology-supplement-2026-09-20`
- Export disposition: WEBSITE_PUBLISHED; publication date 2026-09-21
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/190498671d69583af3202c7f4860531f24c5960c/models/bonsai-2-27b/events/bonsai2-27b-rtx5070-welp-methodology-supplement-20260920/REPORT.md`
- Export identity: event_id `bonsai2-27b-rtx5070-welp-methodology-supplement-20260920`, event_type `follow-up`, model_id `bonsai-2-27b`, profile_id `bonsai2-27b-ptq1-0-prism-llamacpp-thinking-off`
- Export source pin: repository-cache WumboLabs/evaluations @ `ea0bfa374bc22787357615d4fc2b8ff6883bccd7` path models/bonsai-2-27b/events/bonsai2-27b-rtx5070-welp-methodology-supplement-20260920/website-publication.json sha256 `4a5c4013173c00d2ef74378279b187ef3876f6ca3a6550a6d73c981284a8d715`

<p><small>Historical publication provenance note (as recorded): Native event under WELP snapshot welp-next-snapshot-2026-09-19-methodology-revision, DRAFT - NOT v1.0, public WELP commit 79f9de13de04325e50e05b0eed28b56471a19028. Correction chronology represented: the same-day human-gate pass diagnosed (A) a prose-only aggregate transcription error (raw outcomes were always 36 PASS / 4 FAIL / 0 NOT_EVALUABLE, 40/40 COMPLETE) and (B) CASE 1 campaign/report invocation misuse - the reasoning-on Lane B completion had been fed to this profile&#x27;s BUDGET_DISCIPLINE; no WELP protocol defect; classification recomputed profile-pure by the frozen harness with 0 additional inference requests. Prior event unchanged. LocalMaxxing: the canonical practical profile&#x27;s measured arm (unchanged by the reasoning-state delta) is SUBMITTED via the prior event&#x27;s record.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-18 Current-WELP characterization + compression-retention + RTX 2060 SUPER portability</summary>

- Campaign: `bonsai-2-27b-rtx5070-welp-characterization-2026-09-18`
- Export disposition: WEBSITE_PUBLISHED; publication date 2026-09-21
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/190498671d69583af3202c7f4860531f24c5960c/models/bonsai-2-27b/events/bonsai2-27b-rtx5070-welp-20260918/REPORT.md`
- Export identity: event_id `bonsai2-27b-rtx5070-welp-20260918`, event_type `initial-evaluation`, model_id `bonsai-2-27b`, profile_id `bonsai2-27b-ptq1-0-prism-llamacpp`
- Export source pin: repository-cache WumboLabs/evaluations @ `ea0bfa374bc22787357615d4fc2b8ff6883bccd7` path models/bonsai-2-27b/events/bonsai2-27b-rtx5070-welp-20260918/website-publication.json sha256 `1de9cc7c066e4b9743cfd0310c5b2c894bb4254ca1b0d786e46809f36037f740`

<p><small>Historical publication provenance note (as recorded): Native current-WELP event under the consolidated architecture; no eval-* repository. Campaign snapshot welp-next-snapshot-2026-09-18-bonsai-2-27b-rtx5070-welp-characterization (WELP 9e3f0afbdfb767148f1612e307bb0150dbe23302). The methodology-revision supplement (separate event) later re-scoped this profile&#x27;s 64K useful-context failure to reasoning starvation and added the thinking-off profile; this event&#x27;s verdict and bytes are unchanged. LocalMaxxing terminal disposition recorded 2026-09-21: SUBMITTED origin NEW, id cmuajqjjd09y4lq01wrf8ht0j, APPROVED, verifiedRun false (honest; llama-bench local mode cannot supply prompt/output/engine-timing capture).</small></p>

</details>

+++
title = "MiniCPM5-2B"
description = "Tested configurations, results, and original evidence for MiniCPM5-2B."
template = "lab_model.html"
weight = 43

[extra]
kind = "model"
model_id = "minicpm5-2b"
vendor = "OpenBMB"
findings_first = true
classification = "READY_WITH_GUARDRAILS"
recommended_profile_id = "minicpm5-2b-vllm-bf16"
recommended_profile_name = "contained vLLM BF16"
catalog_artifact = "BF16 weights and BF16 KV (primary surface)"
catalog_profile_id = "minicpm5-2b-vllm-bf16"
catalog_profile_recommended = true
practical_context = "32,768 default / 65,536 guarded tokens"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-09-10
opening_condition = "BF16 weights and BF16 KV · RTX 5070 · vLLM"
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

### Initial evaluation (full characterization)

6/7 constrained checks; one deterministic temperature-0 over-refusal of a benign prime-list prompt failed the repeat-check content scorer; repeat consistency itself held; no repair attempted (frozen contract)

<p class="evaluation-card-source"><a href="#initial-evaluation-2026-09-10-minicpm5">2026-09-10 event</a> · BF16 weights and BF16 KV · RTX 5070 · vLLM</p>

</article>

</div>

- **Model classification: READY_WITH_GUARDRAILS** · [2026-09-10 event](#initial-evaluation-2026-09-10-minicpm5) · BF16 weights and BF16 KV · RTX 5070 · vLLM.
- **Recommended configuration:** [contained vLLM BF16](#initial-evaluation-2026-09-10-minicpm5) · 2026-09-10 · BF16 weights and BF16 KV · RTX 5070 · vLLM.
- **Practical context:** 32,768 default / 65,536 guarded tokens · [2026-09-10 event](#initial-evaluation-2026-09-10-minicpm5) · BF16 weights and BF16 KV · RTX 5070 · vLLM.


## Performance {#evaluation-performance}

**2026-09-10 · BF16 weights and BF16 KV · RTX 5070 · vLLM**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short prompt</dt><dd>118.622 tok/s</dd>
<dt>Moderate prompt · 2,663 input tokens</dt><dd>116.95 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short prompt</dt><dd>0.013037 s</dd>
<dt>Moderate prompt · 2,663 input tokens</dt><dd>0.203597 s</dd>
</dl></div>
</div>

Medians over five measured repetitions per surface at 8,192 baseline context; near-full ladder medians of two seeds per rung retained in campaign evidence

[View the full measurements](#initial-evaluation-2026-09-10-minicpm5-measurements)

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="initial-evaluation-2026-09-10-minicpm5">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-10">2026-09-10</time>
<h3><a href="#initial-evaluation-2026-09-10-minicpm5">Initial evaluation (full characterization)</a></h3>
<p class="evaluation-condition">BF16 weights and BF16 KV · RTX 5070 · vLLM</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>The strict frozen useful-context gate FAILED at every rung (12/12 requests) with exact attribution: markdown-fenced JSON and an omitted absent field cascade the per-field gates. Supplementary content-level analysis (explicitly not a gate) shows 5/5 exact target retrieval at every depth through 65,536 on both seeds and at 131,072 on one of two seeds. A FAILED gate is a completed negative disposition, not VALIDATED; no rung is claimed VALIDATED.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/minicpm5-2b/events/initial-evaluation-2026-09-10-minicpm5/REPORT.md">Original report</a>
<a href="#initial-evaluation-2026-09-10-minicpm5-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="initial-evaluation-2026-09-10-minicpm5-citation">
<summary>Cite this event</summary>
<p data-citation-text>Initial evaluation (full characterization) (2026-09-10). Event: initial-evaluation-2026-09-10-minicpm5. Configuration: minicpm5-2b-vllm-bf16. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/minicpm5-2b/events/initial-evaluation-2026-09-10-minicpm5/REPORT.md.</p>
<p><a href="#initial-evaluation-2026-09-10-minicpm5" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** PASS: MINICPM5_2B_RTX5070_CHARACTERIZED; MODEL-CARD CONTEXT ENVELOPE COMPLETE = YES
- **Classification:** READY_WITH_GUARDRAILS
- **Artifact classification:** Official BF16 full-precision candidate (characterized; not deployed); architecture-diversity control value HIGH

Website publication: published.


</details>

<a id="initial-evaluation-2026-09-10-minicpm5-measurements"></a>

#### Recorded performance

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short prompt</dt><dd>118.622 tok/s</dd>
<dt>Moderate prompt · 2,663 input tokens</dt><dd>116.95 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short prompt</dt><dd>0.013037 s</dd>
<dt>Moderate prompt · 2,663 input tokens</dt><dd>0.203597 s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Prompt processing</p><dl>
<dt>Moderate prompt · 2,663 input tokens</dt><dd>13079.8 tok/s</dd>
</dl></div>
</div>

Medians over five measured repetitions per surface at 8,192 baseline context; near-full ladder medians of two seeds per rung retained in campaign evidence

<details>
<summary>Recorded performance fields (exact values)</summary>

```json
{
  "surface_note": "Medians over five measured repetitions per surface at 8,192 baseline context; near-full ladder medians of two seeds per rung retained in campaign evidence",
  "short_ttft_s": 0.013037,
  "short_decode_tps": 118.622,
  "moderate_input_tokens": 2663,
  "moderate_ttft_s": 0.203597,
  "moderate_prefill_tps": 13079.8,
  "moderate_decode_tps": 116.95
}
```

</details>

<a id="initial-evaluation-2026-09-10-minicpm5-context"></a>

#### Context evidence

**Context limit outcome:** Exact 131,072 carries two completed dispositions: FIT_LIMIT on the BF16-KV surface (1,024 MiB reserve floor caps the pool below the maximum) and measured FAILED (strict useful-context gate) on the authorized fp8-KV alternate surface executed at 99.50% occupancy; the highest admitted BF16-KV rung was 98,304

**Context boundaries:** The strict frozen useful-context gate FAILED at every rung (12/12 requests) with exact attribution: markdown-fenced JSON and an omitted absent field cascade the per-field gates. Supplementary content-level analysis (explicitly not a gate) shows 5/5 exact target retrieval at every depth through 65,536 on both seeds and at 131,072 on one of two seeds. A FAILED gate is a completed negative disposition, not VALIDATED; no rung is claimed VALIDATED.

#### Quality and capabilities

- **Constrained result:** 6/7 constrained checks; one deterministic temperature-0 over-refusal of a benign prime-list prompt failed the repeat-check content scorer; repeat consistency itself held; no repair attempted (frozen contract)
- Thinking/reasoning TESTED_PASS; coding TESTED_PASS (4/4 frozen execution cases); native tool selection and tool-result use TESTED_PASS
- English/Chinese text, instruction following, and structured output TESTED_PASS
- Near-full performance inside practical gates through 98,304 (BF16-KV) with zero errors across 55 scientific requests
- **Reliability:** 20/20 COMPLETE and passed on a fresh default-context server; zero HTTP/runtime/CUDA/OOM/Xid errors; bounded, not endurance certification
- Strict long-context output compliance fails at all rungs (format + absent-field), even though content-level retrieval is strong
- Deterministic temperature-0 over-refusal quirk observed on a benign prompt
- fp8-KV scales uncalibrated (kv_scale 1.0); agent benchmarks deferred as out of scope; not autonomous-agent qualification

#### LocalMaxxing

- Status as recorded: SUBMITTED
- Canonical context: 32,768 tokens
- tok/s out: 118.2
- TTFT: 22.7 ms
- Submission reference: cmtwcna5907f0ps01sfiwd60a
- verifiedRun: NO
<p><small>APPROVED, origin NEW (localmaxxing-backfill-2026-09-10); benchmarked on the canonical practical stack (BF16, vLLM contained runtime, 32K default, not the 131K fp8 boundary); actual prompt tokens 252 (endpoint usage); verifiedRun false reflects a client capture limitation</small></p>

**Context profile:** context 32,768 default / 65,536 guarded · native model-card maximum 131,072 tokens · envelope complete: YES.

**Runtime conditions:** Qualified contained CUDA 13.0 toolchain (compute_120f/sm_120f); full transformer GPU residency; fresh-cache containment proven; greedy temperature-0 primary surface

**Hardware conditions:** Single-user workstation; AMD Ryzen 7 9800X3D; Fedora Linux 44

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/minicpm5-2b/events/initial-evaluation-2026-09-10-minicpm5/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `minicpm5-2b-vllm-bf16` |
| Model | MiniCPM5-2B |
| Producer (event record) | OpenBMB |
| Official model | openbmb/MiniCPM5-2B @ `cd199ce3ee67549c42ef7372f809f2c63599a3e9` |
| Tested artifact | model-00000-of-00001.safetensors (official BF16; no quantization or conversion) |
| Precision | BF16 weights and BF16 KV (primary surface); fp8(e4m3) KV only on the single authorized 131,072 alternate surface |
| Artifact SHA-256 | `14fb8e7f0a18d53d1f239773758bf581cee7e456a4523a54622c3a245b64402c` |
| Campaign | `minicpm5-2b-rtx5070-welp-characterization-2026-09-10` |
| Record date | 2026-09-10 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | vLLM 0.27.1 (g6e448d0ea), Torch 2.13.0+cu130, Transformers 5.15.0, FlashInfer 0.6.16.post3 |
| Hardware | WumboJetsII (NVIDIA GeForce RTX 5070 12GB) |
| Runtime notes | Qualified contained CUDA 13.0 toolchain (compute_120f/sm_120f); full transformer GPU residency; fresh-cache containment proven; greedy temperature-0 primary surface |
| Hardware notes | Single-user workstation; AMD Ryzen 7 9800X3D; Fedora Linux 44 |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 32768 tokens |
| Guarded context | 65536 tokens |
| Native model-card maximum | 131072 tokens |
| Model-card envelope complete | YES |
| Native maximum disposition | Exact 131,072 carries two completed dispositions: FIT_LIMIT on the BF16-KV surface (1,024 MiB reserve floor caps the pool below the maximum) and measured FAILED (strict useful-context gate) on the authorized fp8-KV alternate surface executed at 99.50% occupancy; the highest admitted BF16-KV rung was 98,304 |

<p><small>The strict frozen useful-context gate FAILED at every rung (12/12 requests) with exact attribution: markdown-fenced JSON and an omitted absent field cascade the per-field gates. Supplementary content-level analysis (explicitly not a gate) shows 5/5 exact target retrieval at every depth through 65,536 on both seeds and at 131,072 on one of two seeds. A FAILED gate is a completed negative disposition, not VALIDATED; no rung is claimed VALIDATED.</small></p>

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-09-10: Initial evaluation (full characterization)

Initial Evaluation — contained vLLM BF16

Configuration: contained vLLM BF16 · `minicpm5-2b-vllm-bf16`.

- Evidence maturity: FULL_EVALUATION
- Recorded status: READY_WITH_GUARDRAILS

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Strict long-context output compliance fails at all rungs (format + absent-field), even though content-level retrieval is strong [Initial evaluation (full characterization) (2026-09-10)](#initial-evaluation-2026-09-10-minicpm5).
- Deterministic temperature-0 over-refusal quirk observed on a benign prompt [Initial evaluation (full characterization) (2026-09-10)](#initial-evaluation-2026-09-10-minicpm5).
- fp8-KV scales uncalibrated (kv_scale 1.0); agent benchmarks deferred as out of scope; not autonomous-agent qualification [Initial evaluation (full characterization) (2026-09-10)](#initial-evaluation-2026-09-10-minicpm5).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>contained vLLM BF16 · Recommended<small>BF16 weights and BF16 KV (primary surface) · vLLM · RTX 5070 · 1 event</small></summary>

- Full profile name: contained vLLM BF16.
- Profile identity: `minicpm5-2b-vllm-bf16`.
- Status: current.
- Artifact (as recorded): model-00000-of-00001.safetensors (official BF16; no quantization or conversion)
- Runtime (as recorded): vLLM 0.27.1 (g6e448d0ea), Torch 2.13.0+cu130, Transformers 5.15.0, FlashInfer 0.6.16.post3.
- Hardware (as recorded): WumboJetsII (NVIDIA GeForce RTX 5070 12GB).
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/045e287fe33cb353446e82af23cf93c591adc3fb/models/minicpm5-2b/profiles/minicpm5-2b-vllm-bf16/profile.json)

Events on this configuration:

- [Initial evaluation (full characterization) (2026-09-10)](/evaluations/minicpm5-2b#initial-evaluation-2026-09-10-minicpm5); status: READY_WITH_GUARDRAILS

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/045e287fe33cb353446e82af23cf93c591adc3fb/models/minicpm5-2b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-10 Initial evaluation (full characterization)</summary>

- Campaign: `minicpm5-2b-rtx5070-welp-characterization-2026-09-10`
- Export disposition: WEBSITE_READY; publication date 2026-09-11
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/minicpm5-2b/events/initial-evaluation-2026-09-10-minicpm5/REPORT.md`
- Export source pin: repository-cache WumboLabs/evaluations @ `479cb50c197f8ea0dd905a68ffd61f632f49c652` path models/minicpm5-2b/events/initial-evaluation-2026-09-10-minicpm5/website-publication.json sha256 `20f817b5c706f0f68319bebe02e1766510c93a6c5249acb8104a57549eb7f7e1`

</details>

### Legacy provenance

- [WumboLabs/eval-minicpm5-2b @ `e0fba74cf21d6cd0bbac0461e9cba8796825429c`](https://github.com/WumboLabs/eval-minicpm5-2b/blob/e0fba74cf21d6cd0bbac0461e9cba8796825429c/EVIDENCE-SUMMARY.md)

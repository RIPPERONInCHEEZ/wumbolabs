+++
title = "Gemma 4 E4B"
description = "Tested configurations, results, and original evidence for Gemma 4 E4B."
template = "lab_model.html"
weight = 50

[extra]
kind = "model"
model_id = "gemma4-e4b"
vendor = "Google"
findings_first = true
classification = "READY_WITH_GUARDRAILS / CLOSED_WELP_CROSS_FAMILY_CONTROL"
recommended_profile_id = "gemma4-e4b-llamacpp-qat-q4-0"
recommended_profile_name = "llama.cpp official QAT Q4_0"
catalog_artifact = "QAT Q4_0 weights, F16 KV cache"
catalog_profile_id = "gemma4-e4b-llamacpp-qat-q4-0"
catalog_profile_recommended = true
practical_context = "32,768 default / 131,072 guarded tokens"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-09-10
opening_condition = "QAT Q4_0 weights, F16 KV cache · RTX 5070 · llama.cpp b10449"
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

3/7 strict gates (markdown-fenced JSON plus a real absent-field grounding defect); content-level supplement: 3/3 needle facts exact, decoy absent, checksum correct

<p class="evaluation-card-source"><a href="#initial-evaluation-2026-09-10-gemma4">2026-09-10 event</a> · QAT Q4_0 weights, F16 KV cache · RTX 5070 · llama.cpp b10449</p>

</article>

</div>

- **Model classification: READY_WITH_GUARDRAILS / CLOSED_WELP_CROSS_FAMILY_CONTROL** · [2026-09-10 event](#initial-evaluation-2026-09-10-gemma4) · QAT Q4_0 weights, F16 KV cache · RTX 5070 · llama.cpp b10449.
- **Recommended configuration:** [llama.cpp official QAT Q4_0](#initial-evaluation-2026-09-10-gemma4) · 2026-09-10 · QAT Q4_0 weights, F16 KV cache · RTX 5070 · llama.cpp b10449.
- **Practical context:** 32,768 default / 131,072 guarded tokens · [2026-09-10 event](#initial-evaluation-2026-09-10-gemma4) · QAT Q4_0 weights, F16 KV cache · RTX 5070 · llama.cpp b10449.


## Performance {#evaluation-performance}

**2026-09-10 · QAT Q4_0 weights, F16 KV cache · RTX 5070 · llama.cpp b10449**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short prompt</dt><dd>150.4 tok/s</dd>
<dt>Moderate prompt · 2,785 input tokens</dt><dd>145.7 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short prompt</dt><dd>0.0225 s</dd>
<dt>Moderate prompt · 2,785 input tokens</dt><dd>0.504 s</dd>
</dl></div>
</div>

Medians over five measured repetitions per surface; near-full ladder values are medians of two seeds per rung

[View the full measurements](#initial-evaluation-2026-09-10-gemma4-measurements)

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="initial-evaluation-2026-09-10-gemma4">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-10">2026-09-10</time>
<h3><a href="#initial-evaluation-2026-09-10-gemma4">Initial evaluation (full characterization)</a></h3>
<p class="evaluation-condition">QAT Q4_0 weights, F16 KV cache · RTX 5070 · llama.cpp b10449</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>The strict aggregate gate failed at every rung. Content retrieval passed at every rung (decoy resistance 10/10), while strict output/instruction compliance is the failure surface (absent-field fills a present value instead of NOT_SPECIFIED; JSON tail truncation from 16K upward). No official context extensions exist for E4B (source-backed absence).</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/gemma4-e4b/events/initial-evaluation-2026-09-10-gemma4/REPORT.md">Original report</a>
<a href="#initial-evaluation-2026-09-10-gemma4-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="initial-evaluation-2026-09-10-gemma4-citation">
<summary>Cite this event</summary>
<p data-citation-text>Initial evaluation (full characterization) (2026-09-10). Event: initial-evaluation-2026-09-10-gemma4. Configuration: gemma4-e4b-llamacpp-qat-q4-0. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/gemma4-e4b/events/initial-evaluation-2026-09-10-gemma4/REPORT.md.</p>
<p><a href="#initial-evaluation-2026-09-10-gemma4" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** PASS: GEMMA4_E4B_EVIDENCE_COMPLETION_COMPLETE
- **Classification:** READY_WITH_GUARDRAILS
- **Artifact classification:** Official Google QAT Q4_0 + official mmproj; the only official precision that hosts the full card range with reserve on this GPU; community Q4_K_M pair retained as evidence only (provenance unknown)

Website publication: published.


</details>

<a id="initial-evaluation-2026-09-10-gemma4-measurements"></a>

#### Recorded performance

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short prompt</dt><dd>150.4 tok/s</dd>
<dt>Moderate prompt · 2,785 input tokens</dt><dd>145.7 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short prompt</dt><dd>0.0225 s</dd>
<dt>Moderate prompt · 2,785 input tokens</dt><dd>0.504 s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Prompt processing</p><dl>
<dt>Moderate prompt · 2,785 input tokens</dt><dd>7217 tok/s</dd>
</dl></div>
</div>

Medians over five measured repetitions per surface; near-full ladder values are medians of two seeds per rung

<details>
<summary>Recorded performance fields (exact values)</summary>

```json
{
  "surface_note": "Medians over five measured repetitions per surface; near-full ladder values are medians of two seeds per rung",
  "short_ttft_s": 0.0225,
  "short_decode_tps": 150.4,
  "moderate_input_tokens": 2785,
  "moderate_ttft_s": 0.504,
  "moderate_prefill_tps": 7217,
  "moderate_decode_tps": 145.7
}
```

</details>

<a id="initial-evaluation-2026-09-10-gemma4-context"></a>

#### Context evidence

**Context limit outcome:** Exact native 131,072: measured FAILED on the strict aggregate useful-context gate while near-full performance itself was valid (both seeds 99.50% occupancy, TTFT ~38 s, decode ~79 tok/s, zero errors) and five-needle target retrieval stayed perfect (10/10 across ALL rungs including the exact maximum)

**Context boundaries:** The strict aggregate gate failed at every rung. Content retrieval passed at every rung (decoy resistance 10/10), while strict output/instruction compliance is the failure surface (absent-field fills a present value instead of NOT_SPECIFIED; JSON tail truncation from 16K upward). No official context extensions exist for E4B (source-backed absence).

#### Quality and capabilities

- **Constrained result:** 3/7 strict gates (markdown-fenced JSON plus a real absent-field grounding defect); content-level supplement: 3/3 needle facts exact, decoy absent, checksum correct
- Multimodal on 12 GB: vision TESTED_PASS, multi-image TESTED_PASS, audio ASR TESTED_PASS, audio AST TESTED_PASS, bounded three-frame video TESTED_PASS
- Reasoning (thinking mode), coding (4/4 execution cases), function calling, and bounded tool-result use TESTED_PASS
- Perfect five-needle retrieval through the exact 131,072 maximum; 80 valid scientific requests across 9 supervised arms with zero CUDA/OOM/Xid
- **Reliability:** Canonical 32K profile: 20/20 runtime completion with zero errors; behavioral exactness 14/20; all six failures are the known dossier strict-format/absent defect, bit-stable across arms; bounded, not soak/endurance
- Strict-format fragility: fenced JSON when markdown is not explicitly forbidden; schema-tail truncation from 16K upward; absent-field (negative-space) answers unreliable at temperature 0
- OCR/document understanding TESTED_LIMITED (one document ID digit dropped at temperature 0; broader OCR types untested)
- Video evidence bounded to frame-sequence probes (full <=60 s @1fps producer envelope not established); MTP/speculative deferred (distinct serving surface)

#### LocalMaxxing

- Status as recorded: SUBMITTED
- Canonical context: 32,768 tokens
- tok/s out: 152.7
- TTFT: 59.74 ms
- Submission reference: cmtwgcs7c097sps01sdq9ihbu
- verifiedRun: null (not claimed)
<p><small>SUBMITTED once, origin NEW, service APPROVED (in-campaign, 2026-09-11); verifiedRun null; the service returned no verification state and the client could not transmit verification fields; recorded honestly, not claimed as verified; actual prompt tokens 77 (endpoint usage); tokSPrefill 1,322.5</small></p>

**Context profile:** context 32,768 default / 131,072 guarded · native model-card maximum 131,072 tokens · envelope complete: YES.

**Runtime conditions:** All 42 layers + PLE tables + vision/audio encoders GPU-resident; official mmproj loaded for multimodal arms; greedy temperature-0 primary surface

**Hardware conditions:** Single-user workstation; AMD Ryzen 7 9800X3D; Fedora Linux 44

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/gemma4-e4b/events/initial-evaluation-2026-09-10-gemma4/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `gemma4-e4b-llamacpp-qat-q4-0` |
| Model | Gemma 4 E4B |
| Producer (event record) | Google |
| Official model | google/gemma-4-E4B-it @ `ee0ef6023621cff504d758262d4e04895a5af4a2` |
| Tested artifact | gemma-4-E4B_q4_0-it.gguf + official gemma-4-E4B-it-mmproj.gguf (Google official QAT release) |
| Precision | QAT Q4_0 weights, F16 KV cache |
| Artifact hash evidence | 676c3507 (weights; matches pinned upstream LFS) / 7498a37c (mmproj; matches pinned upstream LFS) |
| Campaign | `gemma4-e4b-rtx5070-welp-characterization-2026-09-10` |
| Record date | 2026-09-10 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp 0.1.0-dev build b10449, commit 0d9ceae1e38291035605613ab41a8f5e693d6fcd (campaign-local CUDA 13.3 build, SM120) |
| Hardware | WumboJetsII (NVIDIA GeForce RTX 5070 12GB) |
| Runtime notes | All 42 layers + PLE tables + vision/audio encoders GPU-resident; official mmproj loaded for multimodal arms; greedy temperature-0 primary surface |
| Hardware notes | Single-user workstation; AMD Ryzen 7 9800X3D; Fedora Linux 44 |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 32768 tokens |
| Guarded context | 131072 tokens |
| Native model-card maximum | 131072 tokens |
| Model-card envelope complete | YES |
| Native maximum disposition | Exact native 131,072: measured FAILED on the strict aggregate useful-context gate while near-full performance itself was valid (both seeds 99.50% occupancy, TTFT ~38 s, decode ~79 tok/s, zero errors) and five-needle target retrieval stayed perfect (10/10 across ALL rungs including the exact maximum) |

<p><small>The strict aggregate gate failed at every rung. Content retrieval passed at every rung (decoy resistance 10/10), while strict output/instruction compliance is the failure surface (absent-field fills a present value instead of NOT_SPECIFIED; JSON tail truncation from 16K upward). No official context extensions exist for E4B (source-backed absence).</small></p>

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-09-10: Initial evaluation (full characterization)

Initial Evaluation — official QAT Q4_0

Configuration: llama.cpp official QAT Q4_0 · `gemma4-e4b-llamacpp-qat-q4-0`.

- Evidence maturity: FULL_EVALUATION
- Recorded status: READY_WITH_GUARDRAILS / CLOSED_WELP_CROSS_FAMILY_CONTROL

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Strict-format fragility: fenced JSON when markdown is not explicitly forbidden; schema-tail truncation from 16K upward; absent-field (negative-space) answers unreliable at temperature 0 [Initial evaluation (full characterization) (2026-09-10)](#initial-evaluation-2026-09-10-gemma4).
- OCR/document understanding TESTED_LIMITED (one document ID digit dropped at temperature 0; broader OCR types untested) [Initial evaluation (full characterization) (2026-09-10)](#initial-evaluation-2026-09-10-gemma4).
- Video evidence bounded to frame-sequence probes (full <=60 s @1fps producer envelope not established); MTP/speculative deferred (distinct serving surface) [Initial evaluation (full characterization) (2026-09-10)](#initial-evaluation-2026-09-10-gemma4).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp official QAT Q4_0 · Recommended<small>QAT Q4_0 weights, F16 KV cache · llama.cpp b10449 · RTX 5070 · 1 event</small></summary>

- Full profile name: llama.cpp official QAT Q4_0.
- Profile identity: `gemma4-e4b-llamacpp-qat-q4-0`.
- Status: current.
- Artifact (as recorded): gemma-4-E4B_q4_0-it.gguf + official gemma-4-E4B-it-mmproj.gguf (Google official QAT release)
- Runtime (as recorded): llama.cpp 0.1.0-dev build b10449, commit 0d9ceae1e38291035605613ab41a8f5e693d6fcd (campaign-local CUDA 13.3 build, SM120).
- Hardware (as recorded): WumboJetsII (NVIDIA GeForce RTX 5070 12GB).
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/gemma4-e4b/profiles/gemma4-e4b-llamacpp-qat-q4-0/profile.json)

Events on this configuration:

- [Initial evaluation (full characterization) (2026-09-10)](/evaluations/gemma4-e4b#initial-evaluation-2026-09-10-gemma4); status: READY_WITH_GUARDRAILS / CLOSED_WELP_CROSS_FAMILY_CONTROL

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/gemma4-e4b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-10 Initial evaluation (full characterization)</summary>

- Campaign: `gemma4-e4b-rtx5070-welp-characterization-2026-09-10`
- Export disposition: WEBSITE_READY; publication date 2026-09-11
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/gemma4-e4b/events/initial-evaluation-2026-09-10-gemma4/REPORT.md`
- Export source pin: repository-cache WumboLabs/evaluations @ `479cb50c197f8ea0dd905a68ffd61f632f49c652` path models/gemma4-e4b/events/initial-evaluation-2026-09-10-gemma4/website-publication.json sha256 `45aca9eb0ff421280e04e6137cdcdc8571e40754a89c5f4e705b410ab7a052bb`

</details>

### Legacy provenance

- [WumboLabs/eval-gemma4-e4b @ `980b54ac5a0bb26534929149d6f6f3d041e65e56`](https://github.com/WumboLabs/eval-gemma4-e4b/blob/980b54ac5a0bb26534929149d6f6f3d041e65e56/EVIDENCE-SUMMARY.md)

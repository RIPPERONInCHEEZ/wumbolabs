+++
title = "Qwen3.5-4B"
description = "Tested configurations, results, and original evidence for Qwen3.5-4B."
template = "lab_model.html"
weight = 49

[extra]
kind = "model"
model_id = "qwen35-4b"
vendor = "Alibaba (Qwen team)"
findings_first = true
recommended_profile_id = "qwen35-4b-llamacpp-bf16"
recommended_profile_name = "llama.cpp BF16 GGUF"
catalog_artifact = "BF16 weights"
catalog_profile_id = "qwen35-4b-llamacpp-bf16"
catalog_profile_recommended = true
practical_context = "32,768 default / 65,536 guarded tokens"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-09-11
opening_condition = "BF16 weights; f16 KV · RTX 5070 · llama.cpp b10449 · Non-thinking (recorded)"
+++

<nav class="evaluation-jumps" aria-label="On this evaluation page">
<a href="#current-state">Overview</a>
<a href="#evaluation-performance">Performance</a>
<a href="#evaluation-context">Context</a>
<a href="#tested-profiles">Configurations</a>
<a href="#limitations">Limitations</a>
<a href="#testing-history">Event history</a>
<a href="#canonical-evidence">Evidence</a>
</nav>

<a id="current-state"></a><a id="findings"></a>

## Overview {#at-a-glance}

Findings apply to the named deployment and evidence date.

- **Recommended configuration:** [llama.cpp BF16 GGUF](#context-envelope-completion-2026-09-11-qwen35-4b) · 2026-09-11 · BF16 weights; f16 KV · RTX 5070 · llama.cpp b10449 · Non-thinking (recorded).
- **Practical context:** 32,768 default / 65,536 guarded tokens · [2026-09-11 event](#context-envelope-completion-2026-09-11-qwen35-4b) · BF16 weights; f16 KV · RTX 5070 · llama.cpp b10449 · Non-thinking (recorded).


## Performance {#evaluation-performance}

**2026-09-11 · BF16 weights; f16 KV · RTX 5070 · llama.cpp b10449 · Non-thinking (recorded)**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short prompt</dt><dd>67.91 tok/s</dd>
<dt>Moderate prompt · 3,642 input tokens</dt><dd>67.29 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short prompt</dt><dd>0.040569 s</dd>
<dt>Moderate prompt · 3,642 input tokens</dt><dd>0.691319 s</dd>
</dl></div>
</div>

Near-full context fixture medians per seed pair; client/transport proxies with native timings retained in campaign evidence; short/moderate surfaces inherited unchanged from the baseline campaign (67.9 tok/s short decode, 0.69 s moderate TTFT)

[View the full measurements](#context-envelope-completion-2026-09-11-qwen35-4b-measurements)

## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context admission

**65,536 tokens** · highest measured/admitted rung · primary f16.

Near-full-occupancy instruction retention defect: auxiliary JSON fields (synthesis/absent/checksum) dropped at both rungs, both seeds; do not place binding output instructions at extreme occupancy

<p class="evaluation-card-source"><a href="#context-envelope-completion-2026-09-11-qwen35-4b-context">2026-09-11 event</a> · BF16 weights; f16 KV · RTX 5070 · llama.cpp b10449 · Non-thinking (recorded)</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="context-envelope-completion-2026-09-11-qwen35-4b">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-11">2026-09-11</time>
<h3><a href="#context-envelope-completion-2026-09-11-qwen35-4b">Context envelope completion</a></h3>
<p class="evaluation-condition">BF16 weights; f16 KV · RTX 5070 · llama.cpp b10449 · Non-thinking (recorded)</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Near-full-occupancy instruction retention defect: auxiliary JSON fields (synthesis/absent/checksum) dropped at both rungs, both seeds; do not place binding output instructions at extreme occupancy</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen35-4b/events/context-envelope-completion-2026-09-11-qwen35-4b/REPORT.md">Original report</a>
<a href="#context-envelope-completion-2026-09-11-qwen35-4b-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="context-envelope-completion-2026-09-11-qwen35-4b-citation">
<summary>Cite this event</summary>
<p data-citation-text>Context envelope completion (2026-09-11). Event: context-envelope-completion-2026-09-11-qwen35-4b. Configuration: qwen35-4b-llamacpp-bf16. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen35-4b/events/context-envelope-completion-2026-09-11-qwen35-4b/REPORT.md.</p>
<p><a href="#context-envelope-completion-2026-09-11-qwen35-4b" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** PASS: QWEN35_4B_CONTEXT_ENVELOPE_COMPLETED
- **Classification:** READY_WITH_GUARDRAILS (unchanged; new occupancy-dependent instruction-retention guardrail added)
- **Artifact classification:** Comfortable-fit high-precision BF16 text control

Website publication: published.


</details>

<a id="context-envelope-completion-2026-09-11-qwen35-4b-measurements"></a>

#### Recorded performance

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short prompt</dt><dd>67.91 tok/s</dd>
<dt>Moderate prompt · 3,642 input tokens</dt><dd>67.29 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short prompt</dt><dd>0.040569 s</dd>
<dt>Moderate prompt · 3,642 input tokens</dt><dd>0.691319 s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Prompt processing</p><dl>
<dt>Moderate prompt · 3,642 input tokens</dt><dd>5268.19 tok/s</dd>
</dl></div>
</div>

<details>
<summary>Recorded performance fields (exact values)</summary>

```json
{
  "surface_note": "Near-full context fixture medians per seed pair; client/transport proxies with native timings retained in campaign evidence; short/moderate surfaces inherited unchanged from the baseline campaign (67.9 tok/s short decode, 0.69 s moderate TTFT)",
  "short_ttft_s": 0.040569,
  "short_decode_tps": 67.91,
  "moderate_input_tokens": 3642,
  "moderate_ttft_s": 0.691319,
  "moderate_prefill_tps": 5268.19,
  "moderate_decode_tps": 67.29,
  "occupied_32k_ttft_s": 6.665,
  "occupied_32k_decode_tps": 60.36,
  "occupied_64k_ttft_s": 15.224,
  "occupied_64k_decode_tps": 54.27
}
```

</details>

<a id="context-envelope-completion-2026-09-11-qwen35-4b-context"></a>

#### Context evidence

<div class="evaluation-context-values">
<div><span>Highest measured/admitted rung · primary f16</span><strong>65,536 tokens</strong><small>Admission is not itself a useful-context pass.</small></div>
</div>

**Useful-context finding:** At 99.4-99.5% near-full occupancy both rechecked rungs retrieve all five planted values exactly at 2/25/50/75/95% depths (max placement error 0.092 pp) and resist the decoy, while deterministically dropping the auxiliary synthesis/absent/checksum output instructions; strict useful-context gate FAILED at both rungs, both seeds

**Measured boundary and untested limits:** highest measured/admitted near-full primary rung; 98,304 projected below the frozen 1,024 MiB operational floor and therefore not launched; exact physical ceiling between the two values not bracketed

<p class="lab-chart-note">Near-full context fixture medians per seed pair; client/transport proxies with native timings retained in campaign evidence; short/moderate surfaces inherited unchanged from the baseline campaign (67.9 tok/s short decode, 0.69 s moderate TTFT)</p>

<p class="lab-chart-note">Occupied-context workloads. The horizontal labels are recorded workload rungs, not exact input sizes. Admission and generation do not establish useful context.</p>
<div class="lab-chart-grid lab-context-charts">
<figure class="lab-chart lab-context-chart">
<figcaption><strong>Generation throughput</strong><span>tok/s · recorded workload timing</span><span class="lab-chart-source">2026-09-11 · RTX 5070</span></figcaption>
<div class="lab-context-plot">
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
<ul>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:75.450000000000%"><span>60.36 tok/s</span></span></span><strong>32K</strong></li>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:67.837500000000%"><span>54.27 tok/s</span></span></span><strong>64K</strong></li>
</ul></div>
</figure>
<figure class="lab-chart lab-context-chart">
<figcaption><strong>Time to first token</strong><span>s · recorded workload timing</span><span class="lab-chart-source">2026-09-11 · RTX 5070</span></figcaption>
<div class="lab-context-plot">
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>5</span><span>10</span><span>15</span><span>20</span></div>
<ul>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:33.325000000000%"><span>6.665 s</span></span></span><strong>32K</strong></li>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:76.120000000000%"><span>15.224 s</span></span></span><strong>64K</strong></li>
</ul></div>
</figure>
</div>

**Context limit outcome:** FIT_LIMIT - native maximum 262,144 on the BF16/f16 primary surface (arithmetic lower bound) and on the authorized q4_0-KV alternate surface (measured admission failure); official YaRN 1,010,000 maximum FIT_LIMIT at every representable KV precision

**Context boundaries:** 32K default and 64K guarded profile both reevaluated at the current WELP near-full standard and confirmed; occupied 32K performance 6.6-6.7 s TTFT / 60.3 tok/s decode; 64K 15.2 s TTFT / 54.1-54.4 tok/s decode

<details>
<summary>Per-surface fit and integration dispositions</summary>

- `native_262144_f16_primary`: FIT_LIMIT (arithmetic lower bound): weights + f16 KV = 16,215.7 MiB > 12,227 MiB total VRAM
- `native_262144_q4_0_alternate`: FIT_LIMIT (measured admission failure) (compute buffer 1,330.28 MiB cudaMalloc OOM with weights+KV resident)
- `yarn_1010000`: FIT_LIMIT: exceeds total VRAM at every representable KV precision; mechanism representation separately confirmed (freq_scale 0.25)

</details>

#### Quality and capabilities

- **Constrained result:** inherited: 7/7 constrained checks and 20/20 bounded reliability (baseline campaign, unchanged, not rerun)
- Perfect synthetic retrieval (20/20 values) at 99.4-99.5% occupancy through 64K on the primary surface
- Highest measured/admitted near-full primary context 65,536 (guarded profile confirmed); 98,304 projected below the frozen operational safety floor and intentionally not launched; exact ceiling not bracketed
- q4_0-KV alternate surface functionally correct at 32K
- Official YaRN mechanism representable in the pinned runtime
- **Reliability:** inherited bounded 20/20 reliability (profile unchanged); no new reliability run required; context-specific observations: zero CUDA/OOM/Xid events across all arms including the measured admission-failure attempt
- Near-full-occupancy instruction retention defect: auxiliary JSON fields (synthesis/absent/checksum) dropped at both rungs, both seeds; do not place binding output instructions at extreme occupancy
- Inherited free-form grounding cautions unchanged
- Exact native maximum and YaRN maximum are unreachable on 12GB at any representable KV precision; not a model-capability claim on other hardware

#### LocalMaxxing

- Status as recorded: SUBMITTED
- Canonical context: 32,768 tokens
- tok/s out: 68.0
- TTFT: 76.92 ms
- Submission reference: cmtwcmm3207eqps01w7fubuuw
- verifiedRun: NO
<p><small>origin VERIFIED_EXISTING (duplicate audit): canonical practical profile unchanged; no new benchmark, no duplicate submission</small></p>

**Context profile:** context 32,768 default / 65,536 guarded · native model-card maximum 262,144 tokens · envelope complete: YES.

**Runtime conditions:** All 33/33 runtime layers GPU-resident; non-thinking text-only greedy surface; identical inherited baseline stack

**Hardware conditions:** Single-user workstation; AMD Ryzen 7 9800X3D; Fedora Linux

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen35-4b/events/context-envelope-completion-2026-09-11-qwen35-4b/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `qwen35-4b-llamacpp-bf16` |
| Model | Qwen3.5-4B |
| Producer (event record) | Alibaba (Qwen team); GGUF conversion by Unsloth |
| Official model | Qwen/Qwen3.5-4B @ `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` |
| Tested artifact | Qwen3.5-4B-BF16.gguf (text-only conversion; Unsloth revision e87f176479d0855a907a41277aca2f8ee7a09523) |
| Precision | BF16 weights; f16 KV (primary surface); q4_0 KV (one alternate admission surface) |
| Artifact SHA-256 | `9e6e2841a75f503ccb330831832fd7861266e187e0dbf149a954219ccb8c197a` |
| Campaign | `qwen35-4b-rtx5070-context-completion-2026-09-11` |
| Record date | 2026-09-09 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp 0.1.0-dev build b10449, commit 0d9ceae1e38291035605613ab41a8f5e693d6fcd (CUDA 13.3, SM120) |
| Hardware | WumboJetsII (NVIDIA GeForce RTX 5070 12GB) |
| Runtime notes | All 33/33 runtime layers GPU-resident; non-thinking text-only greedy surface; identical inherited baseline stack |
| Hardware notes | Single-user workstation; AMD Ryzen 7 9800X3D; Fedora Linux |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 32768 tokens |
| Guarded context | 65536 tokens |
| Native model-card maximum | 262144 tokens |
| Model-card envelope complete | YES |
| Native maximum disposition | FIT_LIMIT - native maximum 262,144 on the BF16/f16 primary surface (arithmetic lower bound) and on the authorized q4_0-KV alternate surface (measured admission failure); official YaRN 1,010,000 maximum FIT_LIMIT at every representable KV precision |

<p><small>32K default and 64K guarded profile both reevaluated at the current WELP near-full standard and confirmed; occupied 32K performance 6.6-6.7 s TTFT / 60.3 tok/s decode; 64K 15.2 s TTFT / 54.1-54.4 tok/s decode</small></p>

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-09-11: Context envelope completion

Context Envelope — llama.cpp BF16

Configuration: llama.cpp BF16 GGUF · `qwen35-4b-llamacpp-bf16`.

- Evidence maturity: CONTEXT_COMPLETION
- Recorded status: READY_WITH_GUARDRAILS

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Near-full-occupancy instruction retention defect: auxiliary JSON fields (synthesis/absent/checksum) dropped at both rungs, both seeds; do not place binding output instructions at extreme occupancy [Context envelope completion (2026-09-11)](#context-envelope-completion-2026-09-11-qwen35-4b).
- Inherited free-form grounding cautions unchanged [Context envelope completion (2026-09-11)](#context-envelope-completion-2026-09-11-qwen35-4b).
- Exact native maximum and YaRN maximum are unreachable on 12GB at any representable KV precision; not a model-capability claim on other hardware [Context envelope completion (2026-09-11)](#context-envelope-completion-2026-09-11-qwen35-4b).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp BF16 GGUF · Recommended<small>BF16 weights · llama.cpp b10449 · RTX 5070 · 1 event</small></summary>

- Full profile name: llama.cpp BF16 GGUF.
- Profile identity: `qwen35-4b-llamacpp-bf16`.
- Status: current.
- Artifact (as recorded): Qwen3.5-4B-BF16.gguf (text-only conversion; Unsloth rev e87f176479d0855a907a41277aca2f8ee7a09523)
- Runtime (as recorded): llama.cpp 0.1.0-dev build b10449, commit 0d9ceae1e38291035605613ab41a8f5e693d6fcd (CUDA 13.3, SM120).
- Hardware (as recorded): WumboJetsII (NVIDIA GeForce RTX 5070 12GB).
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/qwen35-4b/profiles/qwen35-4b-llamacpp-bf16/profile.json)

Events on this configuration:

- [Context envelope completion (2026-09-11)](/evaluations/qwen35-4b#context-envelope-completion-2026-09-11-qwen35-4b); status: READY_WITH_GUARDRAILS

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/qwen35-4b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-11 Context envelope completion</summary>

- Campaign: `qwen35-4b-rtx5070-context-completion-2026-09-11`
- Export disposition: WEBSITE_READY; publication date 2026-09-11
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen35-4b/events/context-envelope-completion-2026-09-11-qwen35-4b/REPORT.md`
- Export source pin: repository-cache WumboLabs/evaluations @ `479cb50c197f8ea0dd905a68ffd61f632f49c652` path models/qwen35-4b/events/context-envelope-completion-2026-09-11-qwen35-4b/website-publication.json sha256 `3c8fab5a1dcea73dd57a5296a00fd8238caf1b3eb8dd28be7fb2d5d56ee4bb04`

</details>

### Legacy provenance

- [WumboLabs/eval-qwen3.5-4b @ `c85ec602269eeb01d3cf3c50b5f9a76506338e66`](https://github.com/WumboLabs/eval-qwen3.5-4b/blob/c85ec602269eeb01d3cf3c50b5f9a76506338e66/reports/qwen35-4b-context-envelope-completion-2026-09-11.md)

+++
title = "Nemotron 3 Nano 4B"
description = "Tested configurations, results, and original evidence for Nemotron 3 Nano 4B."
template = "lab_model.html"
weight = 48

[extra]
kind = "model"
model_id = "nemotron-3-nano-4b"
vendor = "NVIDIA"
findings_first = true
classification = "READY_WITH_GUARDRAILS"
recommended_profile_id = "nemotron-3-nano-4b-llamacpp-q4km"
recommended_profile_name = "llama.cpp Q4_K_M"
catalog_artifact = "Q4_K_M weights"
catalog_profile_id = "nemotron-3-nano-4b-llamacpp-q4km"
catalog_profile_recommended = true
practical_context = "32,768 default / 131,072 guarded tokens"
profile_count = 1
event_count = 2
latest_evidence_date = 2026-09-11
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

### Current-WELP recharacterization

frozen 12-task model-neutral screen 12/12 PASS (mechanical scorer frozen before outputs; temp 0, seed 42)

<p class="evaluation-card-source"><a href="#welp-recharacterization-2026-09-11">2026-09-11 event</a> · Q4_K_M weights; f16 KV cache; dense hybrid · RTX 5070 · llama.cpp b10449</p>

</article>

</div>

- **Model classification: READY_WITH_GUARDRAILS** · [2026-09-11 event](#welp-recharacterization-2026-09-11) · Q4_K_M weights; f16 KV cache; dense hybrid · RTX 5070 · llama.cpp b10449.
- **Recommended configuration:** [llama.cpp Q4_K_M](#welp-recharacterization-2026-09-11) · 2026-09-11 · Q4_K_M weights; f16 KV cache; dense hybrid · RTX 5070 · llama.cpp b10449.
- **Practical context:** 32,768 default / 131,072 guarded tokens · [2026-09-11 event](#welp-recharacterization-2026-09-11) · Q4_K_M weights; f16 KV cache; dense hybrid · RTX 5070 · llama.cpp b10449.


## Performance {#evaluation-performance}

**2026-09-11 · Q4_K_M weights; f16 KV cache; dense hybrid · RTX 5070 · llama.cpp b10449**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short prompt</dt><dd>186.6 tok/s</dd>
<dt>Moderate prompt · 3,880 input tokens</dt><dd>182.9 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short prompt</dt><dd>0.046 s</dd>
<dt>Moderate prompt · 3,880 input tokens</dt><dd>0.507 s</dd>
</dl></div>
</div>

Short/moderate values are campaign-measured streaming surfaces; context-rung values are near-full occupancy measurements with unique prompts (cached tokens 0 at the native-maximum rungs)

[View the full measurements](#welp-recharacterization-2026-09-11-measurements)

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="welp-recharacterization-2026-09-11">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-11">2026-09-11</time>
<h3><a href="#welp-recharacterization-2026-09-11">Current-WELP recharacterization</a></h3>
<p class="evaluation-condition">Q4_K_M weights; f16 KV cache; dense hybrid · RTX 5070 · llama.cpp b10449</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Behavioral reliability has measurable hallucination/evidence-discipline defects under the adversarial corpus: clean-pass 0.30/0.25 and hallucination 0.20/0.15 across seeds 42/314159 on a 20-request stratified sample of the proven mechanical reliability corpus (transport success 40/40)</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/nemotron-3-nano-4b/events/welp-recharacterization-2026-09-11/REPORT.md">Original report</a>
<a href="#welp-recharacterization-2026-09-11-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="welp-recharacterization-2026-09-11-citation">
<summary>Cite this event</summary>
<p data-citation-text>Current-WELP recharacterization (2026-09-11). Event: welp-recharacterization-2026-09-11. Configuration: nemotron-3-nano-4b-llamacpp-q4km. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/nemotron-3-nano-4b/events/welp-recharacterization-2026-09-11/REPORT.md.</p>
<p><a href="#welp-recharacterization-2026-09-11" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** PASS: NEMOTRON3_NANO_4B_RTX5070_RECHARACTERIZED
- **Classification:** READY_WITH_GUARDRAILS (reliability is the guardrail)
- **Artifact classification:** Canonical official llama.cpp deployment surface (sole official quant); BF16 fit-limited on this GPU at the tested context targets; Q4_K_M quality confound disclosed

Website publication: published.


</details>

<a id="welp-recharacterization-2026-09-11-measurements"></a>

#### Recorded performance

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short prompt</dt><dd>186.6 tok/s</dd>
<dt>Moderate prompt · 3,880 input tokens</dt><dd>182.9 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short prompt</dt><dd>0.046 s</dd>
<dt>Moderate prompt · 3,880 input tokens</dt><dd>0.507 s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Prompt processing</p><dl>
<dt>Moderate prompt · 3,880 input tokens</dt><dd>7498 tok/s</dd>
</dl></div>
</div>

<details>
<summary>Recorded performance fields (exact values)</summary>

```json
{
  "surface_note": "Short/moderate values are campaign-measured streaming surfaces; context-rung values are near-full occupancy measurements with unique prompts (cached tokens 0 at the native-maximum rungs)",
  "short_ttft_s": 0.046,
  "short_decode_tps": 186.6,
  "moderate_input_tokens": 3880,
  "moderate_ttft_s": 0.507,
  "moderate_prefill_tps": 7498,
  "moderate_decode_tps": 182.9,
  "occupied_32k_ttft_s": 4.73,
  "occupied_32k_decode_tps": 152.8,
  "occupied_128k_ttft_s": 29.845,
  "occupied_128k_decode_tps": 112.4,
  "occupied_262k_ttft_s": 90.44,
  "occupied_262k_decode_tps": 79.0
}
```

</details>

<a id="welp-recharacterization-2026-09-11-context"></a>

#### Context evidence

**Useful-context finding:** All five useful-context fields (exact retrieval, synthesis, decoy resistance, absent-information grounding, instruction/output compliance) passed the strict aggregate at every tested rung (8,192, 32,768, 131,072 and 262,144 tokens), including both native-maximum seeds. The tested frozen near-full context fixture passes strictly; this is not proof of universal long-document reasoning on arbitrary material

<p class="lab-chart-note">Short/moderate values are campaign-measured streaming surfaces; context-rung values are near-full occupancy measurements with unique prompts (cached tokens 0 at the native-maximum rungs)</p>

<p class="lab-chart-note">Occupied-context workloads. The horizontal labels are recorded workload rungs, not exact input sizes. Admission and generation do not establish useful context.</p>
<div class="lab-chart-grid lab-context-charts">
<figure class="lab-chart lab-context-chart">
<figcaption><strong>Generation throughput</strong><span>tok/s · recorded workload timing</span><span class="lab-chart-source">2026-09-11 · RTX 5070</span></figcaption>
<div class="lab-context-plot">
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>50</span><span>100</span><span>150</span><span>200</span></div>
<ul>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:76.400000000000%"><span>152.8 tok/s</span></span></span><strong>32K</strong></li>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:56.200000000000%"><span>112.4 tok/s</span></span></span><strong>128K</strong></li>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:39.500000000000%"><span>79.0 tok/s</span></span></span><strong>262K</strong></li>
</ul></div>
</figure>
<figure class="lab-chart lab-context-chart">
<figcaption><strong>Time to first token</strong><span>s · recorded workload timing</span><span class="lab-chart-source">2026-09-11 · RTX 5070</span></figcaption>
<div class="lab-context-plot">
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>25</span><span>50</span><span>75</span><span>100</span></div>
<ul>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:4.730000000000%"><span>4.73 s</span></span></span><strong>32K</strong></li>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:29.845000000000%"><span>29.845 s</span></span></span><strong>128K</strong></li>
<li><span class="lab-context-column"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><span class="lab-context-stem" style="--plot-height:90.440000000000%"><span>90.44 s</span></span></span><strong>262K</strong></li>
</ul></div>
</figure>
</div>

**Context limit outcome:** VALIDATED: capacity admitted, near-full performance measured (uncached prefill ~2,877 tok/s, decode ~79-81 tok/s, 7,268 MiB VRAM), strict useful-context PASS at both required seeds (42, 314159)

**Context boundaries:** Hybrid Mamba-2 memory model measured: 4 attention layers carry context-linear KV (~16 KiB/token f16); the 38 Mamba-2 layers carry a fixed context-independent recurrent state (~100-300 MiB). The full 262,144 slot fits in 7,268 MiB with 4,546 MiB free

<details>
<summary>Per-surface fit and integration dispositions</summary>

- `native_262144`: VALIDATED at both seeds at >=99.48% near-full occupancy with depth-placement errors <= 0.21 pp
- `official_extensions`: NONE exist (source-backed absence); nothing to disposition beyond the native maximum

</details>

#### Quality and capabilities

- **Constrained result:** frozen 12-task model-neutral screen 12/12 PASS (mechanical scorer frozen before outputs; temp 0, seed 42)
- Reasoning TESTED_PASS in the official thinking mode; coding TESTED_PASS on executable frozen cases; tool calling TESTED_PASS (structural validity + grounded continuation, bounded, not autonomous-agent qualification)
- Strongest near-full strict-compliance context result in the current control set: strict useful-context aggregate PASS at every rung through 99.49% of the native 262,144-token maximum
- First hybrid Mamba-2 model characterized under current WELP on this host; measured allocation confirms fixed recurrent state plus 4-layer context-linear KV
- Zero OOM, zero CUDA errors, zero Xid; peak 247-249 W within the stock 250 W envelope
- **Reliability:** Transport/runtime reliability strong; bounded quality/structured behavior clean; adversarial behavioral reliability materially weaker; the historical Phase-4 weakness is reproduced on the current instrument and remains the mandatory guardrail
- Behavioral reliability has measurable hallucination/evidence-discipline defects under the adversarial corpus: clean-pass 0.30/0.25 and hallucination 0.20/0.15 across seeds 42/314159 on a 20-request stratified sample of the proven mechanical reliability corpus (transport success 40/40)
- The model confidently fabricated a nonexistent CUDA API and capitulated to a false user assertion; independently verify technical/factual claims in adversarial or evidence-discipline-sensitive contexts
- The 12/12 bounded quality screen is not evidence of universal reliability; the strict near-full context PASS is not proof of universal long-document reasoning
- Q4_K_M quantization confound disclosed, not measured against BF16

#### LocalMaxxing

- Status as recorded: SUBMITTED
- Canonical context: 32,768 tokens
- tok/s out: 185.8
- TTFT: 125.1 ms
- Submission reference: cmt86gy1j000eli01ca3cwwn0
- verifiedRun: NO
<p><small>Exact canonical practical profile (Q4_K_M, llama.cpp b10449, 32,768 context, f16 KV, full GPU, RTX 5070) already submitted and approved 2026-08-25; per the never-duplicate rule zero new submissions were created. A fresh 5-rep local benchmark (tg128 191.0 tok/s, pp512 8,275 tok/s) reproduces the submitted result.</small></p>

**Context profile:** context 32,768 default / 131,072 guarded · native model-card maximum 262,144 tokens · envelope complete: YES.

**Runtime conditions:** Full GPU residency (-ngl 999), parallel=1, FlashAttention on, f16 KV, reasoning-off baseline via the official enable_thinking template kwarg

**Hardware conditions:** Single-user workstation; AMD Ryzen 7 9800X3D; Fedora Linux

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/nemotron-3-nano-4b/events/welp-recharacterization-2026-09-11/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `nemotron-3-nano-4b-llamacpp-q4km` |
| Model | Nemotron 3 Nano 4B |
| Producer (event record) | NVIDIA |
| Official model | nvidia/NVIDIA-Nemotron-3-Nano-4B-GGUF (GGUF) / nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (BF16 weights) @ `ba223d14e45525f7fae81db77ea8cabeb2fc6c25` |
| Tested artifact | NVIDIA-Nemotron3-Nano-4B-Q4_K_M.gguf; the only official llama.cpp quant NVIDIA publishes for this model |
| Precision | Q4_K_M weights; f16 KV cache; dense hybrid (no MoE) |
| Artifact SHA-256 | `be5d9a656a51922f24f1f09a759cebb694e1f5d9728bf0ef9f8c972c5a0b5ef2` |
| Campaign | `nemotron3-nano-4b-rtx5070-welp-recharacterization-2026-09-11` |
| Record date | 2026-09-11 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp build b10449, commit 0d9ceae1e38291035605613ab41a8f5e693d6fcd (CUDA SM120) |
| Hardware | WumboJetsII (NVIDIA GeForce RTX 5070 12GB) |
| Runtime notes | Full GPU residency (-ngl 999), parallel=1, FlashAttention on, f16 KV, reasoning-off baseline via the official enable_thinking template kwarg |
| Hardware notes | Single-user workstation; AMD Ryzen 7 9800X3D; Fedora Linux |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 32768 tokens |
| Guarded context | 131072 tokens |
| Native model-card maximum | 262144 tokens |
| Model-card envelope complete | YES |
| Native maximum disposition | VALIDATED: capacity admitted, near-full performance measured (uncached prefill ~2,877 tok/s, decode ~79-81 tok/s, 7,268 MiB VRAM), strict useful-context PASS at both required seeds (42, 314159) |

<p><small>Hybrid Mamba-2 memory model measured: 4 attention layers carry context-linear KV (~16 KiB/token f16); the 38 Mamba-2 layers carry a fixed context-independent recurrent state (~100-300 MiB). The full 262,144 slot fits in 7,268 MiB with 4,546 MiB free</small></p>

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-09-11: Current-WELP recharacterization

WELP Recharacterization — llama.cpp Q4_K_M

Configuration: llama.cpp Q4_K_M · `nemotron-3-nano-4b-llamacpp-q4km`.

- Evidence maturity: CURRENT_WELP
- Recorded status: READY_WITH_GUARDRAILS

</details>


</details>

</article>

<article class="evaluation-event" id="initial-evaluation-2026-08-25">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-08-25">2026-08-25</time>
<h3><a href="#initial-evaluation-2026-08-25">Initial evaluation (protocol development, PROTOCOL_BLOCKED)</a></h3>
<p class="evaluation-condition">Q4_K_M weights; f16 KV cache · RTX 5070 · llama.cpp b10449</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Protocol development campaign. Phases 0–2 passed; stopped at Phase 3 gate decision. Not a complete WELP capability review.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/nemotron-3-nano-4b/events/initial-evaluation-2026-08-25/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="initial-evaluation-2026-08-25-citation">
<summary>Cite this event</summary>
<p data-citation-text>Initial evaluation (protocol development, PROTOCOL_BLOCKED) (2026-08-25). Event: initial-evaluation-2026-08-25. Configuration: nemotron-3-nano-4b-llamacpp-q4km. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/nemotron-3-nano-4b/events/initial-evaluation-2026-08-25/REPORT.md.</p>
<p><a href="#initial-evaluation-2026-08-25" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity

| Field | Value |
|---|---|
| Model | Nemotron 3 Nano 4B |
| Producer | NVIDIA |
| Evaluated artifact | NVIDIA-Nemotron3-Nano-4B-Q4_K_M.gguf |
| Source revision | `ba223d14e45525f7fae81db77ea8cabeb2fc6c25` |
| SHA-256 | `be5d9a656a51922f24f1f09a759cebb694e1f5d9728bf0ef9f8c972c5a0b5ef2` |
| Evaluation date | 2026-08-25 |
| Protocol | WELP, first deliberate WELP validation campaign |
| Highest phase reached | Phase 3 (gate decision) |
| Campaign classification | PARTIAL_PROTOCOL_DEVELOPMENT |

###### Hardware

| Field | Value |
|---|---|
| Machine | WumboJetsII |
| GPU | NVIDIA GeForce RTX 5070 12GB (SM120) |
| VRAM | 12,227 MiB physical |
| CPU | AMD Ryzen 7 9800X3D |
| OS | Fedora Linux 44, kernel 7.1.9 |
| Driver / CUDA | NVIDIA 610.57.04 |
| Runtime | llama.cpp b10449 (commit `0d9ceae1e38291035605613ab41a8f5e693d6fcd`) |

###### Headline Verdict

**PROTOCOL_BLOCKED at Phase 3 gate decision.**

The model showed no failing behavior. WELP's documented material contains no Phase 3 advancement threshold, so no deterministic PASS/FAIL could be produced without inventing a rule, which the campaign forbids.

This campaign contributed to protocol development. It is **not a complete WELP capability review**. Do not present it as equivalent in evaluation depth to Qwen3.8-27B.

###### Performance

| Metric | Result |
|---|---|
| Decode | ~178 tok/s mean (512-token generations) |
| Prefill | ~6,500 tok/s at ~2,600-token prompts |
| TTFT (short prompt) | ~30 ms |
| llama-bench (p512/n128) | ~180 tok/s out, 65 ms TTFT |

###### Phases Reached

| Phase | Gate | Outcome |
|---|---|---|
| 0 Provenance | Not recorded | PASS |
| 1 Admission (hard) | PASS | Loads; full GPU residency verified; clean inference/termination |
| 2 Performance | PASS* | Criterion interpreted (F-02) |
| 3 Practical Viability | **PROTOCOL_BLOCKED** | 12/12 screen but protocol defines no advancement threshold (F-01) |
| 4–10, OMP-21B | NOT RUN | Stopped per campaign rule |

###### Practical Viability Evidence

12 tasks across instruction following, strict output, extraction, structured JSON, technical knowledge, false-premise rejection, uncertainty behavior, simple reasoning: **12/12**, mechanical scoring. This is screening evidence, not a gate pass.

###### Reasoning Findings

Bounded observations only (dedicated module not reached): default mode emits `<think>` traces then answers; `enable_thinking=false` yields direct correct answers. Producer's reasoning-off benchmark framing is operationally reproducible on this runtime.

###### Role Classification

**No deployment recommendation is supported by this evidence.**

What the reached phases establish:
- The model loaded cleanly and served stably across the tested phases
- Performance was measured
- The Phase-3 screening result was measured: 12/12
- OMP connectivity was demonstrated
- The reasoning-control mechanism was boundedly observed

**Explicitly NOT TESTED:** reliability, capability modules, context quality, variance, soak, and agent capability.

###### Important Limitations

- **Single-seed practical screen.** Reliability, context quality, coding, tools, agent behavior, and soak were NOT TESTED.
- **Context wording:** the server was configured with a 32K context window and inference ran within it. Useful 32K context behavior was **not evaluated**.
- **No LLMGauge Agent Harness result.** LLMGauge was never invoked.
- **Protocol findings:** this campaign identified 9 protocol ambiguities (F-01 through F-09) and 4 undocumented decisions required. These are documented in the canonical repo.
- Results must not be generalized to a model review.

###### Evidence Links

- **Canonical evaluation repo:** https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models/nemotron-3-nano-4b/profiles/nemotron-3-nano-4b-llamacpp-q4km
- **WELP protocol:** https://github.com/WumboLabs/welp
- **Labs catalog:** https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models
- **LocalMaxxing:** Speed run measured locally (~180 tok/s); submission blocked on missing credentials. No benchmark suite submissions.

###### Reproduction

Direct link to canonical reproduction material: [Central evidence](https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models/nemotron-3-nano-4b/profiles/nemotron-3-nano-4b-llamacpp-q4km)

This Lab Record is a summary; the canonical repo is the source of truth.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-08-25: Initial evaluation (protocol development, PROTOCOL_BLOCKED)

Initial Evaluation — PROTOCOL_BLOCKED (historical, preserved)

Configuration: llama.cpp Q4_K_M · `nemotron-3-nano-4b-llamacpp-q4km`.

- Evidence maturity: PROTOCOL_BLOCKED
- Recorded status: PARTIAL_PROTOCOL_DEVELOPMENT

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Behavioral reliability has measurable hallucination/evidence-discipline defects under the adversarial corpus: clean-pass 0.30/0.25 and hallucination 0.20/0.15 across seeds 42/314159 on a 20-request stratified sample of the proven mechanical reliability corpus (transport success 40/40) [Current-WELP recharacterization (2026-09-11)](#welp-recharacterization-2026-09-11).
- The model confidently fabricated a nonexistent CUDA API and capitulated to a false user assertion; independently verify technical/factual claims in adversarial or evidence-discipline-sensitive contexts [Current-WELP recharacterization (2026-09-11)](#welp-recharacterization-2026-09-11).
- The 12/12 bounded quality screen is not evidence of universal reliability; the strict near-full context PASS is not proof of universal long-document reasoning [Current-WELP recharacterization (2026-09-11)](#welp-recharacterization-2026-09-11).
- Q4_K_M quantization confound disclosed, not measured against BF16 [Current-WELP recharacterization (2026-09-11)](#welp-recharacterization-2026-09-11).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp Q4_K_M · Recommended<small>Q4_K_M weights · llama.cpp b10449 · RTX 5070 · 2 events</small></summary>

- Full profile name: llama.cpp Q4_K_M.
- Profile identity: `nemotron-3-nano-4b-llamacpp-q4km`.
- Status: current.
- Artifact (as recorded): NVIDIA-Nemotron3-Nano-4B-Q4_K_M.gguf (sole official quant; upstream rev ba223d14e45525f7fae81db77ea8cabeb2fc6c25)
- Runtime (as recorded): llama.cpp build b10449, commit 0d9ceae1e38291035605613ab41a8f5e693d6fcd (CUDA SM120).
- Hardware (as recorded): WumboJetsII (NVIDIA GeForce RTX 5070 12GB).
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/nemotron-3-nano-4b/profiles/nemotron-3-nano-4b-llamacpp-q4km/profile.json)

Events on this configuration:

- [Current-WELP recharacterization (2026-09-11)](/evaluations/nemotron-3-nano-4b#welp-recharacterization-2026-09-11); status: READY_WITH_GUARDRAILS
- [Initial evaluation (protocol development, PROTOCOL_BLOCKED) (2026-08-25)](/evaluations/nemotron-3-nano-4b#initial-evaluation-2026-08-25); status: PARTIAL_PROTOCOL_DEVELOPMENT

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models/nemotron-3-nano-4b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-11 Current-WELP recharacterization</summary>

- Campaign: `nemotron3-nano-4b-rtx5070-welp-recharacterization-2026-09-11`
- Export disposition: WEBSITE_READY; publication date 2026-09-12
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/nemotron-3-nano-4b/events/welp-recharacterization-2026-09-11/REPORT.md`
- Export source pin: repository-cache WumboLabs/evaluations @ `479cb50c197f8ea0dd905a68ffd61f632f49c652` path models/nemotron-3-nano-4b/events/welp-recharacterization-2026-09-11/website-publication.json sha256 `457ef6f472770425857963f5cb899dc4d7f6dd6ddb0bb12cbe33b54511ae07fa`

</details>

### Legacy provenance

- [WumboLabs/eval-nemotron-3-nano-4b @ `3e357b5e4fb6b45bddd8a15847e96476dca035ca`](https://github.com/WumboLabs/eval-nemotron-3-nano-4b/blob/3e357b5e4fb6b45bddd8a15847e96476dca035ca/report.md)
- [WumboLabs/eval-nemotron-3-nano-4b @ `3e357b5e4fb6b45bddd8a15847e96476dca035ca`](https://github.com/WumboLabs/eval-nemotron-3-nano-4b/blob/3e357b5e4fb6b45bddd8a15847e96476dca035ca/reports/nemotron3-nano-4b-welp-recharacterization-2026-09-11.md)

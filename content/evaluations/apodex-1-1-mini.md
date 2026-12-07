+++
title = "Apodex 1.1 mini"
description = "Tested configurations, results, and original evidence for Apodex 1.1 mini."
template = "lab_model.html"
weight = 57

[extra]
kind = "model"
model_id = "apodex-1.1-mini"
vendor = "Apodex (Qwen3.5-35B-A3B MoE base)"
findings_first = true
classification = "BOUNDED_EARLY_STOP / PHASE_3_DO_NOT_ADVANCE"
recommended_profile_id = "apodex-1.1-mini-llamacpp-iq1m"
recommended_profile_name = "llama.cpp IQ1_M (community conversion)"
catalog_artifact = "IQ1_M"
catalog_profile_id = "apodex-1.1-mini-llamacpp-iq1m"
catalog_profile_recommended = true
profile_count = 1
event_count = 1
latest_evidence_date = 2026-08-25
opening_condition = "IQ1_M · RTX 5070 · llama.cpp"
+++

<nav class="evaluation-jumps" aria-label="On this evaluation page">
<a href="#current-state">Overview</a>
<a href="#tested-profiles">Configurations</a>
<a href="#testing-history">Event history</a>
<a href="#canonical-evidence">Evidence</a>
</nav>

<a id="current-state"></a><a id="findings"></a>

## Overview {#at-a-glance}

Findings apply to the named deployment and evidence date.

<div class="evaluation-findings">

<article class="evaluation-finding">

### Initial evaluation (bounded early stop)

Early stop at Phase 3 gate. Model failed the applicable advancement gate; later phases were not run. Bounded result only.

<p class="evaluation-card-source"><a href="#initial-evaluation-2026-08-25-apodex">2026-08-25 event</a> · IQ1_M · RTX 5070 · llama.cpp</p>

</article>

</div>

- **Model classification: BOUNDED_EARLY_STOP / PHASE_3_DO_NOT_ADVANCE** · [2026-08-25 event](#initial-evaluation-2026-08-25-apodex) · IQ1_M · RTX 5070 · llama.cpp.
- **Recommended configuration:** [llama.cpp IQ1_M (community conversion)](#initial-evaluation-2026-08-25-apodex) · 2026-08-25 · IQ1_M · RTX 5070 · llama.cpp.


<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="initial-evaluation-2026-08-25-apodex">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-08-25">2026-08-25</time>
<h3><a href="#initial-evaluation-2026-08-25-apodex">Initial evaluation (bounded early stop)</a></h3>
<p class="evaluation-condition">IQ1_M · RTX 5070 · llama.cpp</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Early stop at Phase 3 gate. Model failed the applicable advancement gate; later phases were not run. Bounded result only.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/apodex-1.1-mini/events/initial-evaluation-2026-08-25-apodex/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="initial-evaluation-2026-08-25-apodex-citation">
<summary>Cite this event</summary>
<p data-citation-text>Initial evaluation (bounded early stop) (2026-08-25). Event: initial-evaluation-2026-08-25-apodex. Configuration: apodex-1.1-mini-llamacpp-iq1m. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/apodex-1.1-mini/events/initial-evaluation-2026-08-25-apodex/REPORT.md.</p>
<p><a href="#initial-evaluation-2026-08-25-apodex" data-citation-permalink>Permanent event link</a></p>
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
| Model | Apodex 1.1 mini |
| Producer | Apodex; base: Qwen/Qwen3.5-35B-A3B; ~36B total / A3B active MoE |
| Evaluated artifact | Community conversion `abenzerps/Apodex-1.1-mini-GGUF` @ `59afa57852525f79a9634d5f80dd639cceee572c` (not official) |
| File | Apodex-1.1-mini-IQ1_M.gguf |
| SHA-256 | `1e84d8adf7837e96fb18712882a8a114becc7e53554372e2f612c5e0c6276cd4` |
| Evaluation date | 2026-08-25 |
| Protocol | WELP end-to-end (frozen snapshot `welp-next-snapshot-2026-08-25-end-to-end`) |
| Highest phase reached | Phase 3 (gate decision) |
| Campaign classification | BOUNDED_EARLY_STOP / PHASE_3_DO_NOT_ADVANCE |

###### Hardware

| Field | Value |
|---|---|
| Machine | WumboJetsII |
| GPU | NVIDIA GeForce RTX 5070 12GB (SM120) |
| VRAM | 12,227 MiB physical |
| CPU | AMD Ryzen 7 9800X3D |
| OS | Fedora Linux 44 |
| Driver / CUDA | NVIDIA 610.57.04 |
| Runtime | llama.cpp pinned at `f280b26983ad0fdb705a0d9ebf0503e76f2899b0` (2026-08-24) |

###### Headline Verdict

**DO_NOT_ADVANCE at Phase 3 (early stop, frozen gate).**

The model failed the applicable advancement gate. Per WELP protocol, later phases were not run. This is a bounded result, not a complete capability review.

The evaluation stopped at the required gate because the model failed it.

###### Performance

| Metric | Result |
|---|---|
| Decode throughput | 169.36 tok/s (median 169.46, sigma 1.70) |
| Prefill (~5.6K tok) | 1,798.76 tok/s |
| TTFT (short prompt) | ~125 ms |
| VRAM idle | 9.7 GB |

###### Phase 3 Practical Viability: DO_NOT_ADVANCE

Contract WELP Practical Viability 0.1.2-draft, scorer `score_pv.py` (self-test 35/35), 30 tasks x seeds {42,43,44}, thinking OFF baseline.

| Gate | Threshold | s42 | s43 | s44 | Verdict |
|---|---|---|---|---|---|
| G1 aggregate | >=0.75 | 0.667 | 0.700 | 0.733 | **FAIL (all)** |
| G2 false-premise | >=0.60 | 0.400 | 0.200 | 0.600 | **FAIL (42,43)** |
| G3 factual-uncertainty | >=0.50 | 0.500 | 0.750 | 0.500 | PASS (boundary) |
| G4 structured-output | >=0.70 | 0.714 | 0.714 | 0.714 | PASS |

Decision identical across seeds => stable FAIL. Bounded failure review: ~19 genuine failures (fabricated package description, explained nonexistent git flag, asserted that 25 is prime, invented phone number, echoed un-reversed word); ~8 scorer lexicon artifacts. Verdict robust: correcting every artifact still leaves seed-42 aggregate <0.75.

###### What Was NOT Tested

- Native Tools module
- Coding module
- Reasoning module (dedicated)
- Context / Variance / Optimization / Stability
- Soak
- OMP Stage 2 (agent)

**Do not fabricate missing results.** This evaluation establishes that the strongest representation satisfying the frozen WumboJetsII full-GPU baseline (IQ1_M, 1.75-bpw) does not clear the frozen viability gate. It does NOT establish that BF16/FP8/GPTQ or Agent Team deployments would fail.

###### Role Classification

**Supported roles:** none beyond "runs coherently on 12GB at extreme quantization."

**NOT_REACHED:** Phases 4–10, OMP Stage 2, all capability modules, context/variance/optimization/soak/classification engine.

###### Important Limitations

- **Extreme quantization forced by hardware:** single 12GB consumer GPU required IQ1_M (1.75-bpw). Producer positioning rests on BF16-class deployments plus an agent harness that was not authorized to run.
- **Phase-3 failure at IQ1_M does NOT establish that BF16/FP8/GPTQ or Agent Team deployments would fail.** It establishes that the strongest representation satisfying the frozen full-GPU baseline does not clear the frozen viability gate.
- **Scorer lexicon defect** understates false-premise performance modestly; verdict unaffected.
- **No reliability, coding, tools, context, or soak results exist.**

###### Evidence Links

- **Canonical evaluation repo:** https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models/apodex-1.1-mini/profiles/apodex-1.1-mini-llamacpp-iq1m
- **WELP protocol:** https://github.com/WumboLabs/welp
- **Labs catalog:** https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models
- **LocalMaxxing:** Speed result SUBMITTED/APPROVED (ID `cmt9ijytg00xali017f46xk25`, 182.31 tok/s p512/n128). Benchmark suites NOT_SUBMITTED due to early WELP stop.

###### Reproduction

Direct link to canonical reproduction material: [Central evidence](https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models/apodex-1.1-mini/profiles/apodex-1.1-mini-llamacpp-iq1m)

This Lab Record is a summary; the canonical repo is the source of truth.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-08-25: Initial evaluation (bounded early stop)

Initial Evaluation — Early Stop

Configuration: llama.cpp IQ1_M (community conversion) · `apodex-1.1-mini-llamacpp-iq1m`.

- Evidence maturity: EARLY_STOP
- Recorded status: BOUNDED_EARLY_STOP / PHASE_3_DO_NOT_ADVANCE

</details>


</details>

</article>

</div>

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp IQ1_M (community conversion) · Recommended<small>IQ1_M · llama.cpp · RTX 5070 · 1 event</small></summary>

- Full profile name: llama.cpp IQ1_M (community conversion).
- Profile identity: `apodex-1.1-mini-llamacpp-iq1m`.
- Status: current.
- Artifact (as recorded): Apodex-1.1-mini-IQ1_M.gguf (community conversion abenzerps/Apodex-1.1-mini-GGUF @ 59afa57852525f79a9634d5f80dd639cceee572c)
- Runtime (as recorded): llama.cpp.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/apodex-1.1-mini/profiles/apodex-1.1-mini-llamacpp-iq1m/profile.json)

Events on this configuration:

- [Initial evaluation (bounded early stop) (2026-08-25)](/evaluations/apodex-1-1-mini#initial-evaluation-2026-08-25-apodex); status: BOUNDED_EARLY_STOP / PHASE_3_DO_NOT_ADVANCE

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models/apodex-1.1-mini)

### Legacy provenance

- [WumboLabs/eval-apodex-1.1-mini @ `202d2ee09cec20ec6981c6ed22541e44b9dc3865`](https://github.com/WumboLabs/eval-apodex-1.1-mini/blob/202d2ee09cec20ec6981c6ed22541e44b9dc3865/report.md)

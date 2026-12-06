+++
title = "Qwen2.5-3B Instruct"
description = "Tested configurations, results, and original evidence for Qwen2.5-3B Instruct."
template = "lab_model.html"
weight = 55

[extra]
kind = "model"
model_id = "qwen2.5-3b"
vendor = "Alibaba (Qwen team)"
findings_first = true
recommended_profile_id = "qwen2.5-3b-vllm-bf16"
recommended_profile_name = "vLLM BF16 (cross-runtime lane)"
catalog_artifact = "Qwen/Qwen2.5-3B-Instruct BF16"
catalog_profile_id = "qwen2.5-3b-vllm-bf16"
catalog_profile_recommended = true
profile_count = 2
event_count = 2
latest_evidence_date = 2026-07-15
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

### Cross-runtime comparison: llama.cpp F16 vs vLLM BF16

Cross-runtime llama.cpp F16 vs vLLM BF16 agent-backend comparison incl. failed-command-recovery probe; methodology-lane benchmark.

<p class="evaluation-card-source"><a href="#qwen25-3b-cross-runtime-2026-07-15">2026-07-15 event</a> · RTX 5070 · llama.cpp</p>

</article>

</div>

- **Recommended configuration:** [vLLM BF16 (cross-runtime lane)](#qwen25-3b-vllm-fingerprint-smoke-2026-07-15) · 2026-07-15 · RTX 5070 · vLLM.


<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="qwen25-3b-vllm-fingerprint-smoke-2026-07-15">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-07-15">2026-07-15</time>
<h3><a href="#qwen25-3b-vllm-fingerprint-smoke-2026-07-15">vLLM fingerprint live smoke</a></h3>
<p class="evaluation-condition">RTX 5070 · vLLM</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>vLLM runtime-fingerprint smoke using Qwen2.5-3B as payload.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen2.5-3b/events/qwen25-3b-vllm-fingerprint-smoke-2026-07-15/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen25-3b-vllm-fingerprint-smoke-2026-07-15-citation">
<summary>Cite this event</summary>
<p data-citation-text>vLLM fingerprint live smoke (2026-07-15). Event: qwen25-3b-vllm-fingerprint-smoke-2026-07-15. Configuration: qwen2.5-3b-vllm-bf16. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen2.5-3b/events/qwen25-3b-vllm-fingerprint-smoke-2026-07-15/REPORT.md.</p>
<p><a href="#qwen25-3b-vllm-fingerprint-smoke-2026-07-15" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `qwen2.5-3b-vllm-bf16`: vLLM BF16 (cross-runtime lane)
- Evidence maturity: **SPECIALIZED_TEST**
- Evidence scope: specialized
- Hardware: WumboJetsII (RTX 5070 12GB)

vLLM runtime-fingerprint smoke using Qwen2.5-3B as payload.

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-07-15: vLLM fingerprint live smoke

Specialized Test — runtime fingerprint

Configuration: vLLM BF16 (cross-runtime lane) · `qwen2.5-3b-vllm-bf16`.

- Evidence maturity: SPECIALIZED_TEST
- Recorded status: SPECIALIZED_TEST / RUNTIME_FINGERPRINT

</details>


</details>

</article>

<article class="evaluation-event" id="qwen25-3b-cross-runtime-2026-07-15">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-07-15">2026-07-15</time>
<h3><a href="#qwen25-3b-cross-runtime-2026-07-15">Cross-runtime comparison: llama.cpp F16 vs vLLM BF16</a></h3>
<p class="evaluation-condition">RTX 5070 · llama.cpp</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Cross-runtime llama.cpp F16 vs vLLM BF16 agent-backend comparison incl. failed-command-recovery probe; methodology-lane benchmark.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen2.5-3b/events/qwen25-3b-cross-runtime-2026-07-15/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen25-3b-cross-runtime-2026-07-15-citation">
<summary>Cite this event</summary>
<p data-citation-text>Cross-runtime comparison: llama.cpp F16 vs vLLM BF16 (2026-07-15). Event: qwen25-3b-cross-runtime-2026-07-15. Configuration: qwen2.5-3b-llamacpp-f16. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen2.5-3b/events/qwen25-3b-cross-runtime-2026-07-15/REPORT.md.</p>
<p><a href="#qwen25-3b-cross-runtime-2026-07-15" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `qwen2.5-3b-llamacpp-f16`: llama.cpp F16 (comparison reference)
- Evidence maturity: **BENCHMARK_ONLY**
- Evidence scope: performance, agent-backend
- Hardware: WumboJetsII (RTX 5070 12GB)

LLMGauge cross-runtime methodology study with model-specific results: Qwen2.5-3B Instruct as F16 llama.cpp vs BF16 vLLM agent-backend comparison incl. failed-command-recovery probes. Primary subject is cross-runtime methodology; the Qwen2.5-3B results are retained as its benchmark-only evidence. Archaeology separately cites a full Qwen2.5-3B quant-lab record set (F16/Q8_0/Q6_K/Q5_K_M/Q4_K_M/IQ4_XS) from the Arch era.

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-07-15: Cross-runtime comparison: llama.cpp F16 vs vLLM BF16

Benchmark Only — cross-runtime methodology lane

Configuration: llama.cpp F16 (comparison reference) · `qwen2.5-3b-llamacpp-f16`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY / CROSS_RUNTIME_METHODOLOGY_LANE

</details>


</details>

</article>

</div>

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp F16 (comparison reference)<small>Qwen2.5-3B-Instruct F16 GGUF (6,178,317,312-byte fingerprint) · llama.cpp · RTX 5070 · 1 event</small></summary>

- Full profile name: llama.cpp F16 (comparison reference).
- Profile identity: `qwen2.5-3b-llamacpp-f16`.
- Status: current.
- Artifact (as recorded): Qwen2.5-3B-Instruct F16 GGUF (6,178,317,312-byte fingerprint)
- Runtime (as recorded): llama.cpp.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/qwen2.5-3b/profiles/qwen2.5-3b-llamacpp-f16/profile.json)

Events on this configuration:

- [Cross-runtime comparison: llama.cpp F16 vs vLLM BF16 (2026-07-15)](/evaluations/qwen2-5-3b#qwen25-3b-cross-runtime-2026-07-15); status: BENCHMARK_ONLY / CROSS_RUNTIME_METHODOLOGY_LANE

</details>

<details class="lab-findings-configs">
<summary>vLLM BF16 (cross-runtime lane) · Recommended<small>Qwen/Qwen2.5-3B-Instruct BF16 · vLLM · RTX 5070 · 1 event</small></summary>

- Full profile name: vLLM BF16 (cross-runtime lane).
- Profile identity: `qwen2.5-3b-vllm-bf16`.
- Status: current.
- Artifact (as recorded): Qwen/Qwen2.5-3B-Instruct BF16
- Runtime (as recorded): vLLM.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/qwen2.5-3b/profiles/qwen2.5-3b-vllm-bf16/profile.json)

Events on this configuration:

- [vLLM fingerprint live smoke (2026-07-15)](/evaluations/qwen2-5-3b#qwen25-3b-vllm-fingerprint-smoke-2026-07-15); status: SPECIALIZED_TEST / RUNTIME_FINGERPRINT

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/qwen2.5-3b)

### Legacy provenance

- [WumboLabs/eval-qwen2.5-3b-llamacpp-f16 @ `651bbea8c5d1e9c1c5dfa21a538a6922f2bf60a8`](https://github.com/WumboLabs/eval-qwen2.5-3b-llamacpp-f16/blob/651bbea8c5d1e9c1c5dfa21a538a6922f2bf60a8/shared/compare-qwen25-3b-f16-vs-vllm-bf16-8k.md)
- [WumboLabs/eval-qwen2.5-3b-vllm-bf16 @ `92e975e31a46b1e84e21b838f7a79e5c91cd7e86`](https://github.com/WumboLabs/eval-qwen2.5-3b-vllm-bf16/blob/92e975e31a46b1e84e21b838f7a79e5c91cd7e86/events/qwen25-3b-vllm-fingerprint-smoke-2026-07.md)

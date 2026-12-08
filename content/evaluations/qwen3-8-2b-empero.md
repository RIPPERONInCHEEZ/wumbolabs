+++
title = "Qwen3.8-2B (Empero)"
description = "Tested configurations, results, and original evidence for Qwen3.8-2B (Empero)."
template = "lab_model.html"
weight = 58

[extra]
kind = "model"
model_id = "qwen3.8-2b-empero"
vendor = "empero-ai (Qwen3.8 derivative)"
findings_first = true
recommended_profile_id = "qwen3.8-2b-empero-vllm-bf16"
recommended_profile_name = "vLLM BF16 vendor-alignment battery"
catalog_artifact = "empero-ai/Qwen3.8-2B-GGUF (+ BF16)"
catalog_profile_id = "qwen3.8-2b-empero-vllm-bf16"
catalog_profile_recommended = true
profile_count = 1
event_count = 1
latest_evidence_date = 2026-08-18
opening_condition = "RTX 5070 · vLLM/llama.cpp"
+++

<nav class="evaluation-jumps" aria-label="On this evaluation page">
<a href="#current-state">Overview</a>
<a href="#evaluation-context">Context</a>
<a href="#tested-profiles">Configurations</a>
<a href="#testing-history">Event history</a>
<a href="#canonical-evidence">Evidence</a>
</nav>

<a id="current-state"></a><a id="findings"></a>

## Overview {#at-a-glance}

Findings apply to the named deployment and evidence date.

<div class="evaluation-findings">

<article class="evaluation-finding">

### LLMGauge vendor-alignment battery (2B bf16)

LLMGauge vendor-alignment battery (BF16/GGUF): full suites at vendor 8192 plus configured-context default probing up to 262144.

<p class="evaluation-card-source"><a href="#qwen38-empero-2b-vendor-battery-2026-08-18">2026-08-18 event</a> · RTX 5070 · vLLM/llama.cpp</p>

</article>

</div>

- **Recommended configuration:** [vLLM BF16 vendor-alignment battery](#qwen38-empero-2b-vendor-battery-2026-08-18) · 2026-08-18 · RTX 5070 · vLLM/llama.cpp.


## Context {#evaluation-context}

<div class="evaluation-findings">

<article class="evaluation-finding">

### Context

LLMGauge vendor-alignment battery (BF16/GGUF): full suites at vendor 8192 plus configured-context default probing up to 262144.

<p class="evaluation-card-source"><a href="#qwen38-empero-2b-vendor-battery-2026-08-18">2026-08-18 event</a> · RTX 5070 · vLLM/llama.cpp</p>

</article>

</div>

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="qwen38-empero-2b-vendor-battery-2026-08-18">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-08-18">2026-08-18</time>
<h3><a href="#qwen38-empero-2b-vendor-battery-2026-08-18">LLMGauge vendor-alignment battery (2B bf16)</a></h3>
<p class="evaluation-condition">RTX 5070 · vLLM/llama.cpp</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>LLMGauge vendor-alignment battery (BF16/GGUF): full suites at vendor 8192 plus configured-context default probing up to 262144.</li>
<li class="evaluation-brief-note">LLMGauge vendor-alignment battery (BF16/GGUF): full suites at vendor 8192 plus configured-context default probing up to 262144.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen3.8-2b-empero/events/qwen38-empero-2b-vendor-battery-2026-08-18/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen38-empero-2b-vendor-battery-2026-08-18-citation">
<summary>Cite this event</summary>
<p data-citation-text>LLMGauge vendor-alignment battery (2B bf16) (2026-08-18). Event: qwen38-empero-2b-vendor-battery-2026-08-18. Configuration: qwen3.8-2b-empero-vllm-bf16. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen3.8-2b-empero/events/qwen38-empero-2b-vendor-battery-2026-08-18/REPORT.md.</p>
<p><a href="#qwen38-empero-2b-vendor-battery-2026-08-18" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `qwen3.8-2b-empero-vllm-bf16`: vLLM BF16 vendor-alignment battery
- Evidence maturity: **SPECIALIZED_TEST**
- Evidence scope: specialized, performance, context
- Hardware: WumboJetsII (RTX 5070 12GB)

LLMGauge vendor-alignment qualification battery on empero-ai Qwen3.8-2B (BF16/GGUF): full suites at vendor 8192 plus configured-context default probing up to 262144. Primary subject is LLMGauge vendor alignment; model results retained.

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-08-18: LLMGauge vendor-alignment battery (2B bf16)

Specialized Test — vendor alignment

Configuration: vLLM BF16 vendor-alignment battery · `qwen3.8-2b-empero-vllm-bf16`.

- Evidence maturity: SPECIALIZED_TEST
- Recorded status: SPECIALIZED_TEST / VENDOR_ALIGNMENT_BATTERY

</details>


</details>

</article>

</div>

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>vLLM BF16 vendor-alignment battery · Recommended<small>empero-ai/Qwen3.8-2B-GGUF (+ BF16) · vLLM/llama.cpp · RTX 5070 · 1 event</small></summary>

- Full profile name: vLLM BF16 vendor-alignment battery.
- Profile identity: `qwen3.8-2b-empero-vllm-bf16`.
- Status: current.
- Artifact (as recorded): empero-ai/Qwen3.8-2B-GGUF (+ BF16)
- Runtime (as recorded): vLLM/llama.cpp.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/qwen3.8-2b-empero/profiles/qwen3.8-2b-empero-vllm-bf16/profile.json)

Events on this configuration:

- [LLMGauge vendor-alignment battery (2B bf16) (2026-08-18)](/evaluations/qwen3-8-2b-empero#qwen38-empero-2b-vendor-battery-2026-08-18); status: SPECIALIZED_TEST / VENDOR_ALIGNMENT_BATTERY

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/qwen3.8-2b-empero)

### Legacy provenance

- [WumboLabs/eval-qwen3.8-2b-empero @ `e09ed632fe835dac69eb05f9e37f7b57485923fd`](https://github.com/WumboLabs/eval-qwen3.8-2b-empero/blob/e09ed632fe835dac69eb05f9e37f7b57485923fd/events/qwen38-empero-2b-vendor-battery-2026-08-18.md)

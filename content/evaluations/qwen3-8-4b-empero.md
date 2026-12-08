+++
title = "Qwen3.8-4B (Empero)"
description = "Tested configurations, results, and original evidence for Qwen3.8-4B (Empero)."
template = "lab_model.html"
weight = 53

[extra]
kind = "model"
model_id = "qwen3.8-4b-empero"
vendor = "empero-ai (Qwen3.8 derivative)"
findings_first = true
recommended_profile_id = "qwen3.8-4b-empero-distill-llamacpp-q4km-wumboserver"
recommended_profile_name = "llama.cpp Q4_K_M Distill (WumboServer RTX 2060S lane)"
catalog_artifact = "empero-ai/Qwen3.8-4B-Distill-GGUF Q4_K_M"
catalog_profile_id = "qwen3.8-4b-empero-distill-llamacpp-q4km-wumboserver"
catalog_profile_recommended = true
profile_count = 2
event_count = 2
latest_evidence_date = 2026-09-01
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

### LLMGauge vendor-alignment battery (4B bf16/q4)

LLMGauge vendor-alignment qualification battery on the 4B artifact (BF16 + Q4 lanes).

<p class="evaluation-card-source"><a href="#qwen38-empero-4b-vendor-battery-2026-08-18">2026-08-18 event</a> · RTX 5070 · llama.cpp/vLLM</p>

</article>

</div>

- **Recommended configuration:** [llama.cpp Q4_K_M Distill (WumboServer RTX 2060S lane)](#qwen38-empero-4b-distill-wumboserver-2026-09-01) · 2026-09-01 · RTX 2060 SUPER · llama.cpp.


<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="qwen38-empero-4b-distill-wumboserver-2026-09-01">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-01">2026-09-01</time>
<h3><a href="#qwen38-empero-4b-distill-wumboserver-2026-09-01">WumboServer RTX 2060S LocalMaxxing 4B Q4_K_M</a></h3>
<p class="evaluation-condition">RTX 2060 SUPER · llama.cpp</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>RTX 2060S lane: 97.14 tok/s out, 2145.66 tok/s prefill, 3.0 GB peak VRAM, 172 W; LocalMaxxing APPROVED from WumboServer.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen3.8-4b-empero/events/qwen38-empero-4b-distill-wumboserver-2026-09-01/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen38-empero-4b-distill-wumboserver-2026-09-01-citation">
<summary>Cite this event</summary>
<p data-citation-text>WumboServer RTX 2060S LocalMaxxing 4B Q4_K_M (2026-09-01). Event: qwen38-empero-4b-distill-wumboserver-2026-09-01. Configuration: qwen3.8-4b-empero-distill-llamacpp-q4km-wumboserver. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen3.8-4b-empero/events/qwen38-empero-4b-distill-wumboserver-2026-09-01/REPORT.md.</p>
<p><a href="#qwen38-empero-4b-distill-wumboserver-2026-09-01" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `qwen3.8-4b-empero-distill-llamacpp-q4km-wumboserver`: llama.cpp Q4_K_M Distill (WumboServer RTX 2060S lane)
- Evidence maturity: **BENCHMARK_ONLY**
- Evidence scope: performance
- Hardware: WumboServer (RTX 2060 SUPER 8GB)

empero-ai/Qwen3.8-4B-Distill-GGUF Q4_K_M on WumboServer RTX 2060S: 97.14 tok/s out, 2145.66 tok/s prefill, 3.0 GB peak VRAM, 172 W. Hardware-lane benchmark; not a WumboJetsII WELP result.

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-09-01: WumboServer RTX 2060S LocalMaxxing 4B Q4_K_M

Benchmark Only — WumboServer hardware lane

Configuration: llama.cpp Q4_K_M Distill (WumboServer RTX 2060S lane) · `qwen3.8-4b-empero-distill-llamacpp-q4km-wumboserver`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY / HARDWARE_LANE (not a WumboJetsII result)

</details>


</details>

</article>

<article class="evaluation-event" id="qwen38-empero-4b-vendor-battery-2026-08-18">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-08-18">2026-08-18</time>
<h3><a href="#qwen38-empero-4b-vendor-battery-2026-08-18">LLMGauge vendor-alignment battery (4B bf16/q4)</a></h3>
<p class="evaluation-condition">RTX 5070 · llama.cpp/vLLM</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>LLMGauge vendor-alignment qualification battery on the 4B artifact (BF16 + Q4 lanes).</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen3.8-4b-empero/events/qwen38-empero-4b-vendor-battery-2026-08-18/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="qwen38-empero-4b-vendor-battery-2026-08-18-citation">
<summary>Cite this event</summary>
<p data-citation-text>LLMGauge vendor-alignment battery (4B bf16/q4) (2026-08-18). Event: qwen38-empero-4b-vendor-battery-2026-08-18. Configuration: qwen3.8-4b-empero-vendor-battery. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/qwen3.8-4b-empero/events/qwen38-empero-4b-vendor-battery-2026-08-18/REPORT.md.</p>
<p><a href="#qwen38-empero-4b-vendor-battery-2026-08-18" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `qwen3.8-4b-empero-vendor-battery`: LLMGauge vendor-alignment battery (bf16/q4)
- Evidence maturity: **SPECIALIZED_TEST**
- Evidence scope: specialized, performance
- Hardware: WumboJetsII (RTX 5070 12GB)

LLMGauge vendor-alignment qualification battery on empero-ai Qwen3.8-4B (BF16 + Q4).

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-08-18: LLMGauge vendor-alignment battery (4B bf16/q4)

Specialized Test — vendor alignment

Configuration: LLMGauge vendor-alignment battery (bf16/q4) · `qwen3.8-4b-empero-vendor-battery`.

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
<summary>LLMGauge vendor-alignment battery (bf16/q4)<small>empero-ai/Qwen3.8-4B-GGUF (BF16 + Q4) · llama.cpp/vLLM · RTX 5070 · 1 event</small></summary>

- Full profile name: LLMGauge vendor-alignment battery (bf16/q4).
- Profile identity: `qwen3.8-4b-empero-vendor-battery`.
- Status: current.
- Artifact (as recorded): empero-ai/Qwen3.8-4B-GGUF (BF16 + Q4)
- Runtime (as recorded): llama.cpp/vLLM.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/qwen3.8-4b-empero/profiles/qwen3.8-4b-empero-vendor-battery/profile.json)

Events on this configuration:

- [LLMGauge vendor-alignment battery (4B bf16/q4) (2026-08-18)](/evaluations/qwen3-8-4b-empero#qwen38-empero-4b-vendor-battery-2026-08-18); status: SPECIALIZED_TEST / VENDOR_ALIGNMENT_BATTERY

</details>

<details class="lab-findings-configs">
<summary>llama.cpp Q4_K_M Distill (WumboServer RTX 2060S lane) · Recommended<small>empero-ai/Qwen3.8-4B-Distill-GGUF Q4_K_M · llama.cpp · RTX 2060 SUPER · 1 event</small></summary>

- Full profile name: llama.cpp Q4_K_M Distill (WumboServer RTX 2060S lane).
- Profile identity: `qwen3.8-4b-empero-distill-llamacpp-q4km-wumboserver`.
- Status: specialized.
- Artifact (as recorded): empero-ai/Qwen3.8-4B-Distill-GGUF Q4_K_M
- Runtime (as recorded): llama.cpp.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/qwen3.8-4b-empero/profiles/qwen3.8-4b-empero-distill-llamacpp-q4km-wumboserver/profile.json)

Events on this configuration:

- [WumboServer RTX 2060S LocalMaxxing 4B Q4_K_M (2026-09-01)](/evaluations/qwen3-8-4b-empero#qwen38-empero-4b-distill-wumboserver-2026-09-01); status: BENCHMARK_ONLY / HARDWARE_LANE (not a WumboJetsII result)

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/qwen3.8-4b-empero)

### Legacy provenance

- [WumboLabs/eval-qwen3.8-4b-empero @ `891dec8a5bd371cf50660efbbee98924f6d4e768`](https://github.com/WumboLabs/eval-qwen3.8-4b-empero/blob/891dec8a5bd371cf50660efbbee98924f6d4e768/events/qwen38-empero-4b-vendor-battery-2026-08-18.md)
- [WumboLabs/eval-qwen3.8-4b-empero-distill-wumboserver @ `5b942eee8bb028b7a4f154b2aaee3026b57b6671`](https://github.com/WumboLabs/eval-qwen3.8-4b-empero-distill-wumboserver/blob/5b942eee8bb028b7a4f154b2aaee3026b57b6671/events/qwen38-empero-4b-distill-wumboserver-2026-09-01.md)

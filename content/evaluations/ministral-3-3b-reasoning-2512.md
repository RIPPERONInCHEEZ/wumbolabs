+++
title = "Mistral Ministral 3 3B Reasoning 2512"
description = "Tested configurations, results, and original evidence for Mistral Ministral 3 3B Reasoning 2512."
template = "lab_model.html"
weight = 5

[extra]
kind = "model"
model_id = "ministral-3-3b-reasoning-2512"
vendor = "Mistral AI"
findings_first = true
catalog_artifact = "BF16"
catalog_profile_id = "ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-localmaxxing-2026-12-06"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-12-06
opening_condition = "BF16 · RTX 5070 · llama.cpp (CUDA) b12556"
+++

<nav class="evaluation-jumps" aria-label="On this evaluation page">
<a href="#current-state">Overview</a>
<a href="#evaluation-benchmarks">External benchmarks</a>
<a href="#tested-profiles">Configurations</a>
<a href="#testing-history">Event history</a>
<a href="#canonical-evidence">Evidence</a>
</nav>

<a id="current-state"></a><a id="findings"></a>

## Overview {#at-a-glance}

Findings apply to the named deployment and evidence date.

<div class="evaluation-findings">

<article class="evaluation-finding">

### Dedicated LocalMaxxing speed benchmark

78.901 tok/s native decode on RTX 5070 CUDA (BF16); LocalMaxxing approved and verified.

<p class="evaluation-card-source"><a href="#ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06">2026-12-06 event</a> · BF16 · RTX 5070 · llama.cpp (CUDA) b12556</p>

</article>

</div>



## External benchmarks {#evaluation-benchmarks}

LocalMaxxing tests inference speed separately from WELP evaluations.

- [LocalMaxxing run evidence (2026-12-06)](#ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06) · BF16 · RTX 5070 · llama.cpp (CUDA) b12556.

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-12-06">2026-12-06</time>
<h3><a href="#ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06">Dedicated LocalMaxxing speed benchmark</a></h3>
<p class="evaluation-condition">BF16 · RTX 5070 · llama.cpp (CUDA) b12556</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>78.901 tok/s native decode on RTX 5070 CUDA (BF16); LocalMaxxing approved and verified.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/ministral-3-3b-reasoning-2512/events/ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06-citation">
<summary>Cite this event</summary>
<p data-citation-text>Dedicated LocalMaxxing speed benchmark (2026-12-06). Event: ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06. Configuration: ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-localmaxxing-2026-12-06. Original evidence: https://github.com/WumboLabs/evaluations/blob/cd1e41a92b75aef4a664f98cb5397bf90f63826e/models/ministral-3-3b-reasoning-2512/events/ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06/REPORT.md.</p>
<p><a href="#ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

#### Mistral Ministral 3 3B Reasoning 2512: Dedicated LocalMaxxing speed benchmark

WELP science is not published; this separate benchmark makes no capability claim.

[View the public LocalMaxxing run](https://www.localmaxxing.com/en/models/mistralai/Ministral-3-3B-Reasoning-2512-GGUF?run=cmxcibrva00peqm017d8i2tna) (`cmxcibrva00peqm017d8i2tna`). Service status: **APPROVED**; verified run: **yes**.

| Measurement | Value |
|---|---:|
| Native decode | 78.901 tok/s |
| Native prefill | 4,041.938 tok/s |
| Streaming TTFT | 100.392 ms |
| Client end-to-end | 13.053337 s |
| Native rendered prompt / emitted tokens | 330 / 1,024 |
| Native decode steps | 1,023 |
| Sampled run-wide peak VRAM | 8,724 MiB |

##### Tested deployment

[BF16 GGUF](https://huggingface.co/mistralai/Ministral-3-3B-Reasoning-2512-GGUF/blob/b432f0a2c144af8a1937b06e2ea7f75ebb4d0b31/Ministral-3-3B-Reasoning-2512-BF16.gguf), 6,866,743,968 bytes, SHA-256 `3fc883e16590a144c344ede199579f2d61877c36e44fdbe3bdc0069d6c61021a`. Apache-2.0 source attribution. NVIDIA GeForce RTX 5070 / CUDA, llama.cpp `b12556-50518b64c6f2191a116d2760042f106c4b3387d7`, 16,384 configured context, one slot, f16 KV, Flash Attention off; Native default reasoning, NOT_CONFIGURABLE. Official embedded 6,206-byte template served as 6,205 bytes after terminal-newline normalization; no substitution with the newer publisher template.

##### Measurement scope

Canonical `code-v1` with numbered cache-busting prefix; greedy, cache disabled, zero native cache hits, no speculation. Two completed warmups and five completed timed streams. Decode, prefill, TTFT and elapsed time all refer to the actual median-decode observation `timed-5`. TTFT describes the first qualifying streamed delta, not the first usable answer. Sampled peak VRAM is from the whole run. Not a scientific workload, readiness classification or recommendation.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-12-06: Dedicated LocalMaxxing speed benchmark

Benchmark Only: LocalMaxxing

Configuration: BF16: llama.cpp / RTX 5070 CUDA (cache-disabled benchmark) · `ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-localmaxxing-2026-12-06`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>


</details>

</article>

</div>

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>BF16: llama.cpp / RTX 5070 CUDA (cache-disabled benchmark)<small>BF16 · llama.cpp (CUDA) b12556 · RTX 5070 · 1 event</small></summary>

- Full profile name: BF16: llama.cpp / RTX 5070 CUDA (cache-disabled benchmark).
- Profile identity: `ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-localmaxxing-2026-12-06`.
- Status: current.
- Deployment topology (as recorded): 16,384 configured context, single slot, f16 KV, Flash Attention off, no speculation. Native default reasoning, NOT_CONFIGURABLE. Official embedded 6,206-byte template served as 6,205 bytes after terminal-newline normalization; no substitution with the newer publisher template. Dedicated code-v1 speed test; greedy and cache disabled.
- Artifact (as recorded): mistralai/Ministral-3-3B-Reasoning-2512-GGUF; revision b432f0a2c144af8a1937b06e2ea7f75ebb4d0b31; Ministral-3-3B-Reasoning-2512-BF16.gguf; 6866743968 bytes; SHA-256 3fc883e16590a144c344ede199579f2d61877c36e44fdbe3bdc0069d6c61021a
- Runtime (as recorded): llama.cpp (CUDA) b12556-50518b64c6f2191a116d2760042f106c4b3387d7.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/ministral-3-3b-reasoning-2512/profiles/ministral-3-3b-reasoning-2512-rtx5070-cuda-batch11-localmaxxing-2026-12-06/profile.json)

Events on this configuration:

- [Dedicated LocalMaxxing speed benchmark (2026-12-06)](/evaluations/ministral-3-3b-reasoning-2512#ministral-3-3b-reasoning-2512-localmaxxing-2026-12-06); status: BENCHMARK_ONLY (LocalMaxxing; not WELP)

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models/ministral-3-3b-reasoning-2512)

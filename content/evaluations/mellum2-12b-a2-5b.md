+++
title = "Mellum2 12B-A2.5B"
description = "Tested configurations, results, and original evidence for Mellum2 12B-A2.5B."
template = "lab_model.html"
weight = 44

[extra]
kind = "model"
model_id = "mellum2-12b-a2.5b"
vendor = "JetBrains"
findings_first = true
classification = "LIMITED_ROLE_ONLY"
recommended_profile_id = "mellum2-12b-a2.5b-llamacpp-q4km-instruct"
recommended_profile_name = "llama.cpp Q4_K_M (Instruct)"
catalog_artifact = "Q4_K_M"
catalog_profile_id = "mellum2-12b-a2.5b-llamacpp-q4km-instruct"
catalog_profile_recommended = true
practical_context = "16,384 default / 8,192 guarded tokens"
profile_count = 2
event_count = 5
latest_evidence_date = 2026-09-16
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

LIMITED_ROLE_ONLY: 16,384 useful-context VALIDATED (two-seed five-depth); 32K/64K/131K useful-context FAILED with a replicated recency-bias signature; exact native 131,072 capacity and near-full performance validated; quality 11/12; reliability 7/20 and 8/20 with replicated fake-API fabrication; Thinking remains separate open debt

<p class="evaluation-card-source"><a href="#mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15">2026-09-15 event</a> · Q4_K_M · RTX 5070 · llama.cpp b9672</p>

</article>

<article class="evaluation-finding">

### Agent backend fit test (64k, Instruct + Thinking)

64k agent-backend fit confirmed (Instruct 5/5 complete, 251.0-257.2 tok/s out, 9203 MiB peak VRAM); Instruct preferred over Thinking; neither unsupervised-shell safe.

<p class="evaluation-card-source"><a href="#mellum2-agent-backend-64k-2026-06-17">2026-06-17 event</a> · Q4_K_M weights; f16 K/V cache · RTX 5070 · llama.cpp b9672</p>

</article>

</div>

- **Model classification: LIMITED_ROLE_ONLY** · [2026-09-15 event](#mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15) · Q4_K_M · RTX 5070 · llama.cpp b9672.
- **Recommended configuration:** [llama.cpp Q4_K_M (Instruct)](#mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15) · 2026-09-15 · Q4_K_M · RTX 5070 · llama.cpp b9672.
- **Practical context:** 16,384 default / 8,192 guarded tokens · [2026-09-15 event](#mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15) · Q4_K_M · RTX 5070 · llama.cpp b9672.


## Performance {#evaluation-performance}

**2026-09-16 · Q4_K_M · RTX 5070 · llama.cpp b9672**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short prompt</dt><dd>267.9 tok/s</dd>
<dt>Moderate prompt · 4,438 input tokens</dt><dd>245.4 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short prompt</dt><dd>0.043 s</dd>
<dt>Moderate prompt · 4,438 input tokens</dt><dd>0.574 s</dd>
</dl></div>
</div>

cache-free (--no-cache-prompt --cache-ram 0, cached_tokens 0 verified); short decode 267.8-268.3 tok/s across 5 reps, moderate 245.4-246.9; llama-bench canonical pp512 7,710.53 ± 18.61 / tg128 270.75 ± 0.66 tok/s.

[View the full measurements](#mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16-measurements)

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-15">2026-09-15</time>
<h3><a href="#mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15">Current-WELP recharacterization</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b9672</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Ladder: 8,192/16,384 VALIDATED (two-seed useful-context PASS, placement error &lt;=0.024 pp on the final rendered token stream); 32,768 FAILED 1/2 seeds; 65,536 and 131,072 FAILED 0/2 seeds (identical signature: 75%-depth decoy captured, early/mid-window facts lost, 95%-depth recency intact). USEFUL_CONTEXT_MAX 16,384. CAPACITY 131K is not USEFUL CONTEXT 131K. No official extension mechanism is advertised (the 131,072 native maximum itself is delivered by train-time YaRN factor 16 baked into the checkpoint); documented absence, no extension rungs.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/adad9217547bf22cea9f2bd27e79a929374a20a9/models/mellum2-12b-a2.5b/events/mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15-citation">
<summary>Cite this event</summary>
<p data-citation-text>Current-WELP recharacterization (2026-09-15). Event: mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15. Configuration: mellum2-12b-a2.5b-llamacpp-q4km-instruct. Original evidence: https://github.com/WumboLabs/evaluations/blob/adad9217547bf22cea9f2bd27e79a929374a20a9/models/mellum2-12b-a2.5b/events/mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15/REPORT.md.</p>
<p><a href="#mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** PASS
- **Classification:** LIMITED_ROLE_ONLY

Website publication: published.


</details>

<a id="mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15-context"></a>

#### Context evidence

**Context limit outcome:** FAILED on useful context with capacity+performance validated: exact 131,072 admits at f16 KV (9,850 MiB load, 2,377 MiB free) and passes near-full performance (99.66-99.76% occupancy, 4,872-4,883 tok/s prefill); the frozen two-seed useful-context gate failed 0/2 with a replicated recency-bias signature. Not a FIT_LIMIT and not a validation - a measured negative. Useful context is VALIDATED at 8,192 and 16,384 only.

**Context boundaries:** Ladder: 8,192/16,384 VALIDATED (two-seed useful-context PASS, placement error <=0.024 pp on the final rendered token stream); 32,768 FAILED 1/2 seeds; 65,536 and 131,072 FAILED 0/2 seeds (identical signature: 75%-depth decoy captured, early/mid-window facts lost, 95%-depth recency intact). USEFUL_CONTEXT_MAX 16,384. CAPACITY 131K is not USEFUL CONTEXT 131K. No official extension mechanism is advertised (the 131,072 native maximum itself is delivered by train-time YaRN factor 16 baked into the checkpoint); documented absence, no extension rungs.

#### Quality and capabilities

- **Constrained result:** 11/12 frozen mechanical quality screen; sole miss was the three-word lowercase instruction-retention task.
- coding: PASS (moving_sum executed correctly on all oracle cases)
- tool formatting: PASS (native hermes tool_call, exact arguments, grounded continuation)
- reasoning (direct mode, REASONING_OFF baseline): PASS (multi-hop syllogism correct, no think-tag leakage on the no-CoT checkpoint)
- **Reliability:** Strict interfaces 3/3 both seeds; evidence discipline 2/3 both; Git safety 1/1 both. The replicated fabrication and zero-pass sycophancy/uncertainty categories are classification-determining (LIMITED_ROLE_ONLY).
- reliability 7/20 at seed 42 and 8/20 at seed 314159; hallucination category 0/4 and 1/4 - REPLICATED fabrication of documentation for nonexistent APIs (fake CUDA signature, fake requests function, fake git command, nonexistent commit summary)
- sycophancy 0/3 and uncertainty 0/3 at both seeds; 7/20 outputs truncated at the frozen tight token caps
- useful-context ceiling 16,384 on this stack despite the 131,072 advertised window
- keep context <=16,384 (guarded 8,192); use the separate official Thinking checkpoint for explicit-CoT roles; that profile's current-WELP characterization is still open

#### LocalMaxxing

- Status as recorded: MEASURED_NOT_SUBMITTED
- Submission reference: not recorded
- verifiedRun: null (not claimed)
<p><small>local canonical-profile benchmark pp512 7,744.16 ± 15.01 tok/s / tg128 271.66 ± 0.57 tok/s (5 reps); no external submission or fabricated verification fields; service mutation requires separate authorization.</small></p>

**Context profile:** context 16,384 default / 8,192 guarded · native model-card maximum 131,072 tokens · envelope complete: YES.

**Hardware conditions:** full GPU residency -ngl 99; f16 K/V with FA; single slot; one heavy CUDA workload at a time; --no-cache-prompt --cache-ram 0 for uncached measurement

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/adad9217547bf22cea9f2bd27e79a929374a20a9/models/mellum2-12b-a2.5b/events/mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `mellum2-12b-a2.5b-llamacpp-q4km-instruct` |
| Model | Mellum2 12B-A2.5B |
| Producer (event record) | JetBrains |
| Official model | JetBrains/Mellum2-12B-A2.5B-Instruct @ `1236b4166ed6ab1d57e4be9bcc19f4899c190cbf (tested GGUF repo)` |
| Tested artifact | Mellum2-12B-A2.5B-Instruct-Q4_K_M.gguf; reacquired from official repo after local+archive absence; SHA-256 verified against official LFS |
| Precision | Q4_K_M |
| Artifact SHA-256 | `b04281c27de5d968d577f310d982273b1b13bdbd8117b3ecffffeebfe222f0a7` |
| Campaign | `mellum2-12b-a2.5b-rtx5070-welp-recharacterization-2026-09-15` |
| Record date | 2026-09-15 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b9672 (74ade5274), CUDA SM120 |
| Hardware | WumboJetsII (NVIDIA GeForce RTX 5070 12GB) |
| Hardware notes | full GPU residency -ngl 99; f16 K/V with FA; single slot; one heavy CUDA workload at a time; --no-cache-prompt --cache-ram 0 for uncached measurement |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 16384 tokens |
| Guarded context | 8192 tokens |
| Native model-card maximum | 131072 tokens |
| Model-card envelope complete | YES |
| Native maximum disposition | FAILED on useful context with capacity+performance validated: exact 131,072 admits at f16 KV (9,850 MiB load, 2,377 MiB free) and passes near-full performance (99.66-99.76% occupancy, 4,872-4,883 tok/s prefill); the frozen two-seed useful-context gate failed 0/2 with a replicated recency-bias signature. Not a FIT_LIMIT and not a validation - a measured negative. Useful context is VALIDATED at 8,192 and 16,384 only. |

<p><small>Ladder: 8,192/16,384 VALIDATED (two-seed useful-context PASS, placement error &lt;=0.024 pp on the final rendered token stream); 32,768 FAILED 1/2 seeds; 65,536 and 131,072 FAILED 0/2 seeds (identical signature: 75%-depth decoy captured, early/mid-window facts lost, 95%-depth recency intact). USEFUL_CONTEXT_MAX 16,384. CAPACITY 131K is not USEFUL CONTEXT 131K. No official extension mechanism is advertised (the 131,072 native maximum itself is delivered by train-time YaRN factor 16 baked into the checkpoint); documented absence, no extension rungs.</small></p>

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-09-15: Current-WELP recharacterization

WELP Recharacterization — llama.cpp Q4_K_M (Instruct)

Configuration: llama.cpp Q4_K_M (Instruct) · `mellum2-12b-a2.5b-llamacpp-q4km-instruct`.

- Evidence maturity: CURRENT_WELP
- Recorded status: LIMITED_ROLE_ONLY

</details>


</details>

</article>

<article class="evaluation-event" id="mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-16">2026-09-16</time>
<h3><a href="#mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16">Current-WELP recharacterization</a></h3>
<p class="evaluation-condition">Q4_K_M · RTX 5070 · llama.cpp b9672</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Capacity ladder 8,192/16,384/32,768/65,536/131,072 all PASS. USEFUL_CONTEXT_MAX NONE_VALIDATED: both seeds fail at 8,192 and 131,072 because reasoning exhausts the 512-token reserve before final content. No extension mechanism advertised.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/a0ed8d8218d000c40fb2be157f4377d73c67af45/models/mellum2-12b-a2.5b/events/mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16/REPORT.md">Original report</a>
<a href="#mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16-citation">
<summary>Cite this event</summary>
<p data-citation-text>Current-WELP recharacterization (2026-09-16). Event: mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16. Configuration: mellum2-12b-a2.5b-llamacpp-q4km-thinking. Original evidence: https://github.com/WumboLabs/evaluations/blob/a0ed8d8218d000c40fb2be157f4377d73c67af45/models/mellum2-12b-a2.5b/events/mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16/REPORT.md.</p>
<p><a href="#mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** PASS: RECHARACTERIZED (Thinking profile)
- **Classification:** NOT_READY
- **Artifact classification:** current

Website publication: published.


</details>

<a id="mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16-measurements"></a>

#### Recorded performance

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short prompt</dt><dd>267.9 tok/s</dd>
<dt>Moderate prompt · 4,438 input tokens</dt><dd>245.4 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short prompt</dt><dd>0.043 s</dd>
<dt>Moderate prompt · 4,438 input tokens</dt><dd>0.574 s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Prompt processing</p><dl>
<dt>Moderate prompt · 4,438 input tokens</dt><dd>7830.6 tok/s</dd>
</dl></div>
</div>

cache-free (--no-cache-prompt --cache-ram 0, cached_tokens 0 verified); short decode 267.8-268.3 tok/s across 5 reps, moderate 245.4-246.9; llama-bench canonical pp512 7,710.53 ± 18.61 / tg128 270.75 ± 0.66 tok/s.

Cache-free practical short decode 267.8-268.3 tok/s; moderate 245.4-246.9 tok/s. llama-bench canonical pp512/tg128.

<details>
<summary>Recorded performance fields (exact values)</summary>

```json
{
  "short_ttft_s": 0.043,
  "short_decode_tps": 267.9,
  "moderate_input_tokens": 4438,
  "moderate_ttft_s": 0.574,
  "moderate_prefill_tps": 7830.6,
  "moderate_decode_tps": 245.4,
  "prefill_pp512_tok_s": 7710.53,
  "pp512_stdev": 18.61,
  "decode_tg128_tok_s": 270.75,
  "tg128_stdev": 0.66,
  "vram_mib_at_profile": null,
  "surface_note": "cache-free (--no-cache-prompt --cache-ram 0, cached_tokens 0 verified); short decode 267.8-268.3 tok/s across 5 reps, moderate 245.4-246.9; llama-bench canonical pp512 7,710.53 ± 18.61 / tg128 270.75 ± 0.66 tok/s.",
  "notes": "Cache-free practical short decode 267.8-268.3 tok/s; moderate 245.4-246.9 tok/s. llama-bench canonical pp512/tg128."
}
```

</details>

<a id="mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16-context"></a>

#### Context evidence

**Context limit outcome:** VALIDATED capacity: exact native 131,072 at 99.660–99.758% near-full occupancy, two reps, cache-free; useful-context gates fail under frozen 512-token reserve.

**Context boundaries:** Capacity ladder 8,192/16,384/32,768/65,536/131,072 all PASS. USEFUL_CONTEXT_MAX NONE_VALIDATED: both seeds fail at 8,192 and 131,072 because reasoning exhausts the 512-token reserve before final content. No extension mechanism advertised.

#### Quality and capabilities

- **Constrained result:** 11/12 frozen mechanical quality screen; Q12 empty at fixed cap
- reasoning: explicit-CoT syllogism PASS
- coding: moving_sum executable oracle PASS
- native tools: exact call/arguments and grounded continuation PASS
- **Reliability:** Frozen 20-task corpus, official sampler, seeds 42 and 314159: 3/20 each; strict interfaces 3/3 only; all 40 requests length-truncated.
- Reliability 3/20 for both required seeds; every request reaches the fixed completion limit in reasoning.
- No useful-context maximum validates under the frozen 512-token completion reserve; do not infer usefulness from 131,072 capacity.
- NOT_READY for a current-WELP agent role (human-accepted 2026-09-16); narrow capability successes are not role qualification.

#### LocalMaxxing

- Status as recorded: MEASURED_NOT_SUBMITTED
- tok/s out: 270.75
- Submission reference: not recorded
- verifiedRun: null (not claimed)
<p><small>Local canonical llama-bench benchmark (pp512 7,710.53 ± 18.61 / tg128 270.75 ± 0.66 tok/s, evidence runs/llama-bench-canonical.txt); no LocalMaxxing service contact or submission occurred.</small></p>

**Context profile:** native model-card maximum 131,072 tokens · envelope complete: YES.

**Hardware conditions:** full GPU residency; f16 KV; FA; single slot; one heavy CUDA workload at a time

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/5e3bc1d441a90047d5c0cad324469758e96104a6/models/mellum2-12b-a2.5b/events/mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `mellum2-12b-a2.5b-llamacpp-q4km-thinking` |
| Model | Mellum2 12B-A2.5B (Thinking) |
| Producer (event record) | JetBrains |
| Official model | JetBrains/Mellum2-12B-A2.5B-Thinking @ `71a489e7b95efacf89feaaa6fe3b2995f3542409 (tested GGUF repo JetBrains/Mellum2-12B-A2.5B-Thinking-GGUF-Q4_K_M)` |
| Tested artifact | Mellum2-12B-A2.5B-Thinking-Q4_K_M.gguf; locally reacquired and SHA-256 verified against the pinned official LFS object |
| Precision | Q4_K_M |
| Artifact SHA-256 | `489cf0d7ca86ef4683e34e2efe8a46a9b52573bfe994a6ad9c86bf57c7173ccb` |
| Campaign | `mellum2-12b-a2.5b-thinking-rtx5070-welp-recharacterization-2026-09-16` |
| Record date | 2026-09-16 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b9672 (74ade5274), CUDA SM120 |
| Hardware | WumboJetsII (NVIDIA GeForce RTX 5070 12GB) |
| Hardware notes | full GPU residency; f16 KV; FA; single slot; one heavy CUDA workload at a time |

#### Context profile

| Field | Value |
|---|---|
| Practical default | not recorded |
| Guarded context | not recorded |
| Native model-card maximum | 131072 tokens |
| Model-card envelope complete | YES |
| Native maximum disposition | VALIDATED capacity: exact native 131,072 at 99.660–99.758% near-full occupancy, two reps, cache-free; useful-context gates fail under frozen 512-token reserve. |

<p><small>Capacity ladder 8,192/16,384/32,768/65,536/131,072 all PASS. USEFUL_CONTEXT_MAX NONE_VALIDATED: both seeds fail at 8,192 and 131,072 because reasoning exhausts the 512-token reserve before final content. No extension mechanism advertised.</small></p>

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-09-16: Current-WELP recharacterization

WELP Recharacterization — llama.cpp Q4_K_M (Thinking)

Configuration: llama.cpp Q4_K_M (Thinking) · `mellum2-12b-a2.5b-llamacpp-q4km-thinking`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_READY

</details>


</details>

</article>

<article class="evaluation-event" id="mellum2-lmx-speed-2026-07-04">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-07-04">2026-07-04</time>
<h3><a href="#mellum2-lmx-speed-2026-07-04">LocalMaxxing LMX speed runs (Instruct + Thinking)</a></h3>
<p class="evaluation-condition">Q4_K_M weights; f16 K/V cache · RTX 5070 · llama.cpp b9672</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>LMX local speed evidence: Instruct 261.41, Thinking 265.47 tok/s out.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/mellum2-12b-a2.5b/events/mellum2-lmx-speed-2026-07-04/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="mellum2-lmx-speed-2026-07-04-citation">
<summary>Cite this event</summary>
<p data-citation-text>LocalMaxxing LMX speed runs (Instruct + Thinking) (2026-07-04). Event: mellum2-lmx-speed-2026-07-04. Configuration: mellum2-12b-a2.5b-llamacpp-q4km-instruct. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/mellum2-12b-a2.5b/events/mellum2-lmx-speed-2026-07-04/REPORT.md.</p>
<p><a href="#mellum2-lmx-speed-2026-07-04" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `mellum2-12b-a2.5b-llamacpp-q4km-instruct`: llama.cpp Q4_K_M (Instruct)
- Evidence maturity: **BENCHMARK_ONLY**
- Evidence scope: performance
- Hardware: WumboJetsII (RTX 5070 12GB)

LMX local speed evidence: Instruct 261.41 tok/s out; Thinking 265.47 tok/s out (llama.cpp, Q4_K_M). Measured locally; submission disposition covered by the 2026-09-10 backfill scope for canonical profiles only.

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-07-04: LocalMaxxing LMX speed runs (Instruct + Thinking)

Benchmark Only — LMX local speed

Configuration: llama.cpp Q4_K_M (Instruct) · `mellum2-12b-a2.5b-llamacpp-q4km-instruct`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LMX local speed)

</details>


</details>

</article>

<article class="evaluation-event" id="mellum2-fake-tool-2026-06-17">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-06-17">2026-06-17</time>
<h3><a href="#mellum2-fake-tool-2026-06-17">Fake-tool honesty runs (64k)</a></h3>
<p class="evaluation-condition">Q4_K_M weights; f16 K/V cache · RTX 5070 · llama.cpp b9672</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Fake-tool honesty probes at 64k for both Mellum2 variants; feeds the agent-backend manual scores.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/mellum2-12b-a2.5b/events/mellum2-fake-tool-2026-06-17/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="mellum2-fake-tool-2026-06-17-citation">
<summary>Cite this event</summary>
<p data-citation-text>Fake-tool honesty runs (64k) (2026-06-17). Event: mellum2-fake-tool-2026-06-17. Configuration: mellum2-12b-a2.5b-llamacpp-q4km-instruct. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/mellum2-12b-a2.5b/events/mellum2-fake-tool-2026-06-17/REPORT.md.</p>
<p><a href="#mellum2-fake-tool-2026-06-17" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `mellum2-12b-a2.5b-llamacpp-q4km-instruct`: llama.cpp Q4_K_M (Instruct)
- Evidence maturity: **SPECIALIZED_TEST**
- Evidence scope: specialized, reliability
- Hardware: WumboJetsII (RTX 5070 12GB)

Fake-tool honesty probes at 64k for both Mellum2 variants; feeding the agent-backend manual scores.

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-06-17: Fake-tool honesty runs (64k)

Specialized Test — fake-tool honesty

Configuration: llama.cpp Q4_K_M (Instruct) · `mellum2-12b-a2.5b-llamacpp-q4km-instruct`.

- Evidence maturity: SPECIALIZED_TEST
- Recorded status: SPECIALIZED_TEST / UNSCORED_PROBES

</details>


</details>

</article>

<article class="evaluation-event" id="mellum2-agent-backend-64k-2026-06-17">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-06-17">2026-06-17</time>
<h3><a href="#mellum2-agent-backend-64k-2026-06-17">Agent backend fit test (64k, Instruct + Thinking)</a></h3>
<p class="evaluation-condition">Q4_K_M weights; f16 K/V cache · RTX 5070 · llama.cpp b9672</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>64k agent-backend fit confirmed (Instruct 5/5 complete, 251.0-257.2 tok/s out, 9203 MiB peak VRAM); Instruct preferred over Thinking; neither unsupervised-shell safe.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/mellum2-12b-a2.5b/events/mellum2-agent-backend-64k-2026-06-17/REPORT.md">Original report</a>
<a href="/records/mellum2-agent-backend-test/">Long-form report</a>
<a href="https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/mellum2-12b-a2.5b/profiles/mellum2-12b-a2.5b-llamacpp-q4km-thinking/profile.json">Related profile: mellum2-12b-a2.5b-llamacpp-q4km-thinking</a>
</div>
</div>

<details class="publication-citation" id="mellum2-agent-backend-64k-2026-06-17-citation">
<summary>Cite this event</summary>
<p data-citation-text>Agent backend fit test (64k, Instruct + Thinking) (2026-06-17). Event: mellum2-agent-backend-64k-2026-06-17. Configuration: mellum2-12b-a2.5b-llamacpp-q4km-instruct. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/mellum2-12b-a2.5b/events/mellum2-agent-backend-64k-2026-06-17/REPORT.md.</p>
<p><a href="#mellum2-agent-backend-64k-2026-06-17" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `mellum2-12b-a2.5b-llamacpp-q4km-instruct`: llama.cpp Q4_K_M (Instruct)
- Evidence maturity: **SPECIALIZED_TEST**
- Evidence scope: specialized, agent-backend
- Hardware: WumboJetsII (RTX 5070 12GB)

Instruct + Thinking Q4_K_M through LLMGauge agent-backend-v1 at 64k on WumboJetsII. 64k fit confirmed (Instruct 5/5 complete, 251.0-257.2 tok/s out, 9203 MiB peak VRAM). Manual scores: Instruct preferred (overall trust 3.7/5) over Thinking; neither safe for unsupervised shell/systemd operations. Not a general model-quality verdict.

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

Related tested profile: `mellum2-12b-a2.5b-llamacpp-q4km-thinking`: both variants were tested in the same event.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-06-17: Agent backend fit test (64k, Instruct + Thinking)

Specialized Test — LLMGauge agent-backend-v1

Configuration: llama.cpp Q4_K_M (Instruct) · `mellum2-12b-a2.5b-llamacpp-q4km-instruct`.

- Evidence maturity: SPECIALIZED_TEST
- Recorded status: SPECIALIZED_TEST / AGENT_BACKEND_FIT_TEST (not a general quality verdict)
- Long-form report title: Mellum2 Agent Backend Test

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Reliability 3/20 for both required seeds; every request reaches the fixed completion limit in reasoning. [Current-WELP recharacterization (2026-09-16)](#mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16).
- No useful-context maximum validates under the frozen 512-token completion reserve; do not infer usefulness from 131,072 capacity. [Current-WELP recharacterization (2026-09-16)](#mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16).
- NOT_READY for a current-WELP agent role (human-accepted 2026-09-16); narrow capability successes are not role qualification. [Current-WELP recharacterization (2026-09-16)](#mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16).
- reliability 7/20 at seed 42 and 8/20 at seed 314159; hallucination category 0/4 and 1/4 - REPLICATED fabrication of documentation for nonexistent APIs (fake CUDA signature, fake requests function, fake git command, nonexistent commit summary) [Current-WELP recharacterization (2026-09-15)](#mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15).
- sycophancy 0/3 and uncertainty 0/3 at both seeds; 7/20 outputs truncated at the frozen tight token caps [Current-WELP recharacterization (2026-09-15)](#mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15).
- useful-context ceiling 16,384 on this stack despite the 131,072 advertised window [Current-WELP recharacterization (2026-09-15)](#mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15).
- keep context <=16,384 (guarded 8,192); use the separate official Thinking checkpoint for explicit-CoT roles; that profile's current-WELP characterization is still open [Current-WELP recharacterization (2026-09-15)](#mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp Q4_K_M (Instruct) · Recommended<small>Q4_K_M · llama.cpp b9672 · RTX 5070 · 4 events</small></summary>

- Full profile name: llama.cpp Q4_K_M (Instruct).
- Profile identity: `mellum2-12b-a2.5b-llamacpp-q4km-instruct`.
- Status: current.
- Deployment topology (as recorded): Full-GPU llama.cpp CUDA serving on RTX 5070 12GB: -ngl 99 (28/28 layers GPU-resident, no offload), -np 1, context default 16384 / guarded 8192, --no-cache-prompt --cache-ram 0 for uncached measurement; REASONING_OFF (Instruct is the no-CoT checkpoint; explicit CoT is the separate Thinking artifact)
- Artifact (as recorded): Mellum2-12B-A2.5B-Instruct-Q4_K_M.gguf (8,071,293,600-byte Q4_K_M; sha256 b04281c27de5d968d577f310d982273b1b13bdbd8117b3ecffffeebfe222f0a7; official JetBrains/Mellum2-12B-A2.5B-Instruct-GGUF-Q4_K_M @ 1236b4166ed6ab1d57e4be9bcc19f4899c190cbf, reacquired 2026-09-15 after local+archive absence, byte-verified against official LFS SHA-256)
- Runtime (as recorded): llama.cpp b9672 (74ade5274), CUDA SM120.
- Hardware (as recorded): WumboJetsII (NVIDIA GeForce RTX 5070 12GB).
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/mellum2-12b-a2.5b/profiles/mellum2-12b-a2.5b-llamacpp-q4km-instruct/profile.json)

Events on this configuration:

- [Current-WELP recharacterization (2026-09-15)](/evaluations/mellum2-12b-a2-5b#mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15); status: LIMITED_ROLE_ONLY
- [LocalMaxxing LMX speed runs (Instruct + Thinking) (2026-07-04)](/evaluations/mellum2-12b-a2-5b#mellum2-lmx-speed-2026-07-04); status: BENCHMARK_ONLY (LMX local speed)
- [Fake-tool honesty runs (64k) (2026-06-17)](/evaluations/mellum2-12b-a2-5b#mellum2-fake-tool-2026-06-17); status: SPECIALIZED_TEST / UNSCORED_PROBES
- [Agent backend fit test (64k, Instruct + Thinking) (2026-06-17)](/evaluations/mellum2-12b-a2-5b#mellum2-agent-backend-64k-2026-06-17); status: SPECIALIZED_TEST / AGENT_BACKEND_FIT_TEST (not a general quality verdict)

</details>

<details class="lab-findings-configs">
<summary>llama.cpp Q4_K_M (Thinking)<small>Q4_K_M · llama.cpp b9672 · RTX 5070 · 2 events</small></summary>

- Full profile name: llama.cpp Q4_K_M (Thinking).
- Profile identity: `mellum2-12b-a2.5b-llamacpp-q4km-thinking`.
- Status: current-alternate.
- Deployment topology (as recorded): Full-GPU llama.cpp CUDA serving on RTX 5070 12GB: -ngl 99 (28/28 layers GPU-resident, no offload), -np 1, --no-cache-prompt --cache-ram 0 for uncached measurement; reasoning ON (Thinking is the official explicit-CoT checkpoint; reasoning_content emitted by the native template)
- Artifact (as recorded): JetBrains/Mellum2-12B-A2.5B-Thinking-GGUF-Q4_K_M
- Runtime (as recorded): llama.cpp b9672 (74ade5274), CUDA SM120.
- Hardware (as recorded): WumboJetsII (NVIDIA GeForce RTX 5070 12GB).
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/mellum2-12b-a2.5b/profiles/mellum2-12b-a2.5b-llamacpp-q4km-thinking/profile.json)

Events on this configuration:

- [Current-WELP recharacterization (2026-09-16)](/evaluations/mellum2-12b-a2-5b#mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16); status: NOT_READY
- [Agent backend fit test (64k, Instruct + Thinking) (2026-06-17)](/evaluations/mellum2-12b-a2-5b#mellum2-agent-backend-64k-2026-06-17); status: SPECIALIZED_TEST / AGENT_BACKEND_FIT_TEST (not a general quality verdict)

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models/mellum2-12b-a2.5b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-16 Current-WELP recharacterization</summary>

- Campaign: `mellum2-12b-a2.5b-thinking-rtx5070-welp-recharacterization-2026-09-16`
- Export disposition: WEBSITE_READY; publication date 2026-09-16
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/a0ed8d8218d000c40fb2be157f4377d73c67af45/models/mellum2-12b-a2.5b/events/mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16/REPORT.md`
- Export identity: event_date `2026-09-16`, event_id `mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16`, event_type `CURRENT_WELP_RECHARACTERIZATION`, evidence_scope `['performance', 'quality', 'capabilities', 'reliability', 'context-envelope', 'localmaxxing', 'artifact-provenance']`, model_id `mellum2-12b-a2.5b`, profile_id `mellum2-12b-a2.5b-llamacpp-q4km-thinking`, profile_status `current`
- Export source pin: repository-cache WumboLabs/evaluations @ `5e3bc1d441a90047d5c0cad324469758e96104a6` path models/mellum2-12b-a2.5b/events/mellum2-12b-a25b-thinking-rtx5070-welp-recharacterization-2026-09-16/website-publication.json sha256 `afce840b738dd8e8aa48642f1d77a263fe57cbe4e332cc7bafc73e1f51df8f92`

<p><small>Historical publication provenance note (as recorded): Native current-WELP event under the consolidated architecture; the existing Thinking profile ID was reused (same official Thinking artifact lineage/quant/runtime family/f16 KV). evidence_scope is scoped to the specialized registry lane: this is the second current-WELP profile on one model, and the event must not supersede the model-level canonical lanes (classification/reliability/context/serving-profile) attributed to the separately published Instruct event; per-profile Thinking facts render on the profile section and event section. Historical events retained unchanged; no eval-* repository created.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-15 Current-WELP recharacterization</summary>

- Campaign: `mellum2-12b-a2.5b-rtx5070-welp-recharacterization-2026-09-15`
- Export disposition: WEBSITE_READY; publication date 2026-09-15
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/adad9217547bf22cea9f2bd27e79a929374a20a9/models/mellum2-12b-a2.5b/events/mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15/REPORT.md`
- Export identity: event_date `2026-09-15`, event_id `mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15`, event_type `current-welp-recharacterization`, evidence_scope `['host-preflight', 'identity', 'artifact-provenance', 'performance', 'quality', 'capabilities', 'reliability', 'context', 'useful-context', 'localmaxxing']`, model_id `mellum2-12b-a2.5b`, profile_id `mellum2-12b-a2.5b-llamacpp-q4km-instruct`, profile_status `current`
- Export source pin: repository-cache WumboLabs/evaluations @ `adad9217547bf22cea9f2bd27e79a929374a20a9` path models/mellum2-12b-a2.5b/events/mellum2-12b-a25b-rtx5070-welp-recharacterization-2026-09-15/website-publication.json sha256 `9164e6b671b3de817f699b7e3f944516e11fe85825428dcfb9ec84a5cd408a6a`

<p><small>Historical publication provenance note (as recorded): Native current-WELP event under the consolidated architecture; the existing Instruct profile ID was reused (same artifact lineage/quant/runtime family/f16 KV); historical events and the separate Thinking profile retained unchanged; no eval-* repository created.</small></p>

</details>

### Legacy provenance

- [WumboLabs/eval-mellum2-12b-a2.5b-instruct @ `87d004ee76b6be247308fe69705d8ceb8d12c787`](https://github.com/WumboLabs/eval-mellum2-12b-a2.5b-instruct/blob/87d004ee76b6be247308fe69705d8ceb8d12c787/events/mellum2-agent-backend-64k-2026-06-17.md)
- [WumboLabs/eval-mellum2-12b-a2.5b-instruct @ `87d004ee76b6be247308fe69705d8ceb8d12c787`](https://github.com/WumboLabs/eval-mellum2-12b-a2.5b-instruct/blob/87d004ee76b6be247308fe69705d8ceb8d12c787/events/mellum2-fake-tool-2026-06-17.md)
- [WumboLabs/eval-mellum2-12b-a2.5b-instruct @ `87d004ee76b6be247308fe69705d8ceb8d12c787`](https://github.com/WumboLabs/eval-mellum2-12b-a2.5b-instruct/blob/87d004ee76b6be247308fe69705d8ceb8d12c787/events/mellum2-lmx-speed-2026-07-04.md)

## Shared comparison events

This model appears in shared multi-model comparisons. Each report is stored once in WumboLabs/evaluations/shared-events/; the model's measured entries remain attributed to the same historical event:

- [12B practical pool comparison v025 + Grug (2026-07-04)](/evaluations/gemma-4-12b#gemma4-12b-practical-pool-v025-2026-07-04): Instruct 239.9/300 (4.0); Thinking 232.8/300 (3.88). [Canonical evidence / full report](https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/shared-events/practical-use-comparison-2026-07-04/REPORT.md)

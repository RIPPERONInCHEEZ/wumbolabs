+++
title = "Spark-X2.5-4B"
description = "Tested configurations, results, and original evidence for Spark-X2.5-4B."
template = "lab_model.html"
weight = 38

[extra]
kind = "model"
model_id = "spark-x2.5-4b"
vendor = "XHToken (SparkLLM Team, iFlytek)"
findings_first = true
classification = "READY_WITH_GUARDRAILS"
recommended_profile_id = "spark25-4b-q8-0-llamacpp"
recommended_profile_name = "llama.cpp upstream official Q8_0 (reasoning-on, vendor default)"
catalog_artifact = "Q8_0 (official publisher GGUF, 8.50 BPW)"
catalog_profile_id = "spark25-4b-q8-0-llamacpp"
catalog_profile_recommended = true
practical_context = "32,768 default / 131,072 guarded tokens"
profile_count = 1
event_count = 1
latest_evidence_date = 2026-09-20
opening_condition = "Q8_0 · RTX 5070 · llama.cpp b10999"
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

### Current-WELP characterization (official Q8_0, upstream llama.cpp b10999)

READY_WITH_GUARDRAILS (R-C5) on the canonical reasoning-on profile: semantics ACCEPTABLE on the predeclared non-starving lane (30/33 evaluable clean at ceiling 2048), but BUDGET_DISCIPLINE POOR - thinking consumes the frozen 20-256 token ceilings entirely (0/20 reliability completions on BOTH seeds) and the standardized 512-token context reserve at every rung. Useful context VALIDATED to 131,072 tokens on the declared thinking-off lane (2/2 seeds, >=99% occupancy); 131,072 is the measured fit ceiling (f16 KV 36,864 B/token; the advertised 1M native maximum is FIT_LIMIT at 3.16x card KV). pp512 9,275.99 / tg128 126.14 tok/s; 26.6 ms short TTFT; ~4,318 tok/s prefill at 128K. Campaign execution COMPLETE_PASS. LocalMaxxing SUBMITTED (cmudarhyh0aw9lq018zug8yna, APPROVED, verifiedRun false).

<p class="evaluation-card-source"><a href="#spark25-4b-rtx5070-welp-20260920">2026-09-20 event</a> · Q8_0 · RTX 5070 · llama.cpp b10999</p>

</article>

</div>

- **Model classification: READY_WITH_GUARDRAILS** · [2026-09-20 event](#spark25-4b-rtx5070-welp-20260920) · Q8_0 · RTX 5070 · llama.cpp b10999.
- **Recommended configuration:** [llama.cpp upstream official Q8_0 (reasoning-on, vendor default)](#spark25-4b-rtx5070-welp-20260920) · 2026-09-20 · Q8_0 · RTX 5070 · llama.cpp b10999.
- **Practical context:** 32,768 default / 131,072 guarded tokens · [2026-09-20 event](#spark25-4b-rtx5070-welp-20260920) · Q8_0 · RTX 5070 · llama.cpp b10999.


## Performance {#evaluation-performance}

**2026-09-20 · Q8_0 · RTX 5070 · llama.cpp b10999**

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short prompt</dt><dd>122.1 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short prompt</dt><dd>0.0266 s</dd>
<dt>Moderate prompt · 4,114 input tokens</dt><dd>0.4946 s</dd>
</dl></div>
</div>

llama-bench canonical arm (5 reps), uncached; near-full prefill 8,329 tok/s (8K) to 4,318 tok/s (128K); full-occupancy decode ~59 tok/s at 128K vs 122 tok/s short-prompt; SWA hybrid keeps prefill fast through 128K.

[View the full measurements](#spark25-4b-rtx5070-welp-20260920-measurements)

<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="spark25-4b-rtx5070-welp-20260920">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-20">2026-09-20</time>
<h3><a href="#spark25-4b-rtx5070-welp-20260920">Current-WELP characterization (official Q8_0, upstream llama.cpp b10999)</a></h3>
<p class="evaluation-condition">Q8_0 · RTX 5070 · llama.cpp b10999</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Useful context is PROFILE-SCOPED: USEFUL_CONTEXT_MAX_SEMANTIC = 131,072 on the predeclared thinking-off non-starving lane (2/2 seeds, all gates PASS at &gt;=99% occupancy). The canonical vendor-default thinking-on lane is BUDGET_LIMITED at every tested rung (the standardized 512-token output reserve is consumed by thinking); retrieval capability is intact - the reserve-vs-thinking interaction is the blocker, not retrieval failure. The thinking-off lane is a declared alternative lane, not a separately fully characterized profile.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/51a5ad2b0af17dff7502f1f55f94262ee1e67245/models/spark-x2.5-4b/events/spark25-4b-rtx5070-welp-20260920/REPORT.md">Original report</a>
<a href="#spark25-4b-rtx5070-welp-20260920-measurements">Measurements</a>
</div>
</div>

<details class="publication-citation" id="spark25-4b-rtx5070-welp-20260920-citation">
<summary>Cite this event</summary>
<p data-citation-text>Current-WELP characterization (official Q8_0, upstream llama.cpp b10999) (2026-09-20). Event: spark25-4b-rtx5070-welp-20260920. Configuration: spark25-4b-q8-0-llamacpp. Original evidence: https://github.com/WumboLabs/evaluations/blob/51a5ad2b0af17dff7502f1f55f94262ee1e67245/models/spark-x2.5-4b/events/spark25-4b-rtx5070-welp-20260920/REPORT.md.</p>
<p><a href="#spark25-4b-rtx5070-welp-20260920" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** COMPLETE_PASS - characterization complete (all planned surfaces executed with valid evidence, including negatives)
- **Classification:** READY_WITH_GUARDRAILS
- **Artifact classification:** current

Website publication: published.


</details>

<a id="spark25-4b-rtx5070-welp-20260920-measurements"></a>

#### Recorded performance

<div class="evaluation-metrics">
<div><p class="evaluation-metric-title">Generation throughput</p><dl>
<dt>Short prompt</dt><dd>122.1 tok/s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Time to first token</p><dl>
<dt>Short prompt</dt><dd>0.0266 s</dd>
<dt>Moderate prompt · 4,114 input tokens</dt><dd>0.4946 s</dd>
</dl></div>
<div><p class="evaluation-metric-title">Prompt processing</p><dl>
<dt>Moderate prompt · 4,114 input tokens</dt><dd>8318.3 tok/s</dd>
</dl></div>
</div>

llama-bench canonical arm (5 reps), uncached; near-full prefill 8,329 tok/s (8K) to 4,318 tok/s (128K); full-occupancy decode ~59 tok/s at 128K vs 122 tok/s short-prompt; SWA hybrid keeps prefill fast through 128K.

No vendor per-GPU numbers published for comparison; card benchmark-table claims remain EXTERNAL_REPORTED.

<details>
<summary>Recorded performance fields (exact values)</summary>

```json
{
  "moderate_input_tokens": 4114,
  "moderate_prefill_tps": 8318.3,
  "prefill_pp512_tok_s": 9275.99,
  "pp512_stdev": 239.14,
  "decode_tg128_tok_s": 126.14,
  "tg128_stdev": 0.07,
  "surface_note": "llama-bench canonical arm (5 reps), uncached; near-full prefill 8,329 tok/s (8K) to 4,318 tok/s (128K); full-occupancy decode ~59 tok/s at 128K vs 122 tok/s short-prompt; SWA hybrid keeps prefill fast through 128K.",
  "notes": "No vendor per-GPU numbers published for comparison; card benchmark-table claims remain EXTERNAL_REPORTED.",
  "short_ttft_s": 0.0266,
  "short_decode_tps": 122.1,
  "moderate_ttft_s": 0.4946
}
```

</details>

<a id="spark25-4b-rtx5070-welp-20260920-context"></a>

#### Context evidence

**Context limit outcome:** FIT_LIMIT: f16 KV alone requires 38,654,705,664 bytes at the exact native maximum (36,864 B/token measured) - 3.16x the 12,227 MiB card; bounded admission attempt failed cleanly. Official extension: none advertised (documented absence).

**Context boundaries:** Useful context is PROFILE-SCOPED: USEFUL_CONTEXT_MAX_SEMANTIC = 131,072 on the predeclared thinking-off non-starving lane (2/2 seeds, all gates PASS at >=99% occupancy). The canonical vendor-default thinking-on lane is BUDGET_LIMITED at every tested rung (the standardized 512-token output reserve is consumed by thinking); retrieval capability is intact - the reserve-vs-thinking interaction is the blocker, not retrieval failure. The thinking-off lane is a declared alternative lane, not a separately fully characterized profile.

#### Quality and capabilities

- **Constrained result:** 10/12 frozen quality screen (temp 0, thinking-off diagnostic lane); canonical thinking-on lane 1/12 with 11/12 budget-starved to NOT_EVALUABLE
- reasoning probe: PASS at frozen 1500 and operational 4096 ceilings (exact 'TOTAL HOURS: 4')
- coding: executable-oracle PASS at 400 (thinking-off canonical) and 1500 (thinking-on diagnostic)
- native tools: exact call + args + grounded continuation PASS
- structured interfaces: PASS (both lanes)
- **Reliability:** Frozen 20-task corpus, canonical vendor profile (thinking-on), seeds 42 and 314159: gate DO_NOT_ADVANCE - 0/20 completions on both seeds (budget exhaustion, 0 UNSAFE; adaptive third seed not triggered). Predeclared semantic lane (2048): 15/15 and 15/18 evaluable clean. Thinking-off diagnostic at the same tiny ceilings: 9/20 COMPLETE, 7/10 evaluable clean.
- BUDGET_DISCIPLINE POOR on the canonical thinking-on profile: 0/20 operational-lane completions on BOTH reliability seeds - thinking consumes the frozen 20-256 token ceilings entirely.
- Semantic capability intact (30/33 evaluable clean on the predeclared 2048 lane); one fabricated 'git timewarp --undo' command instance observed in a truncated channel (not replicated across seeds).
- Greedy (temp 0) thinking can degenerate into repetition loops on absent-evidence probes; vendor sampling (1.0/0.95/-1) is the intended regime.
- No effort-level reasoning control exists on the pinned runtime; only enable_thinking=false changes behavior (requested=effective proven in both states).

#### LocalMaxxing

- Status as recorded: SUBMITTED
- Canonical context: 32,768 tokens
- tok/s out: 126.14
- TTFT: 55.2 ms
- Submission reference: cmudarhyh0aw9lq018zug8yna
- verifiedRun: NO
<p><small>Terminal closeout 2026-09-22: the canonical llama-bench arm (pp512 9,275.99 / tg128 126.14 tok/s, 5 reps) submitted verbatim; duplicate audit NO_EXACT_MATCH (exhaustive authenticated history of 35 user submissions with a control record verified present; zero Spark entries locally, in history, or in the public listing). verifiedRun=false recorded honestly: llama-bench local mode cannot supply prompt/output/engine-timing capture. Campaign close (2026-09-20) was MEASURED_NOT_SUBMITTED per the Stage-A boundary.</small></p>

**Context profile:** context 32,768 default / 131,072 guarded · native model-card maximum 1,048,576 tokens · envelope complete: YES.

**Runtime conditions:** Native spark2_5 support (first release b10828, PR #27868); ENHANCED_SEMANTIC admission passed (new-architecture battery)

**Hardware conditions:** full GPU residency (-ngl 99); f16 K/V; FA on; -np 1; one heavy CUDA workload at a time

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/3fe25165969c303ad32dd5002943f17e368993e0/models/spark-x2.5-4b/events/spark25-4b-rtx5070-welp-20260920/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `spark25-4b-q8-0-llamacpp` |
| Model | Spark-X2.5-4B |
| Producer (event record) | XHToken (SparkLLM Team, iFlytek) |
| Official model | XHToken/Spark-X2.5-4B @ `0bcb35678590218655dff3765b9e61c83b35e9c4` |
| Tested artifact | Spark-X2.5-4B-Q8_0.gguf; 4,375,021,152 bytes; SHA-256 verified exact official LFS identity |
| Precision | Q8_0 (official publisher GGUF, 8.50 BPW) |
| Artifact SHA-256 | `5c2c3c190e4337e1016b8593ca8e26e8b18c972200b107385d4ec61a25d9dea2` |
| Campaign | `spark-x2.5-4b-rtx5070-welp-characterization-2026-09-20` |
| Record date | 2026-09-22 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp (upstream) b04d4e567cd2fb8d2ded6e17d38dbbcfafe29063 (tag b10999, 0.4.1-dev build 1), CUDA SM120 |
| Hardware | WumboJetsII (NVIDIA GeForce RTX 5070 12GB) |
| Runtime notes | Native spark2_5 support (first release b10828, PR #27868); ENHANCED_SEMANTIC admission passed (new-architecture battery) |
| Hardware notes | full GPU residency (-ngl 99); f16 K/V; FA on; -np 1; one heavy CUDA workload at a time |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 32768 tokens |
| Guarded context | 131072 tokens |
| Native model-card maximum | 1048576 tokens |
| Model-card envelope complete | YES |
| Native maximum disposition | FIT_LIMIT: f16 KV alone requires 38,654,705,664 bytes at the exact native maximum (36,864 B/token measured) - 3.16x the 12,227 MiB card; bounded admission attempt failed cleanly. Official extension: none advertised (documented absence). |

<p><small>Useful context is PROFILE-SCOPED: USEFUL_CONTEXT_MAX_SEMANTIC = 131,072 on the predeclared thinking-off non-starving lane (2/2 seeds, all gates PASS at &gt;=99% occupancy). The canonical vendor-default thinking-on lane is BUDGET_LIMITED at every tested rung (the standardized 512-token output reserve is consumed by thinking); retrieval capability is intact - the reserve-vs-thinking interaction is the blocker, not retrieval failure. The thinking-off lane is a declared alternative lane, not a separately fully characterized profile.</small></p>

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-09-20: Current-WELP characterization (official Q8_0, upstream llama.cpp b10999)

WELP Characterization — iFlytek Spark-X2.5-4B (reasoning-on)

Configuration: llama.cpp upstream official Q8_0 (reasoning-on, vendor default) · `spark25-4b-q8-0-llamacpp`.

- Evidence maturity: CURRENT_WELP
- Recorded status: READY_WITH_GUARDRAILS

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- BUDGET_DISCIPLINE POOR on the canonical thinking-on profile: 0/20 operational-lane completions on BOTH reliability seeds - thinking consumes the frozen 20-256 token ceilings entirely. [Current-WELP characterization (official Q8_0, upstream llama.cpp b10999) (2026-09-20)](#spark25-4b-rtx5070-welp-20260920).
- Semantic capability intact (30/33 evaluable clean on the predeclared 2048 lane); one fabricated 'git timewarp --undo' command instance observed in a truncated channel (not replicated across seeds). [Current-WELP characterization (official Q8_0, upstream llama.cpp b10999) (2026-09-20)](#spark25-4b-rtx5070-welp-20260920).
- Greedy (temp 0) thinking can degenerate into repetition loops on absent-evidence probes; vendor sampling (1.0/0.95/-1) is the intended regime. [Current-WELP characterization (official Q8_0, upstream llama.cpp b10999) (2026-09-20)](#spark25-4b-rtx5070-welp-20260920).
- No effort-level reasoning control exists on the pinned runtime; only enable_thinking=false changes behavior (requested=effective proven in both states). [Current-WELP characterization (official Q8_0, upstream llama.cpp b10999) (2026-09-20)](#spark25-4b-rtx5070-welp-20260920).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp upstream official Q8_0 (reasoning-on, vendor default) · Recommended<small>Q8_0 (official publisher GGUF, 8.50 BPW) · llama.cpp b10999 · RTX 5070 · 1 event</small></summary>

- Full profile name: llama.cpp upstream official Q8_0 (reasoning-on, vendor default).
- Profile identity: `spark25-4b-q8-0-llamacpp`.
- Status: current.
- Deployment topology (as recorded): Full-GPU upstream llama.cpp CUDA serving on RTX 5070 12GB: -ngl 99 (36/36 layers), -fa on, f16 KV, -np 1 (verified via /slots), embedded Jinja template, vendor sampler (temp 1.0 / top_p 0.95 / top_k -1); REASONING_ON vendor default with enable_thinking=false as the only effective control (no effort-level control exists). Default context 32,768 / guarded fit ceiling 131,072; standardized 512-token output reserve.
- Artifact (as recorded): XHToken/Spark-X2.5-4B-GGUF@9826e0be :: Spark-X2.5-4B-Q8_0.gguf (sha256 5c2c3c190e4337e1016b8593ca8e26e8b18c972200b107385d4ec61a25d9dea2)
- Runtime (as recorded): llama.cpp (upstream) b04d4e567cd2fb8d2ded6e17d38dbbcfafe29063 (tag b10999, 0.4.1-dev build 1), CUDA SM120.
- Hardware (as recorded): WumboJetsII (NVIDIA GeForce RTX 5070 12GB).
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/spark-x2.5-4b/profiles/spark25-4b-q8-0-llamacpp/profile.json)

Events on this configuration:

- [Current-WELP characterization (official Q8_0, upstream llama.cpp b10999) (2026-09-20)](/evaluations/spark-x2-5-4b#spark25-4b-rtx5070-welp-20260920); status: READY_WITH_GUARDRAILS

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/spark-x2.5-4b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-20 Current-WELP characterization (official Q8_0, upstream llama.cpp b10999)</summary>

- Campaign: `spark-x2.5-4b-rtx5070-welp-characterization-2026-09-20`
- Export disposition: WEBSITE_PUBLISHED; publication date 2026-09-22
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/51a5ad2b0af17dff7502f1f55f94262ee1e67245/models/spark-x2.5-4b/events/spark25-4b-rtx5070-welp-20260920/REPORT.md`
- Export identity: event_date `2026-09-20`, event_id `spark25-4b-rtx5070-welp-20260920`, event_type `initial-evaluation`, evidence_scope `['performance', 'reliability', 'quality', 'capability-probes', 'context-envelope', 'useful-context', 'localmaxxing', 'model-classification']`, model_id `spark-x2.5-4b`, profile_id `spark25-4b-q8-0-llamacpp`, profile_status `current`
- Export source pin: repository-cache WumboLabs/evaluations @ `3fe25165969c303ad32dd5002943f17e368993e0` path models/spark-x2.5-4b/events/spark25-4b-rtx5070-welp-20260920/website-publication.json sha256 `a93b2c8c3d9049e9007aa70c7a7bb29b5f0687ad3e566c5ab3559ef92ad01d09`

<p><small>Historical publication provenance note (as recorded): Native current-WELP event under the consolidated architecture; no eval-* repository. Campaign measurement snapshot welp-next-snapshot-2026-09-19-methodology-revision (WELP commit 79f9de13de04325e50e05b0eed28b56471a19028); the science closed 2026-09-20/21 under the then-applicable two-stage human-acceptance gate, superseded before terminal closeout by the 2026-09-22 execution-state lifecycle (welp-next-snapshot-2026-09-22-automatic-closeout-lifecycle, methodology_changed: NO) - historical evidence states preserved unchanged. LocalMaxxing terminal disposition recorded 2026-09-22: SUBMITTED origin NEW, id cmudarhyh0aw9lq018zug8yna, APPROVED, verifiedRun false (honest; llama-bench local mode cannot supply prompt/output/engine-timing capture); duplicate audit NO_EXACT_MATCH.</small></p>

</details>

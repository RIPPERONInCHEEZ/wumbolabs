+++
title = "Granite 4.2 8B"
description = "Tested configurations, results, and original evidence for Granite 4.2 8B."
template = "lab_model.html"
weight = 37

[extra]
kind = "model"
model_id = "granite-4.2-8b"
vendor = "IBM (ibm-granite)"
findings_first = true
classification = "NOT_READY"
recommended_profile_id = "granite-4.2-8b-q4-k-m-llamacpp-b10999-rtx5070-deployment"
recommended_profile_name = "llama.cpp official Q4_K_M (reasoning-on, deployment sampler, 32K)"
catalog_artifact = "Q4_K_M official publisher GGUF"
catalog_profile_id = "granite-4.2-8b-q4-k-m-llamacpp-b10999-rtx5070-deployment"
catalog_profile_recommended = true
profile_count = 1
event_count = 1
latest_evidence_date = 2026-09-24
opening_condition = "Q4_K_M official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999"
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

### First published evaluation via linked completion of the methodology-repair predecessor (official Q4_K_M, upstream llama.cpp b10999)

NOT_READY (R-C3) with campaign execution COMPLETE_PASS: the first WELP stabilization-cohort campaign to complete cleanly. The predecessor stopped because the frozen methodology could not classify the outcome. An execution-valid Controlled Context cell exhausted its full 8,192-token reserve inside reasoning and emitted no visible answer. The repaired methodology represents it as a measured budget-limited cell (semantic NOT_EVALUABLE, never a semantic failure); raw evidence reused byte-identically, no inference rerun. Coverage COMPLETE 8/8; practical rung 32,768 VALIDATED both lanes; useful context 32,768 both lanes; dimensions ACCEPTABLE/GOOD/VALIDATED/CLEAN with a replicated semantic-lane fabrication guardrail (R7 FAIL, DO_NOT_ADVANCE). LocalMaxxing SUBMITTED (new record). Isolated blinded agent adjudications, not independent human review.

<p class="evaluation-card-source"><a href="#granite-42-8b-rtx5070-welp-context-completion-20260924">2026-09-24 event</a> · Q4_K_M official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999</p>

</article>

</div>

- **Model classification: NOT_READY** · [2026-09-24 event](#granite-42-8b-rtx5070-welp-context-completion-20260924) · Q4_K_M official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999.
- **Recommended configuration:** [llama.cpp official Q4_K_M (reasoning-on, deployment sampler, 32K)](#granite-42-8b-rtx5070-welp-context-completion-20260924) · 2026-09-24 · Q4_K_M official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999.


<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="granite-42-8b-rtx5070-welp-context-completion-20260924">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-24">2026-09-24</time>
<h3><a href="#granite-42-8b-rtx5070-welp-context-completion-20260924">First published evaluation via linked completion of the methodology-repair predecessor (official Q4_K_M, upstream llama.cpp b10999)</a></h3>
<p class="evaluation-condition">Q4_K_M official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>NOT_READY (R-C3) with campaign execution COMPLETE_PASS: the first WELP stabilization-cohort campaign to complete cleanly. The predecessor stopped because the frozen methodology could not classify the outcome. An execution-valid Controlled Context cell exhausted its full 8,192-token reserve inside reasoning and emitted no visible answer. The repaired methodology represents it as a measured budget-limited cell (semantic NOT_EVALUABLE, never a semantic failure); raw evidence reused byte-identically, no inference rerun. Coverage COMPLETE 8/8; practical rung 32,768 VALIDATED both lanes; useful context 32,768 both lanes; dimensions ACCEPTABLE/GOOD/VALIDATED/CLEAN with a replicated semantic-lane fabrication guardrail (R7 FAIL, DO_NOT_ADVANCE). LocalMaxxing SUBMITTED (new record). Isolated blinded agent adjudications, not independent human review.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/adcfa178b6dd9b52eede2c433ffc691dbcd26941/models/granite-4.2-8b/events/granite-42-8b-rtx5070-welp-context-completion-20260924/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="granite-42-8b-rtx5070-welp-context-completion-20260924-citation">
<summary>Cite this event</summary>
<p data-citation-text>First published evaluation via linked completion of the methodology-repair predecessor (official Q4_K_M, upstream llama.cpp b10999) (2026-09-24). Event: granite-42-8b-rtx5070-welp-context-completion-20260924. Configuration: granite-4.2-8b-q4-k-m-llamacpp-b10999-rtx5070-deployment. Original evidence: https://github.com/WumboLabs/evaluations/blob/adcfa178b6dd9b52eede2c433ffc691dbcd26941/models/granite-4.2-8b/events/granite-42-8b-rtx5070-welp-context-completion-20260924/REPORT.md.</p>
<p><a href="#granite-42-8b-rtx5070-welp-context-completion-20260924" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** COMPLETE_PASS
- **Classification:** not recorded

Website publication: published.


</details>

#### Quality and capabilities


#### LocalMaxxing

- Status as recorded: SUBMITTED
- Submission reference: not recorded
- verifiedRun: null (not claimed)
<p><small>SUBMITTED/NEW, service record cmug9qe0i0d5wlq01lep45uua (APPROVED, verifiedRun false)</small></p>

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/250afdf042677d8c6dc19275c357ad0f5a2b870a/models/granite-4.2-8b/events/granite-42-8b-rtx5070-welp-context-completion-20260924/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `granite-4.2-8b-q4-k-m-llamacpp-b10999-rtx5070-deployment` |
| Model | Granite 4.2 8B |
| Producer (model catalog) | IBM (ibm-granite) |
| Tested artifact | not recorded |
| Precision | not recorded |
| Artifact SHA-256 | `16a9369d0805f80b7377d25d87f937a90c05dc04ad79173a52001e42c9aab311` |
| Campaign | `granite-4.2-8b-rtx5070-welp-context-outcome-completion-2026-09-24` |
| Record date | 2026-09-24 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b10999 |
| Runtime tag | `b10999` |
| Runtime commit | `b04d4e567cd2fb8d2ded6e17d38dbbcfafe29063` |
| Runtime build | `build-cuda-sm120` |
| Hardware | NVIDIA GeForce RTX 5070 12 GB |

#### Context profile

| Field | Value |
|---|---|
| Practical default | not recorded |
| Guarded context | not recorded |
| Native model-card maximum | not recorded |
| Model-card envelope complete | not recorded |
| Native maximum disposition | not recorded |

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-09-24: First published evaluation via linked completion of the methodology-repair predecessor (official Q4_K_M, upstream llama.cpp b10999)

WELP Initial Evaluation — IBM Granite 4.2 8B (reasoning-on)

Configuration: llama.cpp official Q4_K_M (reasoning-on, deployment sampler, 32K) · `granite-4.2-8b-q4-k-m-llamacpp-b10999-rtx5070-deployment`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_READY
- Methodology snapshot: `welp-next-snapshot-2026-09-24-context-outcome-repair`
- WELP commit: `ead28bde1ea9bce20cec6b3930125016068a8bbc`

</details>


</details>

</article>

</div>

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp official Q4_K_M (reasoning-on, deployment sampler, 32K) · Recommended<small>Q4_K_M official publisher GGUF · llama.cpp b10999 · RTX 5070 · 1 event</small></summary>

- Full profile name: llama.cpp official Q4_K_M (reasoning-on, deployment sampler, 32K).
- Profile identity: `granite-4.2-8b-q4-k-m-llamacpp-b10999-rtx5070-deployment`.
- Status: current.
- Deployment topology (as recorded): Full-GPU upstream llama.cpp CUDA serving on RTX 5070 12GB: -ngl 99 (40/40 layers), -fa on, f16 KV, -np 1, embedded GGUF Jinja template, DEPLOYMENT sampler (temp 0.2 / top_k 80 / top_p 1.0 / repeat_penalty 1.05); effective reasoning ON (built-in thinking; OFF control proven effective but not the campaign profile). Default context 32,768 / native exact 131,072; uncached scientific arms via --cache-ram 0 --no-cache-prompt --slot-prompt-similarity 0 with cache_prompt:false (proven by repeated-prompt probe). Publisher sampler (temp 1.0 / top_p 0.95) measured as a matched comparison, never pooled.
- Artifact (as recorded): ibm-granite/granite-4.2-8b-GGUF@93f3f6a8 :: granite-4.2-8b-Q4_K_M.gguf (sha256 16a9369d0805f80b7377d25d87f937a90c05dc04ad79173a52001e42c9aab311)
- Runtime (as recorded): llama.cpp b10999.
- Hardware (as recorded): NVIDIA GeForce RTX 5070 12 GB.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/granite-4.2-8b/profiles/granite-4.2-8b-q4-k-m-llamacpp-b10999-rtx5070-deployment/profile.json)

Events on this configuration:

- [First published evaluation via linked completion of the methodology-repair predecessor (official Q4_K_M, upstream llama.cpp b10999) (2026-09-24)](/evaluations/granite-4-2-8b#granite-42-8b-rtx5070-welp-context-completion-20260924); status: NOT_READY

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/granite-4.2-8b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-24 First published evaluation via linked completion of the methodology-repair predecessor (official Q4_K_M, upstream llama.cpp b10999)</summary>

- Campaign: `granite-4.2-8b-rtx5070-welp-context-outcome-completion-2026-09-24`
- Export disposition: WEBSITE_PUBLISHED; publication date 2026-09-24
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/adcfa178b6dd9b52eede2c433ffc691dbcd26941/models/granite-4.2-8b/events/granite-42-8b-rtx5070-welp-context-completion-20260924/REPORT.md`
- Export identity: event_date `2026-09-24`, event_id `granite-42-8b-rtx5070-welp-context-completion-20260924`, event_type `initial-evaluation`, model_id `granite-4.2-8b`, predecessor_campaign `granite-4.2-8b-rtx5070-welp-characterization-2026-09-24`, profile_id `granite-4.2-8b-q4-k-m-llamacpp-b10999-rtx5070-deployment`, profile_status `current`
- Export source pin: repository-cache WumboLabs/evaluations @ `250afdf042677d8c6dc19275c357ad0f5a2b870a` path models/granite-4.2-8b/events/granite-42-8b-rtx5070-welp-context-completion-20260924/website-publication.json sha256 `978d09e20e166ff7ecec559a1b10a5a7d3de10292aa663ac3e6ce6e018cced1b`

<p><small>Historical publication provenance note (as recorded): Native current-WELP linked completion event under the consolidated architecture. The retained COMPLETE_WITH_GAPS predecessor campaign is preserved unchanged and unpublished; every raw evidence file is reused byte-identically (size + SHA-256 verified); only the answerless context cell&#x27;s disposition/outcome is re-derived from original raw bytes under welp-context 0.3.0-draft.</small></p>

</details>

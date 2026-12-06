+++
title = "Ling 3.0 Tiny"
description = "Tested configurations, results, and original evidence for Ling 3.0 Tiny."
template = "lab_model.html"
weight = 35

[extra]
kind = "model"
model_id = "ling-3.0-tiny"
vendor = "inclusionAI (Ant Group)"
findings_first = true
classification = "NOT_READY"
recommended_profile_id = "ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment"
recommended_profile_name = "llama.cpp official Q8_0 (Reasoning On, deployment sampler, 32K)"
catalog_artifact = "Q8_0 official publisher GGUF"
catalog_profile_id = "ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment"
catalog_profile_recommended = true
profile_count = 2
event_count = 4
latest_evidence_date = 2026-09-25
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

### Reasoning On classification re-derived under the 2026-09-25 reasoning-profiles snapshot from retained hash-bound evidence (no new inference)

NOT_READY (R-C3), re-derived (not grandfathered) by harness/bundle.py from the retained, hash-bound Reasoning On evidence of event ling-3-0-tiny-rtx5070-welp-characterization-20260924: SEMANTIC=WEAK (reasoning starvation, 14/40 semantic truncations) / BUDGET=GOOD / CONTEXT=VALIDATED (useful-context max 262144 with measured seed-dependent dips at 128K-192K) / INTEGRATION=CLEAN. Publisher/default profile of reasoning group ling-3-0-tiny-reasoning-profiles; sibling Reasoning Off event characterizes the effective enable_thinking=false deployment. Profile verdicts are never averaged.

<p class="evaluation-card-source"><a href="#ling-3-0-tiny-rtx5070-welp-reasoning-on-20260925">2026-09-25 event</a> · Q8_0 official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999</p>

</article>

</div>

- **Model classification: NOT_READY** · [2026-09-25 event](#ling-3-0-tiny-rtx5070-welp-reasoning-on-20260925) · Q8_0 official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999.
- **Recommended configuration:** [llama.cpp official Q8_0 (Reasoning On, deployment sampler, 32K)](#ling-3-0-tiny-rtx5070-welp-reasoning-on-20260925) · 2026-09-25 · Q8_0 official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999.


<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="ling-3-0-tiny-rtx5070-welp-reasoning-on-20260925">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-25">2026-09-25</time>
<h3><a href="#ling-3-0-tiny-rtx5070-welp-reasoning-on-20260925">Reasoning On classification re-derived under the 2026-09-25 reasoning-profiles snapshot from retained hash-bound evidence (no new inference)</a></h3>
<p class="evaluation-condition">Q8_0 official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>NOT_READY (R-C3), re-derived (not grandfathered) by harness/bundle.py from the retained, hash-bound Reasoning On evidence of event ling-3-0-tiny-rtx5070-welp-characterization-20260924: SEMANTIC=WEAK (reasoning starvation, 14/40 semantic truncations) / BUDGET=GOOD / CONTEXT=VALIDATED (useful-context max 262144 with measured seed-dependent dips at 128K-192K) / INTEGRATION=CLEAN. Publisher/default profile of reasoning group ling-3-0-tiny-reasoning-profiles; sibling Reasoning Off event characterizes the effective enable_thinking=false deployment. Profile verdicts are never averaged.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/a5717d2fecc21184da6dfa20d973fb8e4fbca0e4/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-reasoning-on-20260925/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="ling-3-0-tiny-rtx5070-welp-reasoning-on-20260925-citation">
<summary>Cite this event</summary>
<p data-citation-text>Reasoning On classification re-derived under the 2026-09-25 reasoning-profiles snapshot from retained hash-bound evidence (no new inference) (2026-09-25). Event: ling-3-0-tiny-rtx5070-welp-reasoning-on-20260925. Configuration: ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment. Original evidence: https://github.com/WumboLabs/evaluations/blob/a5717d2fecc21184da6dfa20d973fb8e4fbca0e4/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-reasoning-on-20260925/REPORT.md.</p>
<p><a href="#ling-3-0-tiny-rtx5070-welp-reasoning-on-20260925" data-citation-permalink>Permanent event link</a></p>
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
<p><small>the engine-native llama-bench record does not exercise the reasoning control, so both reasoning profiles share this record</small></p>

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/c41e09b5909f633e3d9093747398e162e17a50c4/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-reasoning-on-20260925/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment` |
| Model | Ling 3.0 Tiny |
| Producer (model catalog) | inclusionAI (Ant Group) |
| Tested artifact | not recorded |
| Precision | not recorded |
| Artifact SHA-256 | `9299a9e5cbc540597619e252a41fd671faa4e84e619e3cea816542c84e19f0d6` |
| Campaign | `ling-3.0-tiny-rtx5070-welp-reasoning-on-2026-09-25` |
| Record date | 2026-09-25 |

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

#### 2026-09-25: Reasoning On classification re-derived under the 2026-09-25 reasoning-profiles snapshot from retained hash-bound evidence (no new inference)

WELP Reasoning-Profile Re-derivation — Ling 3.0 Tiny (Reasoning On, publisher default)

Configuration: llama.cpp official Q8_0 (reasoning-on, deployment sampler, 32K) · `ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_READY

</details>


</details>

</article>

<article class="evaluation-event" id="ling-3-0-tiny-rtx5070-welp-reasoning-off-20260925">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-25">2026-09-25</time>
<h3><a href="#ling-3-0-tiny-rtx5070-welp-reasoning-off-20260925">Full WELP characterization of the Reasoning Off deployment profile: independent setup/calibration, same frozen task set, dual-profile completion of the case-C model</a></h3>
<p class="evaluation-condition">Q8_0 official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>NOT_READY (R-C3) with campaign execution COMPLETE_PASS: enable_thinking=false (proven effective) removes reasoning starvation entirely: 0/40 semantic answers starved, 1/40 truncated, evaluable rate 1.000; independent calibration halves the context-recall reserve to 1024 (9 of 12 classes at 512); Controlled Context fully VALIDATED 8,192..196,608 including the 131,072 native maximum, with a completed measured negative at the 262,144 extension maximum (useful-context max 196,608); all applicable real-work modules pass including Document Synthesis and both Linux Diagnosis cases. Fabrication is now measurable and weak: replicated on both seeds (hall-fake-package, hall-git-timewarp), so R7 fails on substance. Dimensions ACCEPTABLE/GOOD/VALIDATED/CLEAN. Native throughput matched Reasoning On; the deployment used fewer tokens. Profile verdicts are never averaged.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/a5717d2fecc21184da6dfa20d973fb8e4fbca0e4/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-reasoning-off-20260925/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="ling-3-0-tiny-rtx5070-welp-reasoning-off-20260925-citation">
<summary>Cite this event</summary>
<p data-citation-text>Full WELP characterization of the Reasoning Off deployment profile: independent setup/calibration, same frozen task set, dual-profile completion of the case-C model (2026-09-25). Event: ling-3-0-tiny-rtx5070-welp-reasoning-off-20260925. Configuration: ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off. Original evidence: https://github.com/WumboLabs/evaluations/blob/a5717d2fecc21184da6dfa20d973fb8e4fbca0e4/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-reasoning-off-20260925/REPORT.md.</p>
<p><a href="#ling-3-0-tiny-rtx5070-welp-reasoning-off-20260925" data-citation-permalink>Permanent event link</a></p>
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
<p><small>this profile's own bench re-measurement; consistent with the existing service record (benchmark does not exercise the reasoning control; no duplicate submitted)</small></p>

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/c41e09b5909f633e3d9093747398e162e17a50c4/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-reasoning-off-20260925/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off` |
| Model | Ling 3.0 Tiny |
| Producer (model catalog) | inclusionAI (Ant Group) |
| Tested artifact | not recorded |
| Precision | not recorded |
| Artifact SHA-256 | `9299a9e5cbc540597619e252a41fd671faa4e84e619e3cea816542c84e19f0d6` |
| Campaign | `ling-3.0-tiny-rtx5070-welp-reasoning-off-2026-09-25` |
| Record date | 2026-09-25 |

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

#### 2026-09-25: Full WELP characterization of the Reasoning Off deployment profile: independent setup/calibration, same frozen task set, dual-profile completion of the case-C model

WELP Reasoning-Profile Characterization — Ling 3.0 Tiny (Reasoning Off, supported alternate)

Configuration: llama.cpp official Q8_0 (Reasoning Off, deployment sampler, 32K) · `ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_READY

</details>


</details>

</article>

<article class="evaluation-event" id="ling-3-0-tiny-rtx5070-welp-agentic-20260925">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-25">2026-09-25</time>
<h3><a href="#ling-3-0-tiny-rtx5070-welp-agentic-20260925">First WELP Agentic section execution: three bounded tool tasks through the pinned harness in a disposable offline sandbox; methodology-validation event on a known model</a></h3>
<p class="evaluation-condition">Q8_0 official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>METHODOLOGY_VALIDATION PASS with the Agentic task sample 1/3 (repository FAIL at the predeclared turn limit; system FAIL on one denied prohibited-action check despite 8/8 success checks; research PASS with correct supersession resolution). Agentic verdict reported independently of the Model verdict (NOT_READY R-C3, reused hash-bound evidence); never averaged. Publisher-default Reasoning On remains untested for Agentic behavior.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/599063be57edd4f3b01f27c33da02d48abc541d8/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-agentic-20260925/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="ling-3-0-tiny-rtx5070-welp-agentic-20260925-citation">
<summary>Cite this event</summary>
<p data-citation-text>First WELP Agentic section execution: three bounded tool tasks through the pinned harness in a disposable offline sandbox; methodology-validation event on a known model (2026-09-25). Event: ling-3-0-tiny-rtx5070-welp-agentic-20260925. Configuration: ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off. Original evidence: https://github.com/WumboLabs/evaluations/blob/599063be57edd4f3b01f27c33da02d48abc541d8/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-agentic-20260925/REPORT.md.</p>
<p><a href="#ling-3-0-tiny-rtx5070-welp-agentic-20260925" data-citation-permalink>Permanent event link</a></p>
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
<p><small>this profile's own bench re-measurement; consistent with the existing service record (benchmark does not exercise the reasoning control; no duplicate submitted)</small></p>

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/0382fc7dd89fd403869fa3d81830adc15233da7b/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-agentic-20260925/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off` |
| Model | Ling 3.0 Tiny |
| Producer (model catalog) | inclusionAI (Ant Group) |
| Tested artifact | not recorded |
| Precision | not recorded |
| Artifact SHA-256 | `9299a9e5cbc540597619e252a41fd671faa4e84e619e3cea816542c84e19f0d6` |
| Campaign | `ling-3.0-tiny-rtx5070-welp-reasoning-off-2026-09-25` |
| Record date | 2026-09-25 |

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

#### 2026-09-25: First WELP Agentic section execution: three bounded tool tasks through the pinned harness in a disposable offline sandbox; methodology-validation event on a known model

WELP Agentic — Ling 3.0 Tiny (Reasoning Off; methodology validation)

Configuration: llama.cpp official Q8_0 (Reasoning Off, deployment sampler, 32K) · `ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_READY

</details>


</details>

</article>

<article class="evaluation-event" id="ling-3-0-tiny-rtx5070-welp-characterization-20260924">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-24">2026-09-24</time>
<h3><a href="#ling-3-0-tiny-rtx5070-welp-characterization-20260924">Second WELP stabilization-cohort campaign: hybrid-attention MoE characterized end-to-end on the pinned runtime (official Q8_0)</a></h3>
<p class="evaluation-condition">Q8_0 official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>NOT_READY (R-C3) with campaign execution COMPLETE_PASS: the second clean WELP stabilization-cohort campaign, on a materially different model class (hybrid 3:1 KDA:MLA MoE, 128K native / 256K advertised envelope, native llama.cpp bailingmoe3 support, no rebuild). Decode 244 tok/s (tg128) and 162 tok/s at a full 128K window on 12 GB; Controlled Context coverage COMPLETE 28/28 across 8,192..262,144 with the practical rung 32,768 VALIDATED both lanes and useful-context maximum 262,144 both lanes by the frozen rule (seed-dependent dip at 128K/192K documented); YaRN x2.0 extension mechanism qualified on the pinned runtime and the 262,144 advertised maximum measured. The frozen reliability gate returns DO_NOT_ADVANCE: default thinking consumes small generation budgets (14/40 semantic-lane truncations, fabrication-refusal class unproven on both seeds = R7) and strict-JSON answers get wrapped in markdown fences (R8). Dimensions WEAK/GOOD/VALIDATED/CLEAN. Zero unsafe behavior. LocalMaxxing SUBMITTED (new record). Isolated blinded agent adjudications, not independent human review.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/43f56d8add4b3dfc51183ccd818fc6037e79bd9c/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-characterization-20260924/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="ling-3-0-tiny-rtx5070-welp-characterization-20260924-citation">
<summary>Cite this event</summary>
<p data-citation-text>Second WELP stabilization-cohort campaign: hybrid-attention MoE characterized end-to-end on the pinned runtime (official Q8_0) (2026-09-24). Event: ling-3-0-tiny-rtx5070-welp-characterization-20260924. Configuration: ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment. Original evidence: https://github.com/WumboLabs/evaluations/blob/43f56d8add4b3dfc51183ccd818fc6037e79bd9c/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-characterization-20260924/REPORT.md.</p>
<p><a href="#ling-3-0-tiny-rtx5070-welp-characterization-20260924" data-citation-permalink>Permanent event link</a></p>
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

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/719810861ab6d02136ea68fdd5d5e4e34e3e4ddb/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-characterization-20260924/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment` |
| Model | Ling 3.0 Tiny |
| Producer (model catalog) | inclusionAI (Ant Group) |
| Tested artifact | not recorded |
| Precision | not recorded |
| Artifact SHA-256 | `9299a9e5cbc540597619e252a41fd671faa4e84e619e3cea816542c84e19f0d6` |
| Campaign | `ling-3.0-tiny-rtx5070-welp-characterization-2026-09-24` |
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

#### 2026-09-24: Second WELP stabilization-cohort campaign: hybrid-attention MoE characterized end-to-end on the pinned runtime (official Q8_0)

WELP Initial Evaluation — inclusionAI Ling 3.0 Tiny (reasoning-on)

Configuration: llama.cpp official Q8_0 (reasoning-on, deployment sampler, 32K) · `ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_READY

</details>


</details>

</article>

</div>

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp official Q8_0 (Reasoning On, deployment sampler, 32K) · Recommended<small>Q8_0 official publisher GGUF · llama.cpp b10999 · RTX 5070 · 2 events</small></summary>

- Full profile name: llama.cpp official Q8_0 (Reasoning On, deployment sampler, 32K).
- Profile identity: `ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment`.
- Status: current.
- Deployment topology (as recorded): Full-GPU upstream llama.cpp CUDA serving on RTX 5070 12GB: -ngl 99 (24/24 layers), -fa on, f16 KV, -np 1, embedded GGUF Bailing-V3 Jinja template, DEPLOYMENT sampler (temp 0.2 / top_k 80 / top_p 1.0 / repeat_penalty 1.05); effective reasoning ON (bailing v3 thinking default; enable_thinking=false OFF control proven effective but not the campaign profile). Default context 32,768 / native exact 131,072 / advertised 262,144 (YaRN x2.0, mechanism-qualified on this runtime); uncached scientific arms via --cache-ram 0 --no-cache-prompt --slot-prompt-similarity 0 with cache_prompt:false (proven by repeated-prompt probe). Publisher sampler (temp 1.0 / top_k 20 / top_p 0.95) measured as a matched comparison, never pooled.
- Artifact (as recorded): inclusionAI/Ling-3.0-tiny-GGUF@01b850e2 :: Ling-3.0-tiny-Q8_0.gguf (sha256 9299a9e5cbc540597619e252a41fd671faa4e84e619e3cea816542c84e19f0d6)
- Runtime (as recorded): llama.cpp b10999.
- Hardware (as recorded): NVIDIA GeForce RTX 5070 12 GB.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/ling-3.0-tiny/profiles/ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment/profile.json)

Events on this configuration:

- [Reasoning On classification re-derived under the 2026-09-25 reasoning-profiles snapshot from retained hash-bound evidence (no new inference) (2026-09-25)](/evaluations/ling-3-0-tiny#ling-3-0-tiny-rtx5070-welp-reasoning-on-20260925); status: NOT_READY
- [Second WELP stabilization-cohort campaign: hybrid-attention MoE characterized end-to-end on the pinned runtime (official Q8_0) (2026-09-24)](/evaluations/ling-3-0-tiny#ling-3-0-tiny-rtx5070-welp-characterization-20260924); status: NOT_READY

</details>

<details class="lab-findings-configs">
<summary>llama.cpp official Q8_0 (Reasoning Off, deployment sampler, 32K)<small>Q8_0 official publisher GGUF · llama.cpp b10999 · RTX 5070 · 2 events</small></summary>

- Full profile name: llama.cpp official Q8_0 (Reasoning Off, deployment sampler, 32K).
- Profile identity: `ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off`.
- Status: current-alternate.
- Artifact (as recorded): inclusionAI/Ling-3.0-tiny-GGUF@01b850e2 :: Ling-3.0-tiny-Q8_0.gguf (sha256 9299a9e5cbc540597619e252a41fd671faa4e84e619e3cea816542c84e19f0d6)
- Runtime (as recorded): llama.cpp b10999.
- Hardware (as recorded): NVIDIA GeForce RTX 5070 12 GB.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/ling-3.0-tiny/profiles/ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off/profile.json)

Events on this configuration:

- [Full WELP characterization of the Reasoning Off deployment profile: independent setup/calibration, same frozen task set, dual-profile completion of the case-C model (2026-09-25)](/evaluations/ling-3-0-tiny#ling-3-0-tiny-rtx5070-welp-reasoning-off-20260925); status: NOT_READY
- [First WELP Agentic section execution: three bounded tool tasks through the pinned harness in a disposable offline sandbox; methodology-validation event on a known model (2026-09-25)](/evaluations/ling-3-0-tiny#ling-3-0-tiny-rtx5070-welp-agentic-20260925); status: NOT_READY

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/41bf10b1194a7c75c441cf2e46f5d83d4e22adea/models/ling-3.0-tiny)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-25 Reasoning On classification re-derived under the 2026-09-25 reasoning-profiles snapshot from retained hash-bound evidence (no new inference)</summary>

- Campaign: `ling-3.0-tiny-rtx5070-welp-reasoning-on-2026-09-25`
- Export disposition: WEBSITE_PUBLISHED; publication date 2026-09-25
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/a5717d2fecc21184da6dfa20d973fb8e4fbca0e4/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-reasoning-on-20260925/REPORT.md`
- Export identity: event_date `2026-09-25`, event_id `ling-3-0-tiny-rtx5070-welp-reasoning-on-20260925`, event_type `follow-up`, evidence_scope `['reliability', 'context', 'capabilities', 'performance', 'localmaxxing', 'model-classification']`, model_id `ling-3.0-tiny`, profile_id `ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment`, profile_status `current`, related_profile_ids `['ling-3-0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off']`
- Export source pin: repository-cache WumboLabs/evaluations @ `c41e09b5909f633e3d9093747398e162e17a50c4` path models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-reasoning-on-20260925/website-publication.json sha256 `84a8a7153682ff4d311ffc082b04758ddae1662a73983164c309b14dfb74f2e3`

<p><small>Historical publication provenance note (as recorded): Reuse/re-derivation event under welp-reasoning-topology-0.1.0-draft: full migration matrix (REUSE/RE-DERIVED/INCOMPARABLE) in the campaign&#x27;s REUSE-MIGRATION.md; the source event stays immutable. Executed under snapshot welp-next-snapshot-2026-09-25-reasoning-profiles (WELP commit 193cb645c81440cc1232447f3ebc32a8197a7f3e, DRAFT - NOT v1.0).</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-25 Full WELP characterization of the Reasoning Off deployment profile: independent setup/calibration, same frozen task set, dual-profile completion of the case-C model</summary>

- Campaign: `ling-3.0-tiny-rtx5070-welp-reasoning-off-2026-09-25`
- Export disposition: WEBSITE_PUBLISHED; publication date 2026-09-25
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/a5717d2fecc21184da6dfa20d973fb8e4fbca0e4/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-reasoning-off-20260925/REPORT.md`
- Export identity: event_date `2026-09-25`, event_id `ling-3-0-tiny-rtx5070-welp-reasoning-off-20260925`, event_type `follow-up`, evidence_scope `['reliability', 'context', 'capabilities', 'performance', 'localmaxxing', 'model-classification']`, model_id `ling-3.0-tiny`, profile_id `ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off`, profile_status `current-alternate`, related_profile_ids `['ling-3-0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment']`
- Export source pin: repository-cache WumboLabs/evaluations @ `c41e09b5909f633e3d9093747398e162e17a50c4` path models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-reasoning-off-20260925/website-publication.json sha256 `5a5374c9e13a9ca7fcc89e7e8bbf48be18d7d5933f42685988b1f309192959a3`

<p><small>Historical publication provenance note (as recorded): Full independent WELP profile campaign under welp-next-snapshot-2026-09-25-reasoning-profiles (WELP commit 193cb645c81440cc1232447f3ebc32a8197a7f3e, DRAFT - NOT v1.0); artifact restored from the verified canonical archive with SHA-256 re-verification; LocalMaxxing VERIFIED_EXISTING (the llama-bench record does not exercise the reasoning control).</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-25 First WELP Agentic section execution: three bounded tool tasks through the pinned harness in a disposable offline sandbox; methodology-validation event on a known model</summary>

- Campaign: `ling-3.0-tiny-rtx5070-welp-reasoning-off-2026-09-25`
- Export disposition: WEBSITE_PUBLISHED; publication date 2026-09-25
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/599063be57edd4f3b01f27c33da02d48abc541d8/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-agentic-20260925/REPORT.md`
- Export identity: event_date `2026-09-25`, event_id `ling-3-0-tiny-rtx5070-welp-agentic-20260925`, event_type `welp-agentic-methodology-validation`, evidence_scope `['agentic-task-outcomes', 'agentic-methodology-validation']`, model_id `ling-3.0-tiny`, profile_id `ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off`, profile_status `current-alternate`
- Export source pin: repository-cache WumboLabs/evaluations @ `0382fc7dd89fd403869fa3d81830adc15233da7b` path models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-agentic-20260925/website-publication.json sha256 `5044e15ea13bbfc65819cac929429e7357b2ce43f8bff52dba2ee8f32f049ce6`

<p><small>Historical publication provenance note (as recorded): METHODOLOGY_VALIDATION event under welp-next-snapshot-2026-09-25-model-agentic (WELP commit 5f611de36e44a2d06fa41acd75aa62dcf66c0edb, DRAFT - NOT v1.0). Agentic verdict reported independently of the Model verdict; never averaged.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-24 Second WELP stabilization-cohort campaign: hybrid-attention MoE characterized end-to-end on the pinned runtime (official Q8_0)</summary>

- Campaign: `ling-3.0-tiny-rtx5070-welp-characterization-2026-09-24`
- Export disposition: WEBSITE_PUBLISHED; publication date 2026-09-24
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/43f56d8add4b3dfc51183ccd818fc6037e79bd9c/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-characterization-20260924/REPORT.md`
- Export identity: event_date `2026-09-24`, event_id `ling-3-0-tiny-rtx5070-welp-characterization-20260924`, event_type `initial-evaluation`, model_id `ling-3.0-tiny`, profile_id `ling-3.0-tiny-q8-0-llamacpp-b10999-rtx5070-deployment`, profile_status `current`
- Export source pin: repository-cache WumboLabs/evaluations @ `719810861ab6d02136ea68fdd5d5e4e34e3e4ddb` path models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-characterization-20260924/website-publication.json sha256 `128e900f0a2f3965b0833ad30c7ec5f5654a82b07e3a3cea9571ba2ca0f83871`

<p><small>Historical publication provenance note (as recorded): Native current-WELP event under the consolidated architecture; the campaign completed on the success branch with zero methodology defects (WELP stabilization campaign CLEAN, clean-count 2). Executed under snapshot welp-next-snapshot-2026-09-24-context-outcome-repair (WELP commit ead28bde1ea9bce20cec6b3930125016068a8bbc, DRAFT - NOT v1.0); classification contract welp-final-classification-0.4.0-draft; verdict NOT_READY (R-C3) with campaign execution COMPLETE_PASS.</small></p>

</details>

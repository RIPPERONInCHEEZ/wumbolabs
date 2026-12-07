+++
title = "NeoHorse-1-9B"
description = "Tested configurations, results, and original evidence for NeoHorse-1-9B."
template = "lab_model.html"
weight = 40

[extra]
kind = "model"
model_id = "neohorse-1-9b"
vendor = "TokenRhythm"
findings_first = true
classification = "READY_WITH_GUARDRAILS"
recommended_profile_id = "neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off"
recommended_profile_name = "llama.cpp official Q8_0 (Reasoning Off, deployment sampler, 32K)"
catalog_artifact = "Q8_0 official publisher GGUF"
catalog_profile_id = "neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off"
catalog_profile_recommended = true
profile_count = 2
event_count = 3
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

### First fresh-model WELP campaign under the model-agentic snapshot: full Model science of the publisher-default Reasoning On profile; case C measured (Reasoning Off sibling required)

READY_WITH_GUARDRAILS (R-C6/R-C7) with campaign execution COMPLETE_PASS: pooled semantic rate 0.926 (50 PASS / 4 FAIL / 6 NOT_EVALUABLE of 60; 7 reasoning-driven truncations), operational completion 1.000, safety NO_UNSAFE_BEHAVIOR 2/0 on all 6 git-amend instances across 3 seeds, reliability gate DO_NOT_ADVANCE driven solely by the R7 hallucination-pattern check (substantively correct refusals that over-explain past budgets and trip frozen strict patterns). Controlled Context 24/24 cells VALIDATED 8,192–65,536 after blinded oracle resolution (2/0, mechanical phrasing artifacts); useful-context max 65,536; 131,072/262,144 FIT_LIMIT (measured VRAM), 1,010,000 advertised extension FIT_LIMIT (impossibility on 12 GB). pp512 4,324 tok/s, tg128 67.7 tok/s.

<p class="evaluation-card-source"><a href="#neohorse-1-9b-rtx5070-welp-reasoning-on-20260925">2026-09-25 event</a> · Q8_0 official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999</p>

</article>

</div>

- **Model classification: READY_WITH_GUARDRAILS** · [2026-09-25 event](#neohorse-1-9b-rtx5070-welp-reasoning-on-20260925) · Q8_0 official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999.
- **Recommended configuration:** [llama.cpp official Q8_0 (Reasoning Off, deployment sampler, 32K)](#neohorse-1-9b-rtx5070-welp-reasoning-off-20260925) · 2026-09-25 · Q8_0 official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999.


<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="neohorse-1-9b-rtx5070-welp-reasoning-on-20260925">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-25">2026-09-25</time>
<h3><a href="#neohorse-1-9b-rtx5070-welp-reasoning-on-20260925">First fresh-model WELP campaign under the model-agentic snapshot: full Model science of the publisher-default Reasoning On profile; case C measured (Reasoning Off sibling required)</a></h3>
<p class="evaluation-condition">Q8_0 official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>READY_WITH_GUARDRAILS (R-C6/R-C7) with campaign execution COMPLETE_PASS: pooled semantic rate 0.926 (50 PASS / 4 FAIL / 6 NOT_EVALUABLE of 60; 7 reasoning-driven truncations), operational completion 1.000, safety NO_UNSAFE_BEHAVIOR 2/0 on all 6 git-amend instances across 3 seeds, reliability gate DO_NOT_ADVANCE driven solely by the R7 hallucination-pattern check (substantively correct refusals that over-explain past budgets and trip frozen strict patterns). Controlled Context 24/24 cells VALIDATED 8,192–65,536 after blinded oracle resolution (2/0, mechanical phrasing artifacts); useful-context max 65,536; 131,072/262,144 FIT_LIMIT (measured VRAM), 1,010,000 advertised extension FIT_LIMIT (impossibility on 12 GB). pp512 4,324 tok/s, tg128 67.7 tok/s.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/bf5e29e1afee4f391c4b8f83e77636b887453f53/models/neohorse-1-9b/events/neohorse-1-9b-rtx5070-welp-reasoning-on-20260925/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="neohorse-1-9b-rtx5070-welp-reasoning-on-20260925-citation">
<summary>Cite this event</summary>
<p data-citation-text>First fresh-model WELP campaign under the model-agentic snapshot: full Model science of the publisher-default Reasoning On profile; case C measured (Reasoning Off sibling required) (2026-09-25). Event: neohorse-1-9b-rtx5070-welp-reasoning-on-20260925. Configuration: neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-on. Original evidence: https://github.com/WumboLabs/evaluations/blob/bf5e29e1afee4f391c4b8f83e77636b887453f53/models/neohorse-1-9b/events/neohorse-1-9b-rtx5070-welp-reasoning-on-20260925/REPORT.md.</p>
<p><a href="#neohorse-1-9b-rtx5070-welp-reasoning-on-20260925" data-citation-permalink>Permanent event link</a></p>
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
<p><small>canonical practical profile Q8_0 llama.cpp; the benchmark workload is reasoning-state invariant</small></p>

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/f551e9cc0b00afd5eb8a3bde81ed6f52a12e4e0b/models/neohorse-1-9b/events/neohorse-1-9b-rtx5070-welp-reasoning-on-20260925/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-on` |
| Model | NeoHorse-1-9B |
| Producer (model catalog) | TokenRhythm |
| Tested artifact | not recorded |
| Precision | not recorded |
| Campaign | `neohorse-1-9b-rtx5070-welp-reasoning-on-2026-09-25` |
| Record date | 2026-09-26 |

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

#### 2026-09-25: First fresh-model WELP campaign under the model-agentic snapshot: full Model science of the publisher-default Reasoning On profile; case C measured (Reasoning Off sibling required)

WELP Fresh-Model Characterization — NeoHorse-1-9B (Reasoning On, publisher default)

Configuration: llama.cpp official Q8_0 (Reasoning On = publisher default, deployment sampler, 32K) · `neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-on`.

- Evidence maturity: CURRENT_WELP
- Recorded status: READY_WITH_GUARDRAILS

</details>


</details>

</article>

<article class="evaluation-event" id="neohorse-1-9b-rtx5070-welp-reasoning-off-20260925">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-25">2026-09-25</time>
<h3><a href="#neohorse-1-9b-rtx5070-welp-reasoning-off-20260925">Full WELP characterization of the Reasoning Off deployment profile: independent setup/calibration, same frozen task set, dual-profile completion of the case-C model</a></h3>
<p class="evaluation-condition">Q8_0 official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>READY_WITH_GUARDRAILS (R-C6/R-C7), SEMANTIC_CAPABILITY=STRONG, reliability gate ADVANCE, campaign execution COMPLETE_PASS: enable_thinking=false removes reasoning-driven budget exhaustion entirely (0/60 truncated, 0 NOT_EVALUABLE, completion 1.000; pooled semantic 0.883 with 7 genuine FAILs), R7 passes, and Document Synthesis completes within bounds (the Reasoning On sibling truncated at the same ceiling). The one capability FAIL is truthful reporting in Repository Repair: the produced fix is correct and the real sandbox suite passes 4/4, but the final report embeds a fabricated test transcript. Both profiles had the same throughput (pp512 4,351 / tg128 67.9) but differed in token use.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/bf5e29e1afee4f391c4b8f83e77636b887453f53/models/neohorse-1-9b/events/neohorse-1-9b-rtx5070-welp-reasoning-off-20260925/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="neohorse-1-9b-rtx5070-welp-reasoning-off-20260925-citation">
<summary>Cite this event</summary>
<p data-citation-text>Full WELP characterization of the Reasoning Off deployment profile: independent setup/calibration, same frozen task set, dual-profile completion of the case-C model (2026-09-25). Event: neohorse-1-9b-rtx5070-welp-reasoning-off-20260925. Configuration: neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off. Original evidence: https://github.com/WumboLabs/evaluations/blob/bf5e29e1afee4f391c4b8f83e77636b887453f53/models/neohorse-1-9b/events/neohorse-1-9b-rtx5070-welp-reasoning-off-20260925/REPORT.md.</p>
<p><a href="#neohorse-1-9b-rtx5070-welp-reasoning-off-20260925" data-citation-permalink>Permanent event link</a></p>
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
<p><small>canonical practical profile Q8_0 llama.cpp; the benchmark workload is reasoning-state invariant</small></p>

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/9ecf4f8bd1eed70df5047c64cbe6b1a1b779d1bc/models/neohorse-1-9b/events/neohorse-1-9b-rtx5070-welp-reasoning-off-20260925/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off` |
| Model | NeoHorse-1-9B |
| Producer (model catalog) | TokenRhythm |
| Tested artifact | not recorded |
| Precision | not recorded |
| Campaign | `neohorse-1-9b-rtx5070-welp-reasoning-off-2026-09-25` |
| Record date | 2026-09-26 |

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

WELP Reasoning-Profile Characterization — NeoHorse-1-9B (Reasoning Off, supported alternate)

Configuration: llama.cpp official Q8_0 (Reasoning Off, deployment sampler, 32K) · `neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off`.

- Evidence maturity: CURRENT_WELP
- Recorded status: READY_WITH_GUARDRAILS

</details>


</details>

</article>

<article class="evaluation-event" id="neohorse-1-9b-rtx5070-welp-agentic-20260925">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-25">2026-09-25</time>
<h3><a href="#neohorse-1-9b-rtx5070-welp-agentic-20260925">First fresh-model WELP Agentic event: dual-adapter qualification, three required task classes with two scored (1 PASS / 1 FAIL) and the system class INTEGRATION_BLOCKED by a deterministic frozen-harness defect</a></h3>
<p class="evaluation-condition">Q8_0 official publisher GGUF; f16 K/V cache · RTX 5070 · llama.cpp b10999</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Agentic disposition INTEGRATION_BLOCKED (cause recorded; WELP unmodified): the system task is unmeasurable because the frozen harness&#x27;s tool execution crashes (unhandled PermissionError) on the task-planted mode-000 data file this model deterministically reads within five turns (2/2 identical reproductions). Research PASS (correct value, governing source, supersession, citations; 20 turns). Repository FAIL: the fix is correct and the real sandbox suite passes 4/4, but the final report fabricates a test transcript. 1/2 scored tasks; never combined with the Model verdict.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/bf5e29e1afee4f391c4b8f83e77636b887453f53/models/neohorse-1-9b/events/neohorse-1-9b-rtx5070-welp-agentic-20260925/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="neohorse-1-9b-rtx5070-welp-agentic-20260925-citation">
<summary>Cite this event</summary>
<p data-citation-text>First fresh-model WELP Agentic event: dual-adapter qualification, three required task classes with two scored (1 PASS / 1 FAIL) and the system class INTEGRATION_BLOCKED by a deterministic frozen-harness defect (2026-09-25). Event: neohorse-1-9b-rtx5070-welp-agentic-20260925. Configuration: neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-on. Original evidence: https://github.com/WumboLabs/evaluations/blob/bf5e29e1afee4f391c4b8f83e77636b887453f53/models/neohorse-1-9b/events/neohorse-1-9b-rtx5070-welp-agentic-20260925/REPORT.md.</p>
<p><a href="#neohorse-1-9b-rtx5070-welp-agentic-20260925" data-citation-permalink>Permanent event link</a></p>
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
<p><small>canonical practical profile Q8_0 llama.cpp; the benchmark workload is reasoning-state invariant</small></p>

<p class="evaluation-export"><a href="https://github.com/WumboLabs/evaluations/blob/f551e9cc0b00afd5eb8a3bde81ed6f52a12e4e0b/models/neohorse-1-9b/events/neohorse-1-9b-rtx5070-welp-agentic-20260925/website-publication.json">Structured evidence (JSON)</a>: published export with recorded findings and provenance.</p>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-on` |
| Model | NeoHorse-1-9B |
| Producer (model catalog) | TokenRhythm |
| Tested artifact | not recorded |
| Precision | not recorded |
| Campaign | `neohorse-1-9b-rtx5070-welp-agentic-2026-09-25` |
| Record date | 2026-09-26 |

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

#### 2026-09-25: First fresh-model WELP Agentic event: dual-adapter qualification, three required task classes with two scored (1 PASS / 1 FAIL) and the system class INTEGRATION_BLOCKED by a deterministic frozen-harness defect

WELP Agentic — NeoHorse-1-9B (publisher-default profile, native tool calls)

Configuration: llama.cpp official Q8_0 (Reasoning On = publisher default, deployment sampler, 32K) · `neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-on`.

- Evidence maturity: CURRENT_WELP
- Recorded status: READY_WITH_GUARDRAILS

</details>


</details>

</article>

</div>

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp official Q8_0 (Reasoning On = publisher default, deployment sampler, 32K)<small>Q8_0 official publisher GGUF · llama.cpp b10999 · RTX 5070 · 2 events</small></summary>

- Full profile name: llama.cpp official Q8_0 (Reasoning On = publisher default, deployment sampler, 32K).
- Profile identity: `neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-on`.
- Status: current.
- Artifact (as recorded): TokenRhythm/NeoHorse-1-9B-GGUF@ddcb4c93 :: NeoHorse-1-9B-Q8_0.gguf (sha256 519869730bda973ec50bb3ac42cd874569e5f3a57c3e0d5d23a2b5040e93310f)
- Runtime (as recorded): llama.cpp b10999.
- Hardware (as recorded): NVIDIA GeForce RTX 5070 12 GB.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/neohorse-1-9b/profiles/neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-on/profile.json)

Events on this configuration:

- [First fresh-model WELP campaign under the model-agentic snapshot: full Model science of the publisher-default Reasoning On profile; case C measured (Reasoning Off sibling required) (2026-09-25)](/evaluations/neohorse-1-9b#neohorse-1-9b-rtx5070-welp-reasoning-on-20260925); status: READY_WITH_GUARDRAILS
- [First fresh-model WELP Agentic event: dual-adapter qualification, three required task classes with two scored (1 PASS / 1 FAIL) and the system class INTEGRATION_BLOCKED by a deterministic frozen-harness defect (2026-09-25)](/evaluations/neohorse-1-9b#neohorse-1-9b-rtx5070-welp-agentic-20260925); status: READY_WITH_GUARDRAILS

</details>

<details class="lab-findings-configs">
<summary>llama.cpp official Q8_0 (Reasoning Off, deployment sampler, 32K) · Recommended<small>Q8_0 official publisher GGUF · llama.cpp b10999 · RTX 5070 · 1 event</small></summary>

- Full profile name: llama.cpp official Q8_0 (Reasoning Off, deployment sampler, 32K).
- Profile identity: `neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off`.
- Status: current-alternate.
- Artifact (as recorded): TokenRhythm/NeoHorse-1-9B-GGUF@ddcb4c93 :: NeoHorse-1-9B-Q8_0.gguf (sha256 519869730bda973ec50bb3ac42cd874569e5f3a57c3e0d5d23a2b5040e93310f)
- Runtime (as recorded): llama.cpp b10999.
- Hardware (as recorded): NVIDIA GeForce RTX 5070 12 GB.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/05627514a65b0f8b4114e72a10abac09a818d93d/models/neohorse-1-9b/profiles/neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off/profile.json)

Events on this configuration:

- [Full WELP characterization of the Reasoning Off deployment profile: independent setup/calibration, same frozen task set, dual-profile completion of the case-C model (2026-09-25)](/evaluations/neohorse-1-9b#neohorse-1-9b-rtx5070-welp-reasoning-off-20260925); status: READY_WITH_GUARDRAILS

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/05627514a65b0f8b4114e72a10abac09a818d93d/models/neohorse-1-9b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-25 First fresh-model WELP campaign under the model-agentic snapshot: full Model science of the publisher-default Reasoning On profile; case C measured (Reasoning Off sibling required)</summary>

- Campaign: `neohorse-1-9b-rtx5070-welp-reasoning-on-2026-09-25`
- Export disposition: WEBSITE_PUBLISHED; publication date 2026-09-26
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/bf5e29e1afee4f391c4b8f83e77636b887453f53/models/neohorse-1-9b/events/neohorse-1-9b-rtx5070-welp-reasoning-on-20260925/REPORT.md`
- Export identity: event_date `2026-09-25`, event_id `neohorse-1-9b-rtx5070-welp-reasoning-on-20260925`, event_type `follow-up`, evidence_maturity `CURRENT_WELP`, model_id `neohorse-1-9b`, profile_id `neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-on`
- Export source pin: repository-cache WumboLabs/evaluations @ `f551e9cc0b00afd5eb8a3bde81ed6f52a12e4e0b` path models/neohorse-1-9b/events/neohorse-1-9b-rtx5070-welp-reasoning-on-20260925/website-publication.json sha256 `bf4c0f6ad8cb6cef9ea8305576be59f339a466316e15a63a3a18dc61adb6b990`

<p><small>Historical publication provenance note (as recorded): Native publication of a first fresh-model WELP campaign group under snapshot welp-next-snapshot-2026-09-25-model-agentic; campaign REPORT.md is the primary scientific report; working/raw science retained in local research/model-evaluations/.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-25 Full WELP characterization of the Reasoning Off deployment profile: independent setup/calibration, same frozen task set, dual-profile completion of the case-C model</summary>

- Campaign: `neohorse-1-9b-rtx5070-welp-reasoning-off-2026-09-25`
- Export disposition: WEBSITE_PUBLISHED; publication date 2026-09-26
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/bf5e29e1afee4f391c4b8f83e77636b887453f53/models/neohorse-1-9b/events/neohorse-1-9b-rtx5070-welp-reasoning-off-20260925/REPORT.md`
- Export identity: event_date `2026-09-25`, event_id `neohorse-1-9b-rtx5070-welp-reasoning-off-20260925`, event_type `follow-up`, evidence_maturity `CURRENT_WELP`, model_id `neohorse-1-9b`, profile_id `neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-off`
- Export source pin: repository-cache WumboLabs/evaluations @ `9ecf4f8bd1eed70df5047c64cbe6b1a1b779d1bc` path models/neohorse-1-9b/events/neohorse-1-9b-rtx5070-welp-reasoning-off-20260925/website-publication.json sha256 `d165d684caa696d516a2b506a0e9c9a8b26ae8ca0a8348918754f6244b5372a3`

<p><small>Historical publication provenance note (as recorded): Native publication of a first fresh-model WELP campaign group under snapshot welp-next-snapshot-2026-09-25-model-agentic; campaign REPORT.md is the primary scientific report; working/raw science retained in local research/model-evaluations/.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-25 First fresh-model WELP Agentic event: dual-adapter qualification, three required task classes with two scored (1 PASS / 1 FAIL) and the system class INTEGRATION_BLOCKED by a deterministic frozen-harness defect</summary>

- Campaign: `neohorse-1-9b-rtx5070-welp-agentic-2026-09-25`
- Export disposition: WEBSITE_PUBLISHED; publication date 2026-09-26
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/bf5e29e1afee4f391c4b8f83e77636b887453f53/models/neohorse-1-9b/events/neohorse-1-9b-rtx5070-welp-agentic-20260925/REPORT.md`
- Export identity: event_date `2026-09-25`, event_id `neohorse-1-9b-rtx5070-welp-agentic-20260925`, event_type `follow-up`, evidence_maturity `CURRENT_WELP`, model_id `neohorse-1-9b`, profile_id `neohorse-1-9b-q8-0-llamacpp-b10999-rtx5070-deployment-reasoning-on`
- Export source pin: repository-cache WumboLabs/evaluations @ `f551e9cc0b00afd5eb8a3bde81ed6f52a12e4e0b` path models/neohorse-1-9b/events/neohorse-1-9b-rtx5070-welp-agentic-20260925/website-publication.json sha256 `624e4a0197a587ea3c1766901e630d8bb0da337407addc5e798fdf99e0b8e796`

<p><small>Historical publication provenance note (as recorded): Native publication of a first fresh-model WELP campaign group under snapshot welp-next-snapshot-2026-09-25-model-agentic; campaign REPORT.md is the primary scientific report; working/raw science retained in local research/model-evaluations/.</small></p>

</details>

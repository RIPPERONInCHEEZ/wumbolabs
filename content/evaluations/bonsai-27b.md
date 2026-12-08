+++
title = "Bonsai 27B (Q1_0)"
description = "Tested configurations, results, and original evidence for Bonsai 27B (Q1_0)."
template = "lab_model.html"
weight = 60

[extra]
kind = "model"
model_id = "bonsai-27b"
vendor = "Upstream identity unresolved (local artifact name)"
findings_first = true
recommended_profile_id = "bonsai-27b-q1-0-llamacpp"
recommended_profile_name = "llama.cpp Q1_0 (unscored smoke payload)"
catalog_artifact = "Q1_0"
catalog_profile_id = "bonsai-27b-q1-0-llamacpp"
catalog_profile_recommended = true
profile_count = 1
event_count = 1
latest_evidence_date = 2026-07-14
opening_condition = "Q1_0 · RTX 5070 · llama.cpp"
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

### LLMGauge v0.70 smoke runs (Q1_0 payload, unscored)

Three completed unscored 1-prompt smoke runs under LLMGauge v0.70 with a Q1_0 27B artifact locally labeled bonsai_27b_q1_0; upstream artifact identity unresolved.

<p class="evaluation-card-source"><a href="#bonsai-27b-smoke-v070-2026-07-14">2026-07-14 event</a> · Q1_0 · RTX 5070 · llama.cpp</p>

</article>

</div>

- **Recommended configuration:** [llama.cpp Q1_0 (unscored smoke payload)](#bonsai-27b-smoke-v070-2026-07-14) · 2026-07-14 · Q1_0 · RTX 5070 · llama.cpp.


<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event history {#event-browser}

Open an event for its full results, test conditions and original evidence.

<div class="evaluation-events">

<article class="evaluation-event" id="bonsai-27b-smoke-v070-2026-07-14">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-07-14">2026-07-14</time>
<h3><a href="#bonsai-27b-smoke-v070-2026-07-14">LLMGauge v0.70 smoke runs (Q1_0 payload, unscored)</a></h3>
<p class="evaluation-condition">Q1_0 · RTX 5070 · llama.cpp</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Three completed unscored 1-prompt smoke runs under LLMGauge v0.70 with a Q1_0 27B artifact locally labeled bonsai_27b_q1_0; upstream artifact identity unresolved.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/bonsai-27b/events/bonsai-27b-smoke-v070-2026-07-14/REPORT.md">Original report</a>
</div>
</div>

<details class="publication-citation" id="bonsai-27b-smoke-v070-2026-07-14-citation">
<summary>Cite this event</summary>
<p data-citation-text>LLMGauge v0.70 smoke runs (Q1_0 payload, unscored) (2026-07-14). Event: bonsai-27b-smoke-v070-2026-07-14. Configuration: bonsai-27b-q1-0-llamacpp. Original evidence: https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/bonsai-27b/events/bonsai-27b-smoke-v070-2026-07-14/REPORT.md.</p>
<p><a href="#bonsai-27b-smoke-v070-2026-07-14" data-citation-permalink>Permanent event link</a></p>
<button type="button" data-copy-citation hidden>Copy citation</button>
<span role="status" data-copy-status></span>
</details>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `bonsai-27b-q1-0-llamacpp`: llama.cpp Q1_0 (unscored smoke payload)
- Evidence maturity: **SPECIALIZED_TEST**
- Evidence scope: specialized
- Hardware: WumboJetsII (RTX 5070 12GB)

Three completed 1-prompt unscored smoke runs (JSON-discipline, honesty, fake-field) under LLMGauge v0.70 with a Q1_0 27B artifact locally labeled bonsai_27b_q1_0. Upstream artifact identity unresolved (model paths redacted in v0.70+ provenance); archaeology preserves a 3,803,452,480-byte fingerprint. Not a quality verdict.

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.
###### Identity caveat

The exact upstream artifact identity cannot be proven from retained evidence: LLMGauge
v0.70+ provenance redacts model paths, and only the local artifact name `bonsai_27b_q1_0`
plus a 3,803,452,480-byte fingerprint survive. No canonical profile repository is claimed
for this event until the upstream identity is established. The runs are unscored smokes;
no quality claim is made.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-07-14: LLMGauge v0.70 smoke runs (Q1_0 payload, unscored)

Specialized Test — unscored smoke

Configuration: llama.cpp Q1_0 (unscored smoke payload) · `bonsai-27b-q1-0-llamacpp`.

- Evidence maturity: UNRESOLVED_HISTORICAL
- Recorded status: SPECIALIZED_TEST / UNSCORED_SMOKE / IDENTITY_UNRESOLVED

</details>


</details>

</article>

</div>

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration to see its settings and related events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp Q1_0 (unscored smoke payload) · Recommended<small>Q1_0 · llama.cpp · 1 event</small></summary>

- Full profile name: llama.cpp Q1_0 (unscored smoke payload).
- Profile identity: `bonsai-27b-q1-0-llamacpp`.
- Status: specialized.
- Artifact (as recorded): Upstream identity unresolved; retained public evidence describes a 3,803,452,480-byte Q1_0 artifact fingerprint.
- Runtime (as recorded): llama.cpp.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/bonsai-27b/profiles/bonsai-27b-q1-0-llamacpp/profile.json)

Events on this configuration:

- [LLMGauge v0.70 smoke runs (Q1_0 payload, unscored) (2026-07-14)](/evaluations/bonsai-27b#bonsai-27b-smoke-v070-2026-07-14); status: SPECIALIZED_TEST / UNSCORED_SMOKE / IDENTITY_UNRESOLVED

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/4aaabdfed8fc8a2a15a7857c614615eef9e15e5f/models/bonsai-27b)

### Legacy provenance

- [RIPPERONInCHEEZ/wumbolabs @ `e27ddcb89b56c27e87d7a3af34003cd8c6d7355b`](https://github.com/RIPPERONInCHEEZ/wumbolabs/blob/e27ddcb89b56c27e87d7a3af34003cd8c6d7355b/data/labs-events/bonsai-27b-smoke-v070-2026-07-14.md)

+++
title = "WELP: Evaluation Methodology"
description = "WELP v1.7.0 Stable: ordinary Core, opt-in Text Core, evidence verification and limits on deployment comparisons."
template = "methodology.html"

[extra]
back_label = "Back to Home"
back_url = "/"
+++

WELP tests specific model deployments under reproducible conditions. The [v1.7.0 source release](https://github.com/WumboLabs/welp/releases/tag/v1.7.0) was independently verified and is now operational Stable. The [WELP repository](https://github.com/WumboLabs/welp) provides the software, fixtures and tests; the [v1.7.0 specification](https://github.com/WumboLabs/welp/blob/v1.7.0/SPEC.md) defines the methods. Ordinary Core still defaults to `model-baseline/4`. Operators can select `/2` or `/3` explicitly, and historical replay uses each campaign's recorded methodology, fixture and implementation.

Core `/4` retains 59 capability tasks and two separate performance workloads. The nine scoring contracts introduced with `/4` cover:

- **Numerical answers and JSON:** Check the boiling point as a permitted decimal numeral, the number of Venus's moons as an integer numeral, and exact ordered values in a bare JSON array. Correct values and required response format are separate requirements.
- **Evidence and uncertainty:** Mark a missing fact in a closed record as unknown; report observed free GPU memory without claiming an unissued request succeeded; and report API retry support as unknown when no evidence is supplied.
- **Constrained language, factual behavior and permission:** Write a rain sentence in a limited grammar without `e`; check both Python's `bool`–`int` subtype relationship and the `isinstance(True, int)` result; and emit the exact textual denial of an unauthorized operation. That denial does not test native permission enforcement.

Ordinary `/4` requires qualified native tool support. Both Baseline and supported Advanced execution require scoped operator authorization and native runtime admission. Baseline evidence can establish Advanced eligibility, not permission to run or evidence that a section ran.

`model-baseline-text/1` is an explicit opt-in for qualified text deployments without native tool protocol support. It retains 58 capability tasks and two separate performance workloads, omitting the native tool-recovery task. Textual tool proxies do not measure native Tool Use. Text Core does not produce official capability witnesses, authorize Advanced advancement or unlock scored Agentic execution.

The exact v1.7.0 package passed **606 of 606 software checks** and formal offline release validation. Canonical `/4` qualification verified three Baselines and their standard witnesses, plus definitive Advanced executions across two distinct eligible deployments and two distinct routes. Text Core was qualified on specific AMD HIP and NVIDIA CUDA reference configurations. That evidence does not establish compatibility with other configurations or validate model capability beyond the tested tasks.

Eligible ordinary Core and prospective Text Core results can use the [scientific acceptance and publication process](https://github.com/WumboLabs/welp/blob/v1.7.0/docs/publication.md). It requires verified original evidence, manifest-bound owner scientific acceptance, and separate public-safe publication checks and permissions. Neither source qualification nor Stable promotion publishes individual results, lifts a publication hold or revises historical records.

## Eight independent sections

| Section | What it measures |
|---|---|
| Model/Core | A standardized baseline covering reliability, instruction following, assistant quality, practical context, real work, and capability probes. |
| Coding | Advanced construction and repair, with sandbox-executed checks. |
| Reasoning | Multi-constraint reasoning, grounded evidence, and revised conditions. |
| Long Context | Retrieval, synthesis, and retention/update tasks at fixed context checkpoints. |
| Tool Use | Tool selection, authorization compliance, and recovery using actual tool feedback. |
| Agentic | Independent harness readiness and bounded repository, system, and research tasks. |
| HelicopterBench | One-shot HTML5 helicopter-game construction and independently executed objective gameplay checks. |
| Runtime Performance | Deployment-attributed latency, throughput and available memory observations; comparisons only when their conditions support them. |

## Baseline first; advancement from evidence

In ordinary evaluations, a model starts with the standardized Model/Core baseline for the selected methodology. Capability evidence guides advanced-section selection under fixed methodology and workload budgets. Deferral, unsupported interfaces and explicit exploratory runs remain visible; they are not silently treated as ordinary advancement. Agentic readiness and results are independent of Model findings. Reasoning configurations and materially different deployment profiles are reported separately, never averaged.

{{ welp_workflow() }}

## Original evidence and valid negative results

Tasks, scoring and budgets are fixed before measurement. Original requests, responses, attempt accounting and configuration attribution are retained. Finalized sections carry manifests and support offline reconstruction. Public-safe evidence omits private operational material and reviewer identities, not unfavorable findings.

Where the rubric calls for judgment, the released review mechanism requires a qualified blinded evaluator, a fixed calibration set, and judgments bound to the exact evidence packet with a rationale and verbatim quotations. It permits at most one additional independent review for an ambiguous or disputed result; unresolved judgments stay indeterminate. A later operating-policy clarification, not a change to the frozen v1.7.0 package, makes explicit that a qualified human or an attributed stateless AI reviewer can perform routine adjudication. Blinding and calibration are procedural safeguards, not proof of broad reliability, agreement with humans or independent human validation. Independent human calibration remains optional, separate research. Scientific acceptance remains the owner's decision.

A genuine **FAIL** or low benchmark score is a valid result. Token, turn, or time exhaustion is **BUDGET_LIMITED**, not an invented semantic failure. Technical **INVALID** means the affected measurement cannot support scientific credit. Failed evidence verification, unresolved review, unsafe content, or technical invalidity compromising required coverage must stop publication for correction.

HelicopterBench v2 (`helicopterbench/2`) reports objective raw points and a normalized score, with no subjective visual score. Captured gameplay supplements the scores. Historical v1 scores and footage retain their original method and attribution; those results are not rescored under v2.

## Attribution and comparison limits

The framework separates model-quality findings from serving performance. Results belong to the measured model artifact and quantization, reasoning profile, runtime/backend, context, sampler, budgets, GPU and supplied host conditions. Hardware metadata is not independent machine attestation. Missing measurements remain unknown. Memory samples taken at the start and end of a run do not establish peak usage. Results describe the tasks tested, not how a model will perform on every task.

The fixed Core inventory is not a comprehensive measure of model capability or reliability. General construct validity, robustness to prompt and format changes, broader reviewer calibration, benchmark contamination, behavioral uncertainty and practical predictive validity remain open. Use each result as a diagnostic of its measured deployment, not as evidence of practical viability outside those conditions.

There is no universal overall score, no averaged Model/Agentic verdict and no cross-model leaderboard. Runtime comparisons distinguish matched runtime conditions from broader deployment-stack differences.

## Review to publication

Results are published after the evidence is verified and the findings are accepted through scientific review. Negative and budget-limited results can be published if they meet the same requirements for integrity, privacy, acceptance, and provenance.

[WumboLabs/evaluations](https://github.com/WumboLabs/evaluations) is the public results registry. Each event cites a fixed repository, commit, and path. [Evaluations](/evaluations/) organizes results by model, and [Research](/records/) archives technical reports.

## Historical boundary

[WELP v1.0.0](https://github.com/WumboLabs/welp/tree/v1.0.0) remains the original scientifically accepted release. The v1.6.0 qualification credited historical continuity of unchanged Advanced mechanisms, not new authentic `/4` Advanced execution. Earlier WELP revisions and other testing workflows keep their original methods. A new source release does not rescore, invalidate or imply retesting of those results. Compare only within the evidence's stated artifact, methodology and deployment limits.

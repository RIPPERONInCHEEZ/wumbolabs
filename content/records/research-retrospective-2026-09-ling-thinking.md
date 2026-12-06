+++
title = "Turning thinking off changed the failure, not the verdict"
description = "Ling 3.0 Tiny returned more complete answers on the RTX 5070 once thinking was disabled, but still failed the fabrication checks."
date = 2026-12-06
[extra]
record_type = "RETROSPECTIVE NOTE"
back_label = "Back to Research"
back_url = "/records/"
+++

**Original tests: September 24–25, 2026.** This retrospective uses published evidence; it does not report a new run.

An incomplete answer leaves room for an innocent explanation: maybe the model just needed more tokens. Ling 3.0 Tiny gave us a way to check. The model finished more answers once thinking was disabled, but that exposed a different reason not to rely on it.

## Same task set, separate profiles

Both profiles used the publisher's Q8_0 GGUF with F16 key/value cache, llama.cpp b10999 and an RTX 5070 (12 GB). The reference profile used the publisher's reasoning default. The thinking-off profile reused the frozen task set but was independently calibrated, so these are deployment comparisons, not a one-setting ablation across every workload.

| Profile | Semantic answer truncations | Readiness |
| --- | --- | --- |
| Thinking on | 14 of 40 | Not ready |
| Thinking off | 1 of 40 | Not ready |

The September 25 thinking-on assessment was re-derived from the retained September 24 run; it was not a fresh inference run. The thinking-off profile was executed separately. It passed applicable real-work exercises such as document synthesis and Linux diagnosis, but repeated fabrication failures on both seeds kept it from clearing the rubric. Completing the test campaign was not the same as passing the readiness gate.

## What we learned

Count answers that never make it through separately from answers that are complete but wrong. When a supported setting restores completion, keep the correctness checks in the rerun. Otherwise, a lower truncation rate can look like progress on a capability it never measured. This was a result for two Ling deployments, not a recommendation to turn thinking off on other models.

**Evidence:** [Thinking-on event and original report](/evaluations/ling-3-0-tiny/#ling-3-0-tiny-rtx5070-welp-reasoning-on-20260925) · [Thinking-off event](/evaluations/ling-3-0-tiny/#ling-3-0-tiny-rtx5070-welp-reasoning-off-20260925) · [Pinned thinking-off report](https://github.com/WumboLabs/evaluations/blob/a5717d2fecc21184da6dfa20d973fb8e4fbca0e4/models/ling-3.0-tiny/events/ling-3-0-tiny-rtx5070-welp-reasoning-off-20260925/REPORT.md)

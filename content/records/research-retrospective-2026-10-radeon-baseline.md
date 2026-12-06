+++
title = "A Radeon baseline with the misses left in"
description = "Qwen3.5-9B on the R9700 showed usable throughput, six scored failures, and six budget limits worth preserving."
date = 2026-12-06
[extra]
record_type = "RETROSPECTIVE NOTE"
back_label = "Back to Research"
back_url = "/records/"
+++

**Original test: October 22, 2026.** This retrospective uses published evidence; it does not report a new run.

The first useful number from this Qwen3.5-9B deployment was about 72 generated tokens per second on the longer prompt. The more useful record was everything beside that number: how long it took to start answering, which checks failed, and which checks the budget did not let us score.

## The reference deployment

We ran Unsloth's Q4_K_M GGUF on a Radeon AI PRO R9700 (32 GB), using llama.cpp b11311 with HIP, thinking enabled and a configured capacity of 16,384 tokens. The two streaming performance workloads each had three recorded repeats and no recorded prompt reuse.

| Workload | Native generation throughput | Recorded time to first token |
| --- | --- | --- |
| 29 input tokens | 77.30–77.43 tokens/s | 0.048–0.071 s |
| 3,629 input tokens | 71.79–71.86 tokens/s | 1.478–1.479 s |

The longer prompt changed the wait to start answering much more than it changed generation speed. A single decode figure would hide that difference. These are observed ranges for the two workloads, not estimates for all prompts.

## The failures belong in the baseline

Model/Core recorded **47 passes and six failures across 53 scored checks**, plus **six budget-limited checks outside that denominator**. The six failures were four reliability checks, one instruction-following check and one reasoning check. Neither the speed runs nor the 16K configuration established a maximum useful context.

A practical baseline should let the next run show whether it actually improved: keep input size, first-token delay and decode rate separate, then compare the same scored checks and unresolved budget limits. A better speed number alone is not a better deployment.

**Evidence:** [October Model/Core event](/evaluations/qwen35-9b/#qwen35-9b-r9700-hip-m2-geometry-2026-10-22) · [Performance measurements](/evaluations/qwen35-9b/#qwen35-9b-r9700-hip-m2-geometry-2026-10-22-measurements) · [Pinned report](https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/qwen35-9b/events/qwen35-9b-r9700-hip-m2-geometry-2026-10-22/REPORT.md)

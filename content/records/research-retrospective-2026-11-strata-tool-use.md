+++
title = "What Strata actually proved on the R9700"
description = "Qwen3.8-Flash-Next passed three advanced tool-use tasks on Strata, but the run did not establish useful context at its configured 196K capacity."
date = 2026-12-06
[extra]
record_type = "RETROSPECTIVE NOTE"
back_label = "Back to Research"
back_url = "/records/"
+++

**Original test: November 11, 2026.** This retrospective uses published evidence; it does not report a new run.

The Strata run made two very different numbers easy to confuse: **196,608 tokens configured** and **8,178 native prompt tokens at the top of the scored Practical Context set**. The first tells you what the runtime was set to accept. The second tells you how far those particular capability checks went.

## What the tested deployment did

We ran Qwen3.8-Flash-Next IQ3_S on a 32 GB Radeon AI PRO R9700 with Strata's HIP backend and native thinking enabled. WELP recorded **55 passes and four failures in 59 Core checks**, and **three passes in three Advanced Tool Use tasks**. All eight bounded Practical Context checks passed, with native prompts from 3,057 to 8,178 tokens. No Advanced Long Context result or full-capacity semantic claim was made.

The timing record answers a different question again. On two repeated 3,659-input-token requests with 3,654 tokens reported reused, native generation measured 54.6–54.7 tokens/s and first-token delay was about 0.129 seconds. Those repeats describe a warm request, not the cost of ingesting a new long prompt.

## Why these distinctions matter

You can use the three tool-use passes as evidence about those tasks on that exact deployment. You cannot substitute them for a long-context evaluation, or use a warm timing result to promise cold-start latency. For a long-document tool workflow, first test the actual occupied prompt length and include a relevant tool task. If timing matters, report cold and reused-prefix requests separately.

This is where the [October Radeon baseline](/records/research-retrospective-2026-10-radeon-baseline/) and the [later throughput note](/records/fast-decoding-is-not-finishing/) connect: the setting, the workload and its observed outcome all belong in the result.

**Evidence:** [November Model/Core and Advanced Tool Use event](/evaluations/qwen3-8-flash-next/#qwen38-flash-next-welp-v11-strata-r9700-2026-11-11) · [Performance measurements](/evaluations/qwen3-8-flash-next/#qwen38-flash-next-welp-v11-strata-r9700-2026-11-11-measurements) · [Pinned report](https://github.com/WumboLabs/evaluations/blob/b50eb6546cb01b95b329bf614e51e688b2f77714/models/qwen3.8-flash-next/events/qwen38-flash-next-welp-v11-strata-r9700-2026-11-11/REPORT.md)

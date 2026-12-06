+++
title = "Fast decoding is not the same as finishing the task"
description = "Two RTX 5070 case studies show why WumboLabs reports decode speed, request completion, and task correctness separately."
date = 2026-12-06
[extra]
record_type = "RESEARCH NOTE"
back_label = "Back to Research"
back_url = "/records/"
+++

A model can generate hundreds of tokens per second and still get the task wrong. It can also pass difficult reasoning checks and leave a different request unanswered. Both happened on the same RTX 5070. This note uses two published WELP evaluations to show why we report those outcomes separately.

Our [August Qwen3.8-27B investigation](/records/qwen38-27b-rtx5070-evaluation/) asked how far a 12 GB card could stretch on one model and configuration. The newer [WELP methodology](/methodology/) gives a more consistent way to ask what happens once a deployment is running: which requests finish, what they return, and how fast the runtime generates tokens when we can measure it. The August results retain their original methodology; they are not retroactively scored as WELP results.

## Two cases on the same card

Both evaluations used an NVIDIA RTX 5070 (12 GB) and llama.cpp b12556 with CUDA. The weights, reasoning configurations and measured prompts differed. The comparison is about what each measurement can establish, not which model wins.

| Published deployment | What the timing showed | What it did not show |
| --- | --- | --- |
| Spark-X2.6-4B, Q4_K_M, native thinking on (high), Nov. 28 | 104.8–107.1 generated tokens/s across three repeats of the 3,867-input-token workload. | The shorter workload reached the 180-second client deadline on all three attempts without usable response bytes. Decode rate was unavailable for those attempts. Spark passed all three separately scored Advanced Reasoning tasks. |
| Liquid AI LFM2.5-230M, BF16, reasoning not configurable, Dec. 6 | The separate, verified LocalMaxxing speed run measured 789.19 generated tokens/s. In WELP itself, the short workload measured 624.2–633.3 and the longer workload measured 677.9–707.7 tokens/s, with three repeats each. | All 68 generation exchanges completed in the replacement WELP run, but the model passed only 16 of 59 scored Core checks. The 68 exchanges include repeat and multi-call exchanges, not 68 distinct scored tasks. |

## A timeout tells us where to look, not what failed

Spark's short-workload result does not mean it decoded at zero tokens per second. The client did not receive usable output before its deadline; there is no valid decode-rate measurement for those attempts. The cause remains undetermined. A clean response on a different prompt does not resolve it.

Liquid's accepted evaluation is a separate replacement run after a correction to the evaluation watchdog's log capture. The earlier strict UTF-8 log reader failure was confirmed. Backpressure from the output pipe is a plausible explanation for the historical stall, not a demonstrated root cause. The replacement's 68 completed exchanges establish what happened in that run after the correction. They do not establish indefinite reliability or explain Spark's timeouts.

## What to check before choosing a local model

1. **Did the request complete?** Count completed exchanges and retain client deadlines and technical interruptions as distinct outcomes. Do not turn unavailable timing into a zero.
2. **Was the result usable?** Check the answer or tool outcome against the task. Successful delivery does not imply correctness.
3. **What did the runtime measure?** Report generation throughput for the workload that produced it. Keep it separate from time to first token and total request time. A dedicated speed run does not fill a missing measurement in a scientific evaluation.

For an interactive workload, start with a short prompt you actually use and one representative longer request. Check whether both finish correctly before optimizing the speed number. Save the model artifact, runtime build, reasoning mode, input lengths and deadline so another run can answer the same question.

## Public evidence

- [Spark WELP event](/evaluations/spark-x2-6-4b/#spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28) and [pinned report](https://github.com/WumboLabs/evaluations/blob/67e3384e27a3ae8de36222172c9e34ac697e0568/models/spark-x2.6-4b/events/spark-x26-4b-rtx5070-cuda-on-batch05-2026-11-28/REPORT.md)
- [Liquid WELP replacement event](/evaluations/lfm2-5-230m/#lfm25-230m-rtx5070-cuda-logdrain-replacement) and [pinned report](https://github.com/WumboLabs/evaluations/blob/514b4665dc8ae57b9b7d95c1fd8f08072bd34a64/models/lfm2.5-230m/events/lfm25-230m-rtx5070-cuda-logdrain-replacement/REPORT.md)
- [Separate Liquid LocalMaxxing speed event](/evaluations/lfm2-5-230m/#lfm2-5-230m-localmaxxing-2026-12-06) and [pinned report](https://github.com/WumboLabs/evaluations/blob/32154f76d8fd2b52dad1007602b7fe849aa8a5cd/models/lfm2.5-230m/events/lfm2-5-230m-localmaxxing-2026-12-06/REPORT.md)

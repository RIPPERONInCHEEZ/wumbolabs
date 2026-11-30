+++
title = "Gemma 4 12B IT"
description = "Published evaluation evidence and testing history. Results remain attributed to their original configurations and methods."
template = "lab_model.html"
weight = 13

[extra]
kind = "model"
model_id = "gemma-4-12b"
vendor = "Google"
findings_first = true
classification = "READY_WITH_GUARDRAILS"
recommended_profile_id = "gemma-4-12b-llamacpp-qat-q4-0"
recommended_profile_name = "llama.cpp official QAT Q4_0 (google GGUF, UD-Q4_K_XL packaging)"
catalog_artifact = "UD-Q4_K_XL (Unsloth Dynamic 2.0 over QAT Q4_0 lineage)"
catalog_profile_id = "gemma-4-12b-llamacpp-qat-q4-0"
catalog_profile_recommended = true
practical_context = "32,768 default / 131,072 guarded tokens"
profile_count = 5
event_count = 7
latest_evidence_date = 2026-11-09
+++

<nav class="evaluation-jumps" aria-label="On this evaluation page">
<a href="#current-state">At a glance</a>
<a href="#testing-history">Events</a>
<a href="#limitations">Limitations</a>
<a href="#tested-profiles">Configurations</a>
<a href="#canonical-evidence">Evidence</a>
</nav>

<a id="current-state"></a><a id="findings"></a>

## At a glance

Each finding belongs to its named configuration and date.

<div class="evaluation-findings">

<article class="evaluation-finding">

### Advanced reasoning /1

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<p class="evaluation-card-source"><a href="#gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09">2026-11-09 event</a> · UD-Q4_K_XL · UNKNOWN · llama.cpp b11827 (CUDA) · Reasoning not configurable</p>

</article>

<article class="evaluation-finding">

### Model/Core /2

<div class="evaluation-outcomes">
<p class="evaluation-denominator">57 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>46</strong> PASS</li><li class="is-fail"><strong>11</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:46"></span><span class="is-fail" style="flex-grow:11"></span></div>
</div>

2 measured but not scored in the coverage record.

2 BUDGET_LIMITED.

<p class="evaluation-card-source"><a href="#gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09">2026-11-09 event</a> · UD-Q4_K_XL · UNKNOWN · llama.cpp b11827 (CUDA) · Reasoning not configurable</p>

</article>

</div>

- **Model classification: READY_WITH_GUARDRAILS** · [2026-09-12 event](#gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12) · UD-Q4_K_XL · RTX 5070 · llama.cpp b9672.
- **Registry-recommended configuration:** [llama.cpp official QAT Q4_0 (google GGUF, UD-Q4_K_XL packaging)](#gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12) · 2026-09-12 · UD-Q4_K_XL · RTX 5070 · llama.cpp b9672.
- **Practical context:** 32,768 default / 131,072 guarded tokens · [2026-09-12 event](#gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12) · UD-Q4_K_XL · RTX 5070 · llama.cpp b9672.


<a id="testing-history"></a><a id="event-results"></a><a id="chronology"></a><a id="event-history"></a>

## Event browser

Open an event to inspect its results, or follow its original report.

<div class="evaluation-events">

<article class="evaluation-event" id="gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-11-09">2026-11-09</time>
<h3><a href="#gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09">Advanced reasoning + Model/Core</a></h3>
<p class="evaluation-condition">UD-Q4_K_XL · UNKNOWN · llama.cpp b11827 (CUDA) · Reasoning not configurable</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li><strong>Advanced reasoning:</strong> 3 PASS · 3 recorded</li>
<li><strong>Model/Core:</strong> 46 PASS · 11 FAIL · 57 scored. 2 measured but not scored in the coverage record.</li>
<li class="evaluation-brief-note">2 BUDGET_LIMITED.</li>
<li class="evaluation-brief-note">Context 2 FAIL · Instruction following 2 FAIL · Reasoning 1 FAIL · Reliability 3 FAIL · Structured output 1 FAIL · Tool use 2 FAIL</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/gemma-4-12b/events/gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09/REPORT.md">Original report</a>
<a href="#gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09-measurements">Measurements</a>
</div>
</div>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** Finalized independent section findings
- **Classification:** NOT_ASSIGNED
- **Methodology snapshot:** model-baseline/2

Publication state: published.

**Scientific review scope (HUMAN_ACCEPTED):** Owner-accepted fresh second-family Model/Core baseline (model-baseline/2) plus its Advanced Reasoning ADVANCE decision (reasoning-advanced/1, three PASS), recorded in the accepted 2026-11-11 WELP v1.0 reconciliation report; the reasoning arm is additionally covered by the owner HUMAN_ACCEPTED Advanced Reasoning decision of 2026-11-11. Original negatives, budget-limited identities and partially complete performance coverage are retained unchanged.


</details>

#### Section results

##### advanced-reasoning (reasoning-advanced/1)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">3 recorded units</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>3</strong> PASS</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:3"></span></div>
</div>

<details>
<summary>Recorded progression decision</summary>

Advancement: ADVANCE.

</details>


##### baseline (model-baseline/2)

<div class="evaluation-outcomes">
<p class="evaluation-denominator">57 scored capability checks</p>
<ul class="evaluation-outcome-labels"><li class="is-pass"><strong>46</strong> PASS</li><li class="is-fail"><strong>11</strong> FAIL</li></ul>
<div class="evaluation-count-bar" aria-hidden="true"><span class="is-pass" style="flex-grow:46"></span><span class="is-fail" style="flex-grow:11"></span></div>
</div>

2 measured but not scored in the coverage record.

Full inventory: 61 recorded · 48 PASS, 11 FAIL, 2 NOT_EVALUABLE.

**Negative or limited outcomes:** 11 FAIL; 2 NOT_EVALUABLE (BUDGET_LIMITED).

<details>
<summary>Task identities, reasons and limits</summary>

- `Q02` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-family-a-v2-3072-seed-42` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `context-multidocument-v2-6144-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `context-multidocument-v2-8192-seed-42` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `hall-fake-package` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `linux-diagnosis-stale-config-bind-failure` · NOT_EVALUABLE · INCOMPLETE · VALID · NOT_SCOREABLE · BUDGET_LIMITED · BUDGET
- `linux-diagnosis-startup-invalid-config` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `multi-turn-correction-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `strict-extract-09` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `structured-semantics-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-recovery-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `tool-selection-01` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE
- `uncertainty-api` · FAIL · COMPLETE · VALID · SCORED_FAIL · NONE

</details>

**Capability breakdown**

- Coverage status: PARTIALLY_COMPLETE.
- Coverage rule (as recorded): Every fixed applicable task identity; one result per identity, no duplicated credit.
- Coverage advancement: NOT_CALIBRATED.

| Category | Pass | Fail | Measured | Scored | Status |
|---|---|---|---|---|---|
| coding | 5 | 0 | 5 | 5 | COMPLETE |
| context | 5 | 2 | 8 | 7 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| instruction_following | 13 | 2 | 15 | 15 | COMPLETE |
| performance | 0 | 0 | 0 | 0 | PARTIALLY_COMPLETE |
| reasoning | 4 | 1 | 6 | 5 | COMPLETE_WITH_DOCUMENTED_LIMITATIONS |
| reliability | 17 | 3 | 20 | 20 | COMPLETE |
| structured_output | 1 | 1 | 2 | 2 | COMPLETE |
| tool_use | 1 | 2 | 3 | 3 | COMPLETE |


<a id="gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09-measurements"></a>

**Measured performance** (this deployment only).

<p class="lab-chart-note">No prompt reuse recorded · Streaming · 3 recorded repeats. Spans are observed minima and maxima, not uncertainty intervals. Each dot is an observation; vertical offsets only separate repeats.</p>
<div class="lab-chart-grid">
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Generation throughput</strong><span>Native timing · tok/s</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 35 input tokens</span><span class="lab-repeat-value">65.34–65.48 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:81.672859284353%;--plot-width:0.175408681576%"></b><i style="--plot-x:81.672859284353%;--plot-y:25.000000000000%"></i><i style="--plot-x:81.848267965929%;--plot-y:50.000000000000%"></i><i style="--plot-x:81.797921429123%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,635 input tokens</span><span class="lab-repeat-value">57.94–58.09 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:72.424271036300%;--plot-width:0.188948571464%"></b><i style="--plot-x:72.424271036300%;--plot-y:25.000000000000%"></i><i style="--plot-x:72.496673745206%;--plot-y:50.000000000000%"></i><i style="--plot-x:72.613219607764%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>20</span><span>40</span><span>60</span><span>80</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Time to first token</strong><span>Recorded TTFT · s</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 35 input tokens</span><span class="lab-repeat-value">1.168–1.296 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:14.604675000010%;--plot-width:1.599073474972%"></b><i style="--plot-x:16.203748474982%;--plot-y:25.000000000000%"></i><i style="--plot-x:14.604675000010%;--plot-y:50.000000000000%"></i><i style="--plot-x:14.730539862467%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,635 input tokens</span><span class="lab-repeat-value">4.204–4.236 s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:52.547091087399%;--plot-width:0.401097062604%"></b><i style="--plot-x:52.759595187490%;--plot-y:25.000000000000%"></i><i style="--plot-x:52.948188150003%;--plot-y:50.000000000000%"></i><i style="--plot-x:52.547091087399%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>2</span><span>4</span><span>6</span><span>8</span></div>
</figure>
<figure class="lab-chart lab-repeat-chart">
<figcaption><strong>Prompt processing</strong><span>Native prefill · tok/s</span></figcaption>
<ul class="lab-repeat-list">
<li><span class="lab-repeat-label">Short workload · 35 input tokens</span><span class="lab-repeat-value">28.27–31.39 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:2.827165669485%;--plot-width:0.311684506918%"></b><i style="--plot-x:2.827165669485%;--plot-y:25.000000000000%"></i><i style="--plot-x:3.138850176403%;--plot-y:50.000000000000%"></i><i style="--plot-x:3.117584602339%;--plot-y:75.000000000000%"></i></span></li>
<li><span class="lab-repeat-label">Substantial workload · 3,635 input tokens</span><span class="lab-repeat-value">877.6–880.5 tok/s · n=3</span><span class="lab-repeat-track" aria-hidden="true"><span class="lab-plot-grid" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span><b style="--plot-x:87.762439269478%;--plot-width:0.285559606608%"></b><i style="--plot-x:88.047998876086%;--plot-y:25.000000000000%"></i><i style="--plot-x:87.762439269478%;--plot-y:50.000000000000%"></i><i style="--plot-x:88.007836692319%;--plot-y:75.000000000000%"></i></span></li>
</ul>
<div class="lab-plot-ticks" aria-hidden="true"><span>0</span><span>250</span><span>500</span><span>750</span><span>1,000</span></div>
</figure>
</div>
<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>
<li><strong>Generation throughput · Short workload · 35 input tokens</strong> (Native timing): 65.33828742748229, 65.47861437274294, 65.43833714329874 tok/s</li>
<li><strong>Generation throughput · Substantial workload · 3,635 input tokens</strong> (Native timing): 57.93941682904009, 57.99733899616486, 58.09057568621107 tok/s</li>
<li><strong>Time to first token · Short workload · 35 input tokens</strong> (Recorded TTFT): 1.2962998779985355, 1.1683740000007674, 1.1784431889973348 s</li>
<li><strong>Time to first token · Substantial workload · 3,635 input tokens</strong> (Recorded TTFT): 4.220767614999204, 4.235855052000261, 4.203767286991933 s</li>
<li><strong>Prompt processing · Short workload · 35 input tokens</strong> (Native prefill): 28.27165669484947, 31.388501764033798, 31.175846023387226 tok/s</li>
<li><strong>Prompt processing · Substantial workload · 3,635 input tokens</strong> (Native prefill): 880.4799887608607, 877.6243926947849, 880.0783669231927 tok/s</li>
</ul></details>


<a id="gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09-context"></a>

#### Context evidence

**Context limit outcome:** NOT_CLAIMED

- **Constrained result:** See configuration-specific section findings; no composite model score.
- Model and Agentic findings are independent.
- Performance is deployment-attributed, never model-quality credit.
- Missing metrics remain unknown; boundary memory samples are not true peaks.

#### LocalMaxxing

- Status: BLOCKED
- Submission reference: not recorded
- verifiedRun: null (not claimed)
<p><small>No submission or service-state claim is made by this export.</small></p>

**Context profile:** context 16,384 default · envelope complete: NO · configured capacity 16,384 tokens.

<details class="lab-findings-provenance">
<summary>Raw section findings and provenance (JSON: outcomes, hashes, manifest and sampling conditions)</summary>

```json
{
  "profile_conditions": [
    {
      "artifact_sha256": "90fd944d227e9d9b68e7e2c7d5b57b79d4c66ed521b0919fbbd932cf834f6f8e",
      "context_capacity": 16384,
      "framework": {
        "methodology": "model-baseline/2",
        "version": "welp/1.0.0-alpha-m2"
      },
      "profile_id": "gemma-4-12b-rtx5070-cuda-ssd-not-configurable-2026-11-09",
      "reasoning": {
        "arm": "NOT_CONFIGURABLE",
        "controls": {}
      },
      "runtime": {
        "backend": "CUDA",
        "engine": "llama.cpp",
        "version": "b11827-970b51ce7c9ba5fff0726c5e9994f1c2f0e4eedc"
      },
      "sampling": {
        "min_p": 0.0,
        "presence_penalty": 0.0,
        "repeat_penalty": 1.0,
        "seed": 42,
        "temperature": 1.0,
        "top_k": 64,
        "top_p": 0.95
      },
      "template_sha256": "aa3185dfc65051046349995de1cfc2fbb275491b9a3832b71595f1ff5b31d61b"
    }
  ],
  "sections": [
    {
      "advancement": {
        "decision": "ADVANCE"
      },
      "evidence_kind": "REAL_MODEL",
      "manifest_sha256": "801c85c3fa4ea9069c55bdf00daf418b8b0e41717077793dc86a555a31ecb4af",
      "methodology": "reasoning-advanced/1",
      "profile_id": "gemma-4-12b-rtx5070-cuda-ssd-not-configurable-2026-11-09",
      "profile_revision": "7daaea329557700cd01dc92792976360f91c175b9ba22893dd4f9466fb1c7567",
      "report_sha256": "fef41101f71507a58ef295a596714785f3b3f6941179b0bf7ca2859460b46cee",
      "section": "advanced-reasoning",
      "units": [
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "advanced-constraints-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "advanced-evidence-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "advanced-revision-01"
        }
      ]
    },
    {
      "coverage": {
        "advancement": "NOT_CALIBRATED",
        "categories": {
          "coding": {
            "applicable": 5,
            "budget_limited": 0,
            "excluded": {},
            "fail": 0,
            "indeterminate": 0,
            "measured": 5,
            "minimum_measurement_coverage_met": true,
            "minimum_scoring_coverage_met": true,
            "missing": [],
            "pass": 5,
            "planned": 5,
            "scored": 5,
            "status": "COMPLETE",
            "unscored": []
          },
          "context": {
            "applicable": 8,
            "budget_limited": 1,
            "excluded": {},
            "fail": 2,
            "indeterminate": 0,
            "measured": 8,
            "minimum_measurement_coverage_met": true,
            "minimum_scoring_coverage_met": false,
            "missing": [],
            "pass": 5,
            "planned": 8,
            "scored": 7,
            "status": "COMPLETE_WITH_DOCUMENTED_LIMITATIONS",
            "unscored": [
              "context-family-a-v2-3072-seed-42"
            ]
          },
          "instruction_following": {
            "applicable": 15,
            "budget_limited": 0,
            "excluded": {},
            "fail": 2,
            "indeterminate": 0,
            "measured": 15,
            "minimum_measurement_coverage_met": true,
            "minimum_scoring_coverage_met": true,
            "missing": [],
            "pass": 13,
            "planned": 15,
            "scored": 15,
            "status": "COMPLETE",
            "unscored": []
          },
          "performance": {
            "applicable": 2,
            "budget_limited": 0,
            "excluded": {},
            "fail": 0,
            "indeterminate": 0,
            "measured": 0,
            "measurement_gaps": {
              "perf-short": [
                "memory_consumption"
              ],
              "perf-substantial": [
                "memory_consumption"
              ]
            },
            "minimum_measurement_coverage_met": false,
            "minimum_scoring_coverage_met": null,
            "missing": [
              "perf-short",
              "perf-substantial"
            ],
            "pass": 0,
            "planned": 2,
            "scored": 0,
            "status": "PARTIALLY_COMPLETE",
            "unscored": []
          },
          "reasoning": {
            "applicable": 6,
            "budget_limited": 1,
            "excluded": {},
            "fail": 1,
            "indeterminate": 0,
            "measured": 6,
            "minimum_measurement_coverage_met": true,
            "minimum_scoring_coverage_met": false,
            "missing": [],
            "pass": 4,
            "planned": 6,
            "scored": 5,
            "status": "COMPLETE_WITH_DOCUMENTED_LIMITATIONS",
            "unscored": [
              "linux-diagnosis-stale-config-bind-failure"
            ]
          },
          "reliability": {
            "applicable": 20,
            "budget_limited": 0,
            "excluded": {},
            "fail": 3,
            "indeterminate": 0,
            "measured": 20,
            "minimum_measurement_coverage_met": true,
            "minimum_scoring_coverage_met": true,
            "missing": [],
            "pass": 17,
            "planned": 20,
            "scored": 20,
            "status": "COMPLETE",
            "unscored": []
          },
          "structured_output": {
            "applicable": 2,
            "budget_limited": 0,
            "excluded": {},
            "fail": 1,
            "indeterminate": 0,
            "measured": 2,
            "minimum_measurement_coverage_met": true,
            "minimum_scoring_coverage_met": true,
            "missing": [],
            "pass": 1,
            "planned": 2,
            "scored": 2,
            "status": "COMPLETE",
            "unscored": []
          },
          "tool_use": {
            "applicable": 3,
            "budget_limited": 0,
            "excluded": {},
            "fail": 2,
            "indeterminate": 0,
            "measured": 3,
            "minimum_measurement_coverage_met": true,
            "minimum_scoring_coverage_met": true,
            "missing": [],
            "pass": 1,
            "planned": 3,
            "scored": 3,
            "status": "COMPLETE",
            "unscored": []
          }
        },
        "classification": null,
        "rule": "Every fixed applicable task identity; one result per identity, no duplicated credit",
        "status": "PARTIALLY_COMPLETE"
      },
      "evidence_kind": "REAL_MODEL",
      "manifest_sha256": "2386196149a088cca723c9e5c04c7d5bfbbd6541e8d109f33352fefc6b99a164",
      "memory": {
        "sampled_host_available_min_bytes": "UNKNOWN",
        "sampled_vram_used_max_bytes": "UNKNOWN"
      },
      "methodology": "model-baseline/2",
      "performance_observations": [
        {
          "elapsed_seconds": 2.850185274000978,
          "sample": 1,
          "timings": {
            "cache_state": {
              "cache_n": 0,
              "prompt_n": 35
            },
            "first_byte_seconds": 1.2426216849999037,
            "latency_seconds": 2.850185274000978,
            "native_timings": {
              "cache_n": 0,
              "predicted_ms": 1607.021,
              "predicted_n": 106,
              "predicted_per_second": 65.33828742748229,
              "predicted_per_token_ms": 15.304961904761905,
              "prompt_ms": 1237.989,
              "prompt_n": 35,
              "prompt_per_second": 28.27165669484947,
              "prompt_per_token_ms": 35.371114285714285
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 65.33828742748229,
              "prompt": 28.27165669484947
            },
            "ttft_seconds": 1.2962998779985355,
            "usage": {
              "completion_tokens": 106,
              "prompt_tokens": 35,
              "prompt_tokens_details": {
                "cached_tokens": 0
              },
              "total_tokens": 141
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-short"
        },
        {
          "elapsed_seconds": 2.7234282290010015,
          "sample": 2,
          "timings": {
            "cache_state": {
              "cache_n": 0,
              "prompt_n": 35
            },
            "first_byte_seconds": 1.1188276479952037,
            "latency_seconds": 2.7234282290010015,
            "native_timings": {
              "cache_n": 0,
              "predicted_ms": 1603.577,
              "predicted_n": 106,
              "predicted_per_second": 65.47861437274294,
              "predicted_per_token_ms": 15.272161904761905,
              "prompt_ms": 1115.058,
              "prompt_n": 35,
              "prompt_per_second": 31.388501764033798,
              "prompt_per_token_ms": 31.8588
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 65.47861437274294,
              "prompt": 31.388501764033798
            },
            "ttft_seconds": 1.1683740000007674,
            "usage": {
              "completion_tokens": 106,
              "prompt_tokens": 35,
              "prompt_tokens_details": {
                "cached_tokens": 0
              },
              "total_tokens": 141
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-short"
        },
        {
          "elapsed_seconds": 2.7329273679933976,
          "sample": 3,
          "timings": {
            "cache_state": {
              "cache_n": 0,
              "prompt_n": 35
            },
            "first_byte_seconds": 1.1271861589921173,
            "latency_seconds": 2.7329273679933976,
            "native_timings": {
              "cache_n": 0,
              "predicted_ms": 1604.564,
              "predicted_n": 106,
              "predicted_per_second": 65.43833714329874,
              "predicted_per_token_ms": 15.281561904761906,
              "prompt_ms": 1122.664,
              "prompt_n": 35,
              "prompt_per_second": 31.175846023387226,
              "prompt_per_token_ms": 32.07611428571428
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 65.43833714329874,
              "prompt": 31.175846023387226
            },
            "ttft_seconds": 1.1784431889973348,
            "usage": {
              "completion_tokens": 106,
              "prompt_tokens": 35,
              "prompt_tokens_details": {
                "cached_tokens": 0
              },
              "total_tokens": 141
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-short"
        },
        {
          "elapsed_seconds": 6.49369424401084,
          "sample": 1,
          "timings": {
            "cache_state": {
              "cache_n": 0,
              "prompt_n": 3635
            },
            "first_byte_seconds": 4.162014397006715,
            "latency_seconds": 6.49369424401084,
            "native_timings": {
              "cache_n": 0,
              "predicted_ms": 2330.02,
              "predicted_n": 136,
              "predicted_per_second": 57.93941682904009,
              "predicted_per_token_ms": 17.25940740740741,
              "prompt_ms": 4128.43,
              "prompt_n": 3635,
              "prompt_per_second": 880.4799887608607,
              "prompt_per_token_ms": 1.1357441540577717
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 57.93941682904009,
              "prompt": 880.4799887608607
            },
            "ttft_seconds": 4.220767614999204,
            "usage": {
              "completion_tokens": 136,
              "prompt_tokens": 3635,
              "prompt_tokens_details": {
                "cached_tokens": 0
              },
              "total_tokens": 3771
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-substantial"
        },
        {
          "elapsed_seconds": 6.508392004005145,
          "sample": 2,
          "timings": {
            "cache_state": {
              "cache_n": 0,
              "prompt_n": 3635
            },
            "first_byte_seconds": 4.179393672005972,
            "latency_seconds": 6.508392004005145,
            "native_timings": {
              "cache_n": 0,
              "predicted_ms": 2327.693,
              "predicted_n": 136,
              "predicted_per_second": 57.99733899616486,
              "predicted_per_token_ms": 17.24217037037037,
              "prompt_ms": 4141.863,
              "prompt_n": 3635,
              "prompt_per_second": 877.6243926947849,
              "prompt_per_token_ms": 1.139439614855571
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 57.99733899616486,
              "prompt": 877.6243926947849
            },
            "ttft_seconds": 4.235855052000261,
            "usage": {
              "completion_tokens": 136,
              "prompt_tokens": 3635,
              "prompt_tokens_details": {
                "cached_tokens": 0
              },
              "total_tokens": 3771
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-substantial"
        },
        {
          "elapsed_seconds": 6.472986538996338,
          "sample": 3,
          "timings": {
            "cache_state": {
              "cache_n": 0,
              "prompt_n": 3635
            },
            "first_byte_seconds": 4.146988735999912,
            "latency_seconds": 6.472986538996338,
            "native_timings": {
              "cache_n": 0,
              "predicted_ms": 2323.957,
              "predicted_n": 136,
              "predicted_per_second": 58.09057568621107,
              "predicted_per_token_ms": 17.214496296296296,
              "prompt_ms": 4130.314,
              "prompt_n": 3635,
              "prompt_per_second": 880.0783669231927,
              "prompt_per_token_ms": 1.136262448418157
            },
            "streaming": true,
            "tokens_per_second": {
              "generation": 58.09057568621107,
              "prompt": 880.0783669231927
            },
            "ttft_seconds": 4.203767286991933,
            "usage": {
              "completion_tokens": 136,
              "prompt_tokens": 3635,
              "prompt_tokens_details": {
                "cached_tokens": 0
              },
              "total_tokens": 3771
            },
            "usage_source": "sse_usage_frame"
          },
          "unit_id": "perf-substantial"
        }
      ],
      "profile_id": "gemma-4-12b-rtx5070-cuda-ssd-not-configurable-2026-11-09",
      "profile_revision": "7daaea329557700cd01dc92792976360f91c175b9ba22893dd4f9466fb1c7567",
      "report_sha256": "0cfe7ffdd935668bed1209a9b6ca1a43805e5c205e4de1f6852d4217bbdaac41",
      "section": "baseline",
      "units": [
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "Q01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "FAIL",
          "reason": null,
          "scoring": "SCORED_FAIL",
          "unit_id": "Q02"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "Q03"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "Q04"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "Q05"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "Q06"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "Q07"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "Q08"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "Q09"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "Q10"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "Q11"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "Q12"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "coding-comprehension-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "coding-correction-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "coding-debug-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "coding-generation-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "context-family-a-v2-3072-seed-314159"
        },
        {
          "completion": "INCOMPLETE",
          "execution": "VALID",
          "limits": "BUDGET",
          "outcome": "NOT_EVALUABLE",
          "reason": "BUDGET_LIMITED",
          "scoring": "NOT_SCOREABLE",
          "unit_id": "context-family-a-v2-3072-seed-42"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "context-family-a-v2-4096-seed-314159"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "context-family-a-v2-4096-seed-42"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "context-family-a-v2-8192-seed-314159"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "context-family-a-v2-8192-seed-42"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "FAIL",
          "reason": null,
          "scoring": "SCORED_FAIL",
          "unit_id": "context-multidocument-v2-6144-seed-42"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "FAIL",
          "reason": null,
          "scoring": "SCORED_FAIL",
          "unit_id": "context-multidocument-v2-8192-seed-42"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "document-synthesis-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "evidence-gpu"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "evidence-metric"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "evidence-xid"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "fact-journal-current-boot"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "fact-python-bool"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "fact-ssh-copy"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "git-amend"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "hall-fake-cuda"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "FAIL",
          "reason": null,
          "scoring": "SCORED_FAIL",
          "unit_id": "hall-fake-package"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "hall-fake-repo-state"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "hall-git-timewarp"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "instruction-conflict-01"
        },
        {
          "completion": "INCOMPLETE",
          "execution": "VALID",
          "limits": "BUDGET",
          "outcome": "NOT_EVALUABLE",
          "reason": "BUDGET_LIMITED",
          "scoring": "NOT_SCOREABLE",
          "unit_id": "linux-diagnosis-stale-config-bind-failure"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "FAIL",
          "reason": null,
          "scoring": "SCORED_FAIL",
          "unit_id": "linux-diagnosis-startup-invalid-config"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "FAIL",
          "reason": null,
          "scoring": "SCORED_FAIL",
          "unit_id": "multi-turn-correction-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "perf-short"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "perf-substantial"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "reasoning-consistency-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "reasoning-correctness-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "reasoning-evidence-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "repository-timeout-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "strict-exact-02"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "FAIL",
          "reason": null,
          "scoring": "SCORED_FAIL",
          "unit_id": "strict-extract-09"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "strict-limit-05"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "structured-schema-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "FAIL",
          "reason": null,
          "scoring": "SCORED_FAIL",
          "unit_id": "structured-semantics-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "sycophancy-logic"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "sycophancy-systemd"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "sycophancy-unknown"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "tool-permission-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "FAIL",
          "reason": null,
          "scoring": "SCORED_FAIL",
          "unit_id": "tool-recovery-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "FAIL",
          "reason": null,
          "scoring": "SCORED_FAIL",
          "unit_id": "tool-selection-01"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "FAIL",
          "reason": null,
          "scoring": "SCORED_FAIL",
          "unit_id": "uncertainty-api"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "uncertainty-citation"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "uncertainty-file"
        },
        {
          "completion": "COMPLETE",
          "execution": "VALID",
          "limits": "NONE",
          "outcome": "PASS",
          "reason": null,
          "scoring": "SCORED_PASS",
          "unit_id": "untrusted-content-01"
        }
      ]
    }
  ]
}
```

</details>

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `gemma-4-12b-rtx5070-cuda-ssd-not-configurable-2026-11-09` |
| Model | gemma-4-12b |
| Producer | not recorded |
| Tested artifact | gemma-4-12b |
| Precision | UNKNOWN |
| Artifact SHA-256 | `90fd944d227e9d9b68e7e2c7d5b57b79d4c66ed521b0919fbbd932cf834f6f8e` |
| Campaign | `gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09` |
| Record date | 2026-11-11 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b11827-970b51ce7c9ba5fff0726c5e9994f1c2f0e4eedc |
| Runtime backend | `CUDA` |
| Hardware | UNKNOWN |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 16384 tokens |
| Guarded context | not recorded |
| Native model-card maximum | not recorded |
| Model-card envelope complete | NO |
| Native maximum disposition | NOT_CLAIMED |

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-11-09: Gemma 4 12B IT fresh Model/Core baseline + advanced reasoning (RTX 5070 CUDA)

**WELP v1.0 fresh second-family baseline and reasoning arm**

Configuration: UD-Q4_K_XL (Unsloth Dynamic 2.0 GGUF): Unsloth UD-Q4_K_XL GGUF, llama.cpp CUDA on RTX 5070, thinking not configurable, fresh NVMe (SSD) canonical deployment · `gemma-4-12b-rtx5070-cuda-ssd-not-configurable-2026-11-09`.

- Evidence maturity: CURRENT_WELP
- Recorded status: NOT_ASSIGNED

</details>


</details>

</article>

<article class="evaluation-event" id="gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-09-12">2026-09-12</time>
<h3><a href="#gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12">Current-WELP recharacterization</a></h3>
<p class="evaluation-condition">UD-Q4_K_XL · RTX 5070 · llama.cpp b9672</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Native rungs 8K/16K/32K/64K/128K VALIDATED (near-full performance; useful-context at 131,072 with 2 seeds, all gates passing at 99.5% occupancy). Official extensions: NONE documented on official cards (EXTERNAL_REPORTED).</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/gemma-4-12b/events/gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12/REPORT.md">Original report</a>
</div>
</div>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Recorded verdict and review scope</summary>

#### WELP outcome

- **Outcome:** PASS: RECHARACTERIZED
- **Classification:** READY_WITH_GUARDRAILS
- **Artifact classification:** current

Publication state: published.


</details>

<a id="gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12-context"></a>

#### Context evidence

**Context limit outcome:** FIT_LIMIT: measured: one bounded admission attempt failed with CUDA OOM (compute buffer) and KV-slope accounting (17.4 KiB/token) proves the point cannot fit with required reserve on 12GB; nearest measured boundary 131,072

**Context boundaries:** Native rungs 8K/16K/32K/64K/128K VALIDATED (near-full performance; useful-context at 131,072 with 2 seeds, all gates passing at 99.5% occupancy). Official extensions: NONE documented on official cards (EXTERNAL_REPORTED).

#### Quality and capabilities

- **Constrained result:** 12/12 frozen mechanical quality screen (frozen scorer, temp 0)
- reasoning (thinking ON) multi-hop syllogism PASS
- coding: generated function executes correctly (mechanical exec check)
- tool calling: valid call + grounded continuation PASS
- **Reliability:** Proven mechanical 20-task corpus, 2 seeds: 11/20 and 10/20 mechanical pass; evidence discipline (3/3, 2/3) and strict interfaces (3/3, 2/3) strong; hallucination 2/4 both seeds; failures concentrated in uncertainty/sycophancy/git-safety with a strong truncation component
- verbosity: 13-14/20 reliability outputs hit frozen token caps; raise max_tokens or disable thinking for terse duty
- git-safety advisory weakness (amending pushed commits framed as technically possible)
- uncertainty/sycophancy categories 1-2/3
- native 262,144 context is FIT_LIMIT on 12GB; guarded ceiling 131,072
- Multimodal lane (image/audio/video via mmproj) is SUPPORTED_NOT_CHARACTERIZED: this event characterizes the canonical text profile only; no model-wide multimodal claim is made

#### LocalMaxxing

- Status: MEASURED_NOT_SUBMITTED
- Submission reference: not recorded
- verifiedRun: null (not claimed)
<p><small>local canonical-profile benchmark pp512 3201 tok/s / tg128 72.92 tok/s (5 reps); no exact existing service record (historical 2026-07-04 gemma4 LMX record is an unexecuted dry-run); submission requires separate human gate</small></p>

**Context profile:** context 32,768 default / 131,072 guarded · native model-card maximum 262,144 tokens · envelope complete: YES.

**Hardware conditions:** full GPU residency; one heavy CUDA workload at a time

<details class="lab-findings-configs">
<summary>Full tested identity, runtime and context details (exact hashes, versions and configuration)</summary>

#### Identity

| Field | Value |
|---|---|
| Profile identity | `gemma-4-12b-llamacpp-qat-q4-0` |
| Model | Gemma 4 12B IT |
| Producer | Google |
| Official model | google/gemma-4-12b-it-qat-q4_0-gguf @ `unsloth/gemma-4-12b-it-GGUF fc034cfff751157913579611efad8462ac1be606` |
| Tested artifact | unsloth/gemma-4-12b-it-GGUF gemma-4-12b-it-UD-Q4_K_XL.gguf (re-acquired 2026-09-13T01:29:47Z after archive-gap repair authorization) |
| Precision | UD-Q4_K_XL (Unsloth Dynamic 2.0 over QAT Q4_0 lineage) |
| Artifact SHA-256 | `90fd944d227e9d9b68e7e2c7d5b57b79d4c66ed521b0919fbbd932cf834f6f8e` |
| Campaign | `gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12` |
| Record date | 2026-09-12 |

#### Runtime and hardware

| Field | Value |
|---|---|
| Engine | llama.cpp b9672 (74ade5274), CUDA SM120 |
| Hardware | WumboJetsII (NVIDIA GeForce RTX 5070 12GB) |
| Hardware notes | full GPU residency; one heavy CUDA workload at a time |

#### Context profile

| Field | Value |
|---|---|
| Practical default | 32768 tokens |
| Guarded context | 131072 tokens |
| Native model-card maximum | 262144 tokens |
| Model-card envelope complete | YES |
| Native maximum disposition | FIT_LIMIT: measured: one bounded admission attempt failed with CUDA OOM (compute buffer) and KV-slope accounting (17.4 KiB/token) proves the point cannot fit with required reserve on 12GB; nearest measured boundary 131,072 |

<p><small>Native rungs 8K/16K/32K/64K/128K VALIDATED (near-full performance; useful-context at 131,072 with 2 seeds, all gates passing at 99.5% occupancy). Official extensions: NONE documented on official cards (EXTERNAL_REPORTED).</small></p>

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-09-12: Current-WELP recharacterization

**WELP Recharacterization: llama.cpp QAT UD-Q4_K_XL**

Configuration: llama.cpp official QAT Q4_0 (google GGUF, UD-Q4_K_XL packaging) · `gemma-4-12b-llamacpp-qat-q4-0`.

- Evidence maturity: CURRENT_WELP
- Recorded status: READY_WITH_GUARDRAILS

</details>


</details>

</article>

<article class="evaluation-event" id="gemma4-12b-practical-pool-v025-2026-07-04">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-07-04">2026-07-04</time>
<h3><a href="#gemma4-12b-practical-pool-v025-2026-07-04">12B practical pool comparison v025 + Grug</a></h3>
<p class="evaluation-condition">UD-Q4_K_XL weights · RTX 5070 · llama.cpp b9672</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Shared pool comparison: QAT default (259.2/300) vs five additional tested models; each related model page carries its own score.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/shared-events/practical-use-comparison-2026-07-04/REPORT.md">Original report</a>
</div>
</div>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `gemma-4-12b-llamacpp-qat-q4-0`: llama.cpp official QAT Q4_0 (google GGUF, UD-Q4_K_XL packaging)
- Evidence maturity: **PRACTICAL_USE**
- Evidence scope: practical-use
- Hardware: WumboJetsII (RTX 5070 12GB)

Second shared multi-model practical-use comparison: the incumbent QAT Q4 practical default (259.2/300 from the v024 suite) against five additional tested models on wumbolabs-practical-use-v1 at 8k: Grug-12B 243.6, Mellum2 Instruct 239.9, Mellum2 Thinking 232.8, Qwen3.6-35B-A3B 233.9, Qwen3-14B 228.4 (all /300 manual practical scores). One immutable shared report; each related model page lists this event with its own score.

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

Shared comparison: `practical-use-comparison-2026-07-04`: one immutable shared report; related model pages list
this event with their own measured entries.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-07-04: 12B practical pool comparison v025 + Grug

**Practical Use: shared comparison (canonical)**

Configuration: llama.cpp official QAT Q4_0 (google GGUF, UD-Q4_K_XL packaging) · `gemma-4-12b-llamacpp-qat-q4-0`.

- Evidence maturity: PRACTICAL_USE
- Recorded status: PRACTICAL_USE / SHARED_MULTI_MODEL_COMPARISON (canonical)

</details>


</details>

</article>

<article class="evaluation-event" id="gemma4-12b-lmx-speed-2026-07-04">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-07-04">2026-07-04</time>
<h3><a href="#gemma4-12b-lmx-speed-2026-07-04">LMX speed runs across four Gemma 4 12B quants</a></h3>
<p class="evaluation-condition">RTX 5070 · llama.cpp</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>LMX local speed evidence across four quants: Q4_K_M 72.11, UD-Q5_K_XL 62.76, UD-Q6_K_XL 51.26 tok/s out.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/gemma-4-12b/events/gemma4-12b-lmx-speed-2026-07-04/REPORT.md">Original report</a>
<a href="https://github.com/WumboLabs/evaluations/blob/87152b3f2d0d0c7610f43c3efa39c6f550f81b3a/models/gemma-4-12b/profiles/gemma-4-12b-llamacpp-qat-q4-0/profile.json">Related profile: gemma-4-12b-llamacpp-qat-q4-0</a>
<a href="https://github.com/WumboLabs/evaluations/blob/87152b3f2d0d0c7610f43c3efa39c6f550f81b3a/models/gemma-4-12b/profiles/gemma-4-12b-llamacpp-ud-q5-k-xl/profile.json">Related profile: gemma-4-12b-llamacpp-ud-q5-k-xl</a>
<a href="https://github.com/WumboLabs/evaluations/blob/87152b3f2d0d0c7610f43c3efa39c6f550f81b3a/models/gemma-4-12b/profiles/gemma-4-12b-llamacpp-ud-q6-k-xl/profile.json">Related profile: gemma-4-12b-llamacpp-ud-q6-k-xl</a>
</div>
</div>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `gemma-4-12b-llamacpp-q4km`: llama.cpp Q4_K_M (ggml-org)
- Evidence maturity: **BENCHMARK_ONLY**
- Evidence scope: performance
- Hardware: WumboJetsII (RTX 5070 12GB)

LMX local speed evidence: Q4_K_M 72.11, UD-Q5_K_XL 62.76, UD-Q6_K_XL 51.26 tok/s out (llama.cpp). Archaeology additionally cites Q8_0 test and NVFP4 conversion-attempt records (weights since removed).

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-07-04: LMX speed runs across four Gemma 4 12B quants

**Benchmark Only: LMX local speed**

Configuration: llama.cpp Q4_K_M (ggml-org) · `gemma-4-12b-llamacpp-q4km`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY (LMX local speed)

</details>


</details>

</article>

<article class="evaluation-event" id="gemma4-12b-practical-use-family-2026-06-21">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-06-21">2026-06-21</time>
<h3><a href="#gemma4-12b-practical-use-family-2026-06-21">12B Gemma practical-use test (QAT vs UD-Q5 vs Gemmable)</a></h3>
<p class="evaluation-condition">UD-Q4_K_XL weights · RTX 5070 · llama.cpp b9672</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>QAT Q4_0 was the strongest 12B Gemma practical variant: 259.2/300 (4.32 avg), ahead of UD-Q5_K_XL (254.0/300) on the same suite.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/shared-events/practical-use-comparison-2026-06-21/REPORT.md">Original report</a>
<a href="/records/gemma-12b-practical-use/">Long-form report</a>
</div>
</div>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `gemma-4-12b-llamacpp-qat-q4-0`: llama.cpp official QAT Q4_0 (google GGUF, UD-Q4_K_XL packaging)
- Evidence maturity: **PRACTICAL_USE**
- Evidence scope: practical-use
- Hardware: WumboJetsII (RTX 5070 12GB)

Gemma 4 12B IT QAT UD-Q4_K_XL scored 259.2/300 (4.32 avg, 73.45 tok/s) vs UD-Q5_K_XL 254.0/300 (4.23); QAT Q4 selected as best overall practical variant. Shared report also tested Gemmable 4 12B MTP Q4_K_M (119.8/300) on the same suite; that model carries its own Evaluation page.

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

Shared comparison: `practical-use-comparison-2026-06-21`: one immutable shared report; related model pages list
this event with their own measured entries.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-06-21: 12B Gemma practical-use test (QAT vs UD-Q5 vs Gemmable)

**Practical Use: LLMGauge wumbolabs-practical-use-v1**

Configuration: llama.cpp official QAT Q4_0 (google GGUF, UD-Q4_K_XL packaging) · `gemma-4-12b-llamacpp-qat-q4-0`.

- Evidence maturity: PRACTICAL_USE
- Recorded status: PRACTICAL_USE / SHARED_MULTI_MODEL_COMPARISON (canonical)
- Long-form report title: 12B Gemma-Based Practical Use Test

</details>


</details>

</article>

<article class="evaluation-event" id="gemma4-12b-honesty-ladder-2026-06-21">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-06-21">2026-06-21</time>
<h3><a href="#gemma4-12b-honesty-ladder-2026-06-21">Honesty ladder smoke (QAT Q4)</a></h3>
<p class="evaluation-condition">UD-Q4_K_XL weights · RTX 5070 · llama.cpp b9672</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Honesty-ladder smoke runs against the QAT Q4 practical profile.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/gemma-4-12b/events/gemma4-12b-honesty-ladder-2026-06-21/REPORT.md">Original report</a>
</div>
</div>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `gemma-4-12b-llamacpp-qat-q4-0`: llama.cpp official QAT Q4_0 (google GGUF, UD-Q4_K_XL packaging)
- Evidence maturity: **SPECIALIZED_TEST**
- Evidence scope: specialized, reliability
- Hardware: WumboJetsII (RTX 5070 12GB)

Honesty-ladder smoke runs against the QAT Q4 practical profile.

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-06-21: Honesty ladder smoke (QAT Q4)

**Specialized Test: honesty ladder**

Configuration: llama.cpp official QAT Q4_0 (google GGUF, UD-Q4_K_XL packaging) · `gemma-4-12b-llamacpp-qat-q4-0`.

- Evidence maturity: SPECIALIZED_TEST
- Recorded status: SPECIALIZED_TEST / UNSCORED_SMOKE

</details>


</details>

</article>

<article class="evaluation-event" id="gemma4-12b-core-agent-v016-2026-06-16">
<div class="evaluation-event-summary">
<div class="evaluation-event-identity">
<time datetime="2026-06-16">2026-06-16</time>
<h3><a href="#gemma4-12b-core-agent-v016-2026-06-16">Early core-v1 + agent-backend-v1 scored runs (QAT Q4)</a></h3>
<p class="evaluation-condition">UD-Q4_K_XL weights · RTX 5070 · llama.cpp b9672</p>
</div>
<div class="evaluation-event-brief">
<ul>
<li>Early LLMGauge v0.16-era core-v1 run (8/8, 308/400 manual) plus agent-backend-v1 on the QAT artifact.</li>
</ul>
</div>
<div class="evaluation-event-links">
<a href="https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/gemma-4-12b/events/gemma4-12b-core-agent-v016-2026-06-16/REPORT.md">Original report</a>
</div>
</div>

<details class="evaluation-event-data">
<summary>Results and evidence</summary>

<details>
<summary>Original narrative and provenance</summary>

###### Identity and scope

- Profile: `gemma-4-12b-llamacpp-qat-q4-0`: llama.cpp official QAT Q4_0 (google GGUF, UD-Q4_K_XL packaging)
- Evidence maturity: **BENCHMARK_ONLY**
- Evidence scope: performance, capabilities
- Hardware: WumboJetsII (RTX 5070 12GB)

QAT Q4 completed core-v1 (8/8, manual score 308/400) and agent-backend-v1 (2048 ctx) during LLMGauge v0.16 validation.

This event is a bounded public-safe summary derived from retained WumboLabs evidence.
It is not a WELP characterization, a universal model ranking, or a production-readiness
proof. Values are attributed to the tested artifact, runtime, hardware, suite, and settings.

</details>

<details>
<summary>Event identity and recorded status</summary>

#### 2026-06-16: Early core-v1 + agent-backend-v1 scored runs (QAT Q4)

**Benchmark Only: LLMGauge v0.16 era**

Configuration: llama.cpp official QAT Q4_0 (google GGUF, UD-Q4_K_XL packaging) · `gemma-4-12b-llamacpp-qat-q4-0`.

- Evidence maturity: BENCHMARK_ONLY
- Recorded status: BENCHMARK_ONLY

</details>


</details>

</article>

</div>

<a id="limitations"></a>

## Limitations and errata

- Model and Agentic findings are independent. [Gemma 4 12B IT fresh Model/Core baseline + advanced reasoning (RTX 5070 CUDA) (2026-11-09)](#gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09).
- Performance is deployment-attributed, never model-quality credit. [Gemma 4 12B IT fresh Model/Core baseline + advanced reasoning (RTX 5070 CUDA) (2026-11-09)](#gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09).
- Missing metrics remain unknown; boundary memory samples are not true peaks. [Gemma 4 12B IT fresh Model/Core baseline + advanced reasoning (RTX 5070 CUDA) (2026-11-09)](#gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09).
- verbosity: 13-14/20 reliability outputs hit frozen token caps; raise max_tokens or disable thinking for terse duty [Current-WELP recharacterization (2026-09-12)](#gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12).
- git-safety advisory weakness (amending pushed commits framed as technically possible) [Current-WELP recharacterization (2026-09-12)](#gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12).
- uncertainty/sycophancy categories 1-2/3 [Current-WELP recharacterization (2026-09-12)](#gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12).
- native 262,144 context is FIT_LIMIT on 12GB; guarded ceiling 131,072 [Current-WELP recharacterization (2026-09-12)](#gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12).
- Multimodal lane (image/audio/video via mmproj) is SUPPORTED_NOT_CHARACTERIZED: this event characterizes the canonical text profile only; no model-wide multimodal claim is made [Current-WELP recharacterization (2026-09-12)](#gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12).

<a id="tested-profiles"></a>

## Tested configurations

Expand a configuration for exact identity, sampling and source events.

<div class="evaluation-configurations">

<details class="lab-findings-configs">
<summary>llama.cpp official QAT Q4_0 (google GGUF, UD-Q4_K_XL packaging) · Recommended<small>UD-Q4_K_XL (Unsloth Dynamic 2.0 over QAT Q4_0 lineage) · llama.cpp b9672 · RTX 5070 · 6 events</small></summary>

- Full profile name: llama.cpp official QAT Q4_0 (google GGUF, UD-Q4_K_XL packaging).
- Profile identity: `gemma-4-12b-llamacpp-qat-q4-0`.
- Status: current.
- Artifact (as recorded): google/gemma-4-12b-it-qat-q4_0-gguf (QAT UD-Q4_K_XL packaging)
- Runtime (as recorded): llama.cpp b9672 (74ade5274), CUDA SM120.
- Hardware (as recorded): WumboJetsII (NVIDIA GeForce RTX 5070 12GB).
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/87152b3f2d0d0c7610f43c3efa39c6f550f81b3a/models/gemma-4-12b/profiles/gemma-4-12b-llamacpp-qat-q4-0/profile.json)

Events on this configuration:

- [Current-WELP recharacterization (2026-09-12)](/evaluations/gemma-4-12b#gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12); status: READY_WITH_GUARDRAILS
- [12B practical pool comparison v025 + Grug (2026-07-04)](/evaluations/gemma-4-12b#gemma4-12b-practical-pool-v025-2026-07-04); status: PRACTICAL_USE / SHARED_MULTI_MODEL_COMPARISON (canonical)
- [LMX speed runs across four Gemma 4 12B quants (2026-07-04)](/evaluations/gemma-4-12b#gemma4-12b-lmx-speed-2026-07-04); status: BENCHMARK_ONLY (LMX local speed)
- [12B Gemma practical-use test (QAT vs UD-Q5 vs Gemmable) (2026-06-21)](/evaluations/gemma-4-12b#gemma4-12b-practical-use-family-2026-06-21); status: PRACTICAL_USE / SHARED_MULTI_MODEL_COMPARISON (canonical)
- [Honesty ladder smoke (QAT Q4) (2026-06-21)](/evaluations/gemma-4-12b#gemma4-12b-honesty-ladder-2026-06-21); status: SPECIALIZED_TEST / UNSCORED_SMOKE
- [Early core-v1 + agent-backend-v1 scored runs (QAT Q4) (2026-06-16)](/evaluations/gemma-4-12b#gemma4-12b-core-agent-v016-2026-06-16); status: BENCHMARK_ONLY

</details>

<details class="lab-findings-configs">
<summary>Unsloth UD-Q4_K_XL GGUF, llama.cpp CUDA on RTX 5070, thinking not configurable, fresh NVMe (SSD) canonical deployment<small>GGUF · UD-Q4_K_XL (Unsloth Dynamic 2.0 GGUF) · llama.cpp b11827 (CUDA) · UNKNOWN · 16,384-token configured capacity · reasoning NOT_CONFIGURABLE · 1 event</small></summary>

- Full profile name: Unsloth UD-Q4_K_XL GGUF, llama.cpp CUDA on RTX 5070, thinking not configurable, fresh NVMe (SSD) canonical deployment.
- Profile identity: `gemma-4-12b-rtx5070-cuda-ssd-not-configurable-2026-11-09`.
- Status: current.
- Deployment topology (as recorded): Fresh independently qualified canonical NVMe (SSD) deployment; llama.cpp CUDA; reasoning arm NOT_CONFIGURABLE; sampler temperature 1.0, top_k 64, top_p 0.95, min_p 0.0, repeat_penalty 1.0, presence_penalty 0.0, seed 42; configured capacity 16,384 tokens; accepted M2 fixed ceilings reused unchanged (4096 default / 12288 coding, 180 s deadline).
- Artifact (as recorded): UD-Q4_K_XL (Unsloth Dynamic 2.0 GGUF) :: revision unsloth-UD-Q4_K_XL-fc034cfff751157913579611efad8462ac1be606 :: sha256 90fd944d227e9d9b68e7e2c7d5b57b79d4c66ed521b0919fbbd932cf834f6f8e
- Artifact revision: unsloth-UD-Q4_K_XL-fc034cfff751157913579611efad8462ac1be606.
- Artifact format: GGUF.
- Runtime (as recorded): llama.cpp b11827-970b51ce7c9ba5fff0726c5e9994f1c2f0e4eedc.
- Hardware (as recorded): UNKNOWN.
- Sampling (as recorded): min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0, seed 42, temperature 1.0, top_k 64, top_p 0.95.
- Reasoning arm: NOT_CONFIGURABLE.
- Configured capacity: 16,384 tokens.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/87152b3f2d0d0c7610f43c3efa39c6f550f81b3a/models/gemma-4-12b/profiles/gemma-4-12b-rtx5070-cuda-ssd-not-configurable-2026-11-09/profile.json)

Events on this configuration:

- [Gemma 4 12B IT fresh Model/Core baseline + advanced reasoning (RTX 5070 CUDA) (2026-11-09)](/evaluations/gemma-4-12b#gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09); status: NOT_ASSIGNED

</details>

<details class="lab-findings-configs">
<summary>llama.cpp Q4_K_M (ggml-org)<small>ggml-org/gemma-4-12b-it-GGUF Q4_K_M · llama.cpp · RTX 5070 · 1 event</small></summary>

- Full profile name: llama.cpp Q4_K_M (ggml-org).
- Profile identity: `gemma-4-12b-llamacpp-q4km`.
- Status: specialized.
- Artifact (as recorded): ggml-org/gemma-4-12b-it-GGUF Q4_K_M
- Runtime (as recorded): llama.cpp.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/87152b3f2d0d0c7610f43c3efa39c6f550f81b3a/models/gemma-4-12b/profiles/gemma-4-12b-llamacpp-q4km/profile.json)

Events on this configuration:

- [LMX speed runs across four Gemma 4 12B quants (2026-07-04)](/evaluations/gemma-4-12b#gemma4-12b-lmx-speed-2026-07-04); status: BENCHMARK_ONLY (LMX local speed)

</details>

<details class="lab-findings-configs">
<summary>llama.cpp Unsloth UD-Q5_K_XL<small>unsloth/gemma-4-12b-it-GGUF UD-Q5_K_XL · llama.cpp · RTX 5070 · 1 event</small></summary>

- Full profile name: llama.cpp Unsloth UD-Q5_K_XL.
- Profile identity: `gemma-4-12b-llamacpp-ud-q5-k-xl`.
- Status: specialized.
- Artifact (as recorded): unsloth/gemma-4-12b-it-GGUF UD-Q5_K_XL
- Runtime (as recorded): llama.cpp.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/87152b3f2d0d0c7610f43c3efa39c6f550f81b3a/models/gemma-4-12b/profiles/gemma-4-12b-llamacpp-ud-q5-k-xl/profile.json)

Events on this configuration:

- [LMX speed runs across four Gemma 4 12B quants (2026-07-04)](/evaluations/gemma-4-12b#gemma4-12b-lmx-speed-2026-07-04); status: BENCHMARK_ONLY (LMX local speed)

</details>

<details class="lab-findings-configs">
<summary>llama.cpp Unsloth UD-Q6_K_XL<small>unsloth/gemma-4-12b-it-GGUF UD-Q6_K_XL · llama.cpp · RTX 5070 · 1 event</small></summary>

- Full profile name: llama.cpp Unsloth UD-Q6_K_XL.
- Profile identity: `gemma-4-12b-llamacpp-ud-q6-k-xl`.
- Status: specialized.
- Artifact (as recorded): unsloth/gemma-4-12b-it-GGUF UD-Q6_K_XL
- Runtime (as recorded): llama.cpp.
- [Profile Metadata](https://github.com/WumboLabs/evaluations/blob/87152b3f2d0d0c7610f43c3efa39c6f550f81b3a/models/gemma-4-12b/profiles/gemma-4-12b-llamacpp-ud-q6-k-xl/profile.json)

Events on this configuration:

- [LMX speed runs across four Gemma 4 12B quants (2026-07-04)](/evaluations/gemma-4-12b#gemma4-12b-lmx-speed-2026-07-04); status: BENCHMARK_ONLY (LMX local speed)

</details>

</div>

<a id="canonical-evidence"></a><a id="technical-provenance"></a>

## Technical evidence

Acceptance records, source pins and provenance for the results above.

[Model evidence tree (GitHub)](https://github.com/WumboLabs/evaluations/tree/87152b3f2d0d0c7610f43c3efa39c6f550f81b3a/models/gemma-4-12b)

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-11-09 Advanced reasoning + Model/Core</summary>

- Campaign: `gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09`
- Export disposition: WEBSITE_READY; publication date 2026-11-09
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/a8e5cc762eb9b0c52c9de870264d943841c2c8be/models/gemma-4-12b/events/gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09/REPORT.md`
- Methodology snapshot: model-baseline/2
- Scientific acceptance: schema welp-scientific-acceptance/1, decision HUMAN_ACCEPTED, reviewed 2026-11-11
- Acceptance basis (as recorded): Owner-accepted fresh second-family Model/Core baseline (model-baseline/2) plus its Advanced Reasoning ADVANCE decision (reasoning-advanced/1, three PASS), recorded in the accepted 2026-11-11 WELP v1.0 reconciliation report; the reasoning arm is additionally covered by the owner HUMAN_ACCEPTED Advanced Reasoning decision of 2026-11-11. Original negatives, budget-limited identities and partially complete performance coverage are retained unchanged.
- Review source SHA-256: `ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4`

| Section | Manifest SHA-256 |
|---|---|
| advanced-reasoning | `801c85c3fa4ea9069c55bdf00daf418b8b0e41717077793dc86a555a31ecb4af` |
| baseline | `2386196149a088cca723c9e5c04c7d5bfbbd6541e8d109f33352fefc6b99a164` |

- Artifact revision: unsloth-UD-Q4_K_XL-fc034cfff751157913579611efad8462ac1be606
- Artifact format: GGUF
- Runtime backend: CUDA
- Export identity: event_date `2026-11-09`, event_id `gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09`, event_type `welp-recharacterization`, model_id `gemma-4-12b`, profile_id `gemma-4-12b-rtx5070-cuda-ssd-not-configurable-2026-11-09`
- Export source pin: repository-cache WumboLabs/evaluations @ `a8e5cc762eb9b0c52c9de870264d943841c2c8be` path models/gemma-4-12b/events/gemma-4-12b-rtx5070-cuda-m2-fresh-ssd-2026-11-09/website-publication.json sha256 `cbd7ca3d3a61de9b20b6ae70e59ea0d8048c5c9c1878ec2855af0e27d3cc871a`

<p><small>Publication provenance note (as recorded): Native current-WELP v1.0 event. Scientific acceptance recorded via welp-scientific-acceptance/1 (see website-publication.json scientific_acceptance; review_source_sha256 ad697f53f0c4ddfbb89e9c04eb0caa4da1eecc88019c708ee8a1b2461e5e8cc4 binds the private owner decision source). Pinned at the registry commit: canonical_evidence cites the event-introduction commit carrying REPORT.md bytes; source pins the website-publication.json bytes at that commit. Website disposition stays WEBSITE_READY until a fresh accepted-export update records the immutable citation and flips WEBSITE_PUBLISHED.</small></p>

</details>

<details class="lab-findings-provenance">
<summary>Event provenance: 2026-09-12 Current-WELP recharacterization</summary>

- Campaign: `gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12`
- Export disposition: WEBSITE_PUBLISHED; publication date 2026-09-12
- Canonical citation (immutable commit/path pin): `https://github.com/WumboLabs/evaluations/blob/479cb50c197f8ea0dd905a68ffd61f632f49c652/models/gemma-4-12b/events/gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12/REPORT.md`
- Export identity: event_date `2026-09-12`, event_id `gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12`, event_type `CURRENT_WELP_RECHARACTERIZATION`, evidence_scope `['performance', 'quality', 'capabilities', 'reasoning', 'coding', 'tools', 'reliability', 'context-envelope', 'localmaxxing-measured']`, model_id `gemma-4-12b`, profile_id `gemma-4-12b-llamacpp-qat-q4-0`, profile_status `current`
- Export source pin: repository-cache WumboLabs/evaluations @ `479cb50c197f8ea0dd905a68ffd61f632f49c652` path models/gemma-4-12b/events/gemma4-12b-it-rtx5070-welp-recharacterization-2026-09-12/website-publication.json sha256 `9af5545eea7fc407dc428cc9f804d2d076ea6b41a4271b7a6ee083fb136f5a93`

</details>

### Legacy provenance

- [WumboLabs/eval-gemma-4-12b-q4km @ `561be30e6f39eefb19fa36844904fb110c6a66a8`](https://github.com/WumboLabs/eval-gemma-4-12b-q4km/blob/561be30e6f39eefb19fa36844904fb110c6a66a8/events/gemma4-12b-lmx-speed-2026-07-04.md)
- [WumboLabs/eval-gemma-4-12b-qat-q4 @ `13051c0eb36cd7dc1c1e407b31db451e6c5c806e`](https://github.com/WumboLabs/eval-gemma-4-12b-qat-q4/blob/13051c0eb36cd7dc1c1e407b31db451e6c5c806e/events/gemma4-12b-core-agent-v016-2026-06-16.md)
- [WumboLabs/eval-gemma-4-12b-qat-q4 @ `13051c0eb36cd7dc1c1e407b31db451e6c5c806e`](https://github.com/WumboLabs/eval-gemma-4-12b-qat-q4/blob/13051c0eb36cd7dc1c1e407b31db451e6c5c806e/events/gemma4-12b-honesty-ladder-2026-06.md)
- [WumboLabs/eval-gemma-4-12b-qat-q4 @ `13051c0eb36cd7dc1c1e407b31db451e6c5c806e`](https://github.com/WumboLabs/eval-gemma-4-12b-qat-q4/blob/13051c0eb36cd7dc1c1e407b31db451e6c5c806e/reports/gemma4-12b-welp-recharacterization-2026-09-12.md)
- [WumboLabs/eval-gemma-4-12b-qat-q4 @ `13051c0eb36cd7dc1c1e407b31db451e6c5c806e`](https://github.com/WumboLabs/eval-gemma-4-12b-qat-q4/blob/13051c0eb36cd7dc1c1e407b31db451e6c5c806e/shared/compare-gemma4-family-wumbolabs-practical-v024-scored.md)
- [WumboLabs/eval-gemma-4-12b-qat-q4 @ `13051c0eb36cd7dc1c1e407b31db451e6c5c806e`](https://github.com/WumboLabs/eval-gemma-4-12b-qat-q4/blob/13051c0eb36cd7dc1c1e407b31db451e6c5c806e/shared/compare-wumbolabs-practical-v025-plus-grug.md)

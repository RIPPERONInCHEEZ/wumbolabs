# Evaluation publication workflow

The website is a derivative of accepted public scientific evidence, never a second
source of model facts. The canonical operating contract lives in
[WELP publication documentation](https://github.com/WumboLabs/welp/blob/main/docs/publication.md).

## Four layers and scientific identity

- **Website** `https://wumbolabs.dev/evaluations/`: human discovery and ordinary sharing.
- **WumboLabs/evaluations**: canonical public registry, reports, profile metadata,
  public-safe supporting artifacts, and exact scientific citations.
- **Local `research/model-evaluations/`**: working/raw science and authoritative
  campaign evidence. Resolve conflicts there and publish attributed corrections.
- **NAS model archive**: large model artifacts, not website or Git content.

One `model_id` identifies one Evaluation page; `profile_id` identifies a materially
distinct tested artifact/runtime/deployment surface; `event_id` identifies an
immutable dated event. A profile is **not** a repository boundary. Never create an
`eval-*` repository. Multiple profiles and events live in WumboLabs/evaluations.
Shared comparisons are stored once under `shared-events/<shared_event_id>/`, with
related model/profile IDs and no fabricated scientific owner. Website display
attribution preserves existing model-page placement and per-surface precedence.

## One registry; deterministic derivatives

The central `registry.json` is authoritative for publication topology and identity.
`data/evaluations-source.json` pins its repository, **full 40-character commit SHA**,
relative path, and SHA-256. Each event's report and source have independent immutable
commit/path pins; structured and narrative sources additionally pin SHA-256.

`scripts/evaluations_source.py` fetches that exact registry and verifies every source
hash before materializing:

- `data/labs-registry.json` v3 — generated; never hand-edit.
- `data/generated/evaluations-exports/*.json` — byte-identical frozen source exports.
- `data/labs-events/*.md` — narrative derivatives with migrated evidence links.

`scripts/sync_labs.py` consumes those derivatives. For every new or updated
evaluation, it uses the standard model-page renderer,
`scripts/labs_findings_render.py`, to generate findings, tested configurations,
and applicable charts. It also writes the existing model/event/freshness datasets,
compatibility stubs, `_redirects`, and route map. Review the output; do not
hand-author model pages, charts, or website-only datasets. Zola builds static
artifacts. A second sync must change zero files; `--check` writes nothing and
fails if the central projection or rendered outputs are stale.

Historical exports retain optional identity, legacy `profile_repo`, and original
canonical URLs unchanged. Only the in-memory rendered derivative overlays the new
central citation. Legacy v2/local-export and GitHub-raw consumers remain supported
for frozen fixtures; they are not the current publication path. GitHub-raw sources
must match their hash pins too. Never hand-edit cached exports to resolve a conflict.

Current findings follow each event's `evidence_scope`, not merely the latest date.
A context-only event must not replace classification, reliability, or capabilities.
The findings-first model page puts dated conditions, outcomes, material limits
and pinned reports in the event browser. Results, original narratives,
configurations, and provenance remain reachable through native disclosures.
The registry's explicit `current_state` selections govern classification,
context attribution, and recommendation; a newer specialist event or a
current tested profile is not a recommendation. The searchable catalog is
unchanged.
The catalog shows the explicitly recommended profile if it has published
artifact information; otherwise it uses the most recent published primary
profile with artifact information (descending event date, then event slug).
Labels come from that profile's pinned exports or its own registry metadata.
Catalog artifact links lead to the model page's tested configurations,
including alternates. Only a selected, explicitly recommended profile is
labeled as recommended.

Editorial copy belongs in authored pages and presentation templates, not in frozen
exports, registry identities, or cached event narratives. `editorial_presentation`
in `sync_labs.py` applies bounded copy corrections only to the rendered derivative.
Code, verbatim quotations, URLs, citation targets, and HTML attributes are preserved.
Visible outcome/classification labels and linked event titles use colons instead
of em dashes; canonical source strings remain unchanged. Valid immutable source
text containing an em dash is not a publication rejection condition.
Missing measurements display as “Not recorded,” never zero. Review all generated
HTML pages after editorial changes, including compatibility pages and metadata.

## Model-page renderer inputs and fallbacks

| Existing source | Presentation |
|---|---|
| Registry `event_id`, `event_date`, `evidence_scope`, `event_title`, `profile_id`, `current_state` | Event anchors, dated findings, independent results and history; only `recommended_profile_id` earns the Recommended label. |
| Export `welp_sections[].methodology`, `units[].outcome` / `scoring`, and `coverage.categories.*.{pass,fail,scored,measured}` | A category chart requires at least two scored categories, internally consistent counts and agreement with the recorded inventory size. It uses a common count axis, not rates; measured-but-unscored entries stay off the scored bars. A representative chart appears once before the event browser; that event links back to it. Other applicable charts stay with their event. Unreconciled or incomplete records keep their original coverage and section outcomes without a category chart. `objective_benchmark` retains independent scoring. |
| `welp_sections[].performance_observations[].timings`, including `usage.prompt_tokens`, `cache_state.cache_n`, `streaming`, `tokens_per_second.generation`, `ttft_seconds`, `native_timings` | One point per valid recorded observation. Separate zero-based axes for generation, TTFT and qualified native prefill; group repeats only within the same workload and recorded conditions. Zero reused tokens means no prompt reuse recorded, not a cold start. Native prefill requires processed and reused counts to reconcile with the input. Spans are observed minima and maxima, not uncertainty intervals. Summary-only, wall-clock and other legacy observations stay labeled with their original scope and method. |
| Legacy `performance.occupied_*k_decode_tps`, `performance.occupied_*k_ttft_s`, `surface_note`, plus context findings | Plot a metric only when the frozen export has at least two recorded occupied workload rungs for it. Rung names are categorical, not exact processed input; no interpolation, projections, or task-name/prose parsing. Preserve `surface_note` timing qualifications and `context.useful_context_finding`, `highest_measured_admitted`, fit/integration and untested dispositions separately. `context.configured_capacity_tokens` and `profile_conditions[].context_capacity` are configuration only. |
| `welp_sections[].memory.sampled_vram_used_max_bytes`, `sampled_host_available_min_bytes` | Numeric boundary samples are labeled bounds, not utilization peaks, time series, or power/efficiency estimates. Missing telemetry is not zero. |
| Export `artifact`, `runtime`, `hardware`, matching `profile_conditions`, and registry profile metadata | Compact deployment labels and browsable exact artifact, runtime, profile and sampling details. |
| `quality.key_guardrails`, authored narratives, `welp_sections[].scoring_errata`, `excluded_sections` | Keep material limitations and review scope visible. An erratum identifies the affected event/section and separates the original outcome from the pinned source-check outcome; it never recalculates the result. |
| `scientific_acceptance`, `welp`, `welp_sections[].manifest_sha256`, registry `canonical_evidence`, source pins and profile metadata URLs | Keep acceptance, exact methodology/manifest provenance, and immutable report and profile links tied to the originating event. Older records keep their own methodology and provenance. |

Chart markup is generated by `scripts/labs_charts.py` at build time. Text
and exact-value disclosures work without color, hover or JavaScript. SVG
bars and local CSS use validated numerical geometry; labels are escaped
and cannot add HTML, URLs or executable code. Charts have no client-side
dependency or network request and require no browser-policy changes.
Native event disclosures stay closed by default. Exact observations, task
rows, authored prose, hashes and provenance are available on demand. The
existing fragment script reveals closed ancestors of a link target;
event-card anchors are visible without it. Omit unsupported plots and
preserve older narrative evidence without backfill.

Generated events with a pinned report containing both “Practical Context — measured
prompt geometry” and “Deployment-specific limitations” also surface those original
sections alongside structured results; marked Core, Advanced Coding and Advanced
Long Context outcome sections remain available in supplementary findings. Other
generated and historical events retain their existing presentation.

### Publisher review

Verify scientific acceptance and the exact pins. Compare plotted values,
units, counts, exclusions and denominators with the accepted evidence.
Verify event, profile, methodology and measurement conditions, including
cache scope and the distinction between configured capacity and measured
context. Missing values, inferred recommendations, or hidden material
failures, limitations and errata are not acceptable. Check keyboard access,
exact values, original fragments (including into closed details), immutable
report/profile links, and representative narrow and wide layouts. A conflicting
registry summary must be reconciled by the source owner before publication;
do not repair it in the website cache or a frozen export.

## Update sequence

Follow the canonical WELP publication contract and its current owner holds.
Scientific acceptance is an evidence-bound decision, not a website flag.
Valid FAILs and budget limits do not by themselves block publication; failed
verification, unresolved review, unsafe content, or technical INVALID
coverage do. If an owner website hold applies, leave the website pin and
publication state alone, record `DEFERRED_BY_OWNER`, and keep exact central
references. Presentation approval does not authorize importing unrelated
held batches.

1. Complete the authorized WELP campaign and its publication disposition. Preserve
   measured values, limitations, dates, source attribution, and negative results.
2. Follow the WELP contract to publish public-safe event files and update the existing
   central registry/indexes. Use the event-file commit in registry citations; then
   push the registry commit under the standing accepted-campaign authorization.
   Never fabricate a future commit or publish pending evidence as if it exists.
3. Set `data/evaluations-source.json` to the pushed central registry commit and hash.
   Add the campaign to the local campaign-side publication-gap registry if applicable.
4. Run from this website repository. Run the publication-status check against
   the campaign ledger when synchronizing newly accepted evidence.

   ```sh
   python3 scripts/check_site_content.py
   python3 scripts/sync_labs.py
   python3 scripts/sync_labs.py
   python3 scripts/sync_labs.py --check
   python3 scripts/sync_labs.py selftest
   python3 scripts/check_labs_publication_status.py --campaign-registry CAMPAIGN_REGISTRY
   zola build
   python3 scripts/check_evaluations_site.py
   node scripts/test_evaluations_catalog.js
   node --check static/js/evaluation-fragments.js
   git diff --check
   ```

5. Complete [Publisher review](#publisher-review) and inspect the scoped working
   and staged diffs. Use only the existing authorization for the affected
   records and website deployment; never promote through an active hold.
6. Push the accepted website main commit for Cloudflare Pages deployment, then verify
   the **actual live** homepage, Evaluation index, model pages, report/profile links,
   and old routes. Mark `WEBSITE_PUBLISHED` only after verification.
7. Close local publication bookkeeping without changing scientific priorities.
   Legacy repositories may be archived only after replacement publication and live
   verification; retain README migration notices, original histories, and old URLs.

## Compatibility routes and chronology

`/evaluations/` is the only public model catalog. `/labs/`, `/labs/atom.xml`, and
old model URLs permanently redirect through generated `static/_redirects`. Old
event-style Labs URLs retain HTML meta-refresh stubs to model-page event anchors
because Cloudflare redirect rules cannot target fragments. The exact map is
`data/generated/route-migration.json`.

`/records/` is the Reports index. Hand-maintained technical reports retain their
`/records/<slug>/` URLs, preserving original front-matter dates and `record_date`
chronology. A model-specific long-form report remains linked from the corresponding
model event via `report_page`; historical baselines remain Reports rather than
current methodology.

## Sharing

Share the website model URL for ordinary discussion, central model/profile indexes
for navigation, and `https://github.com/WumboLabs/evaluations/blob/FULL_SHA/PATH` for
an exact scientific claim. Branch links are discovery, not immutable citations.
Legacy links are historical provenance, never future publication targets.

## Successor WELP section exports (offline qualified)

`python -m welp_next.publication CAMPAIGN DEST` produces the existing
`wumbolabs-labs-publication/1` envelope with additive `welp_sections` and
`profile_conditions`. These carry independent section results, original negative,
invalid and budget-limited outcomes, unknown metrics, and profile/manifest hashes;
they do not define a composite model score. The consumer preserves these fields
in the generated event body.
Narrative-authored events may attach the same structured source alongside their
report body. The source still passes hash, identity and scientific-acceptance
admission and supplies tested-profile metadata; choosing narrative presentation
does not bypass those checks or make the attached export disappear.

The adapter retains the campaign's existing disposition by default. An external
`welp-scientific-acceptance/1` receipt binds genuine HUMAN_ACCEPTED review to the
exact campaign, finalized section manifests, review date and original private
decision-source SHA-256. Use `--acceptance RECEIPT --review-source SOURCE`; no
private source bytes or reviewer names enter the public export. This produces a
WEBSITE_READY overlay without editing original evidence. Default development
holds may advance after acceptance; exceptional privacy/scope holds must first
be corrected. The website checks the embedded acceptance binding, not just a flag.
Pending exports have no invented public commit or URL.

For HelicopterBench, use `--gameplay-media DESCRIPTOR` to bind genuine captured
H.264 MP4 bytes to the event/profile, model artifact, methodology and evaluated
game SHA-256. The producer verifies the complete video hash and ffprobe format;
copy those same bytes to `static/media/evaluations/<event_id>/gameplay.mp4`.
The website verifies that local asset hash and renders a controls-enabled player
on that event. Video is actual independently executed gameplay, supplementary to
objective scoring. /1 and /2 retain separate scores and footage attribution.
If genuine footage is unavailable, record `--gameplay-unavailable-reason`; never
generate substitute footage. Verify actual browser playback before promotion.

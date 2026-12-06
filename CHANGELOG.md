# Changelog

## v0.25 - Independent research lab

- Feature one research publication and recent independent evaluations from published records. Verified LocalMaxxing results remain available on model pages.
- Put tested GPUs at the front of the model catalog and model pages. Filter by accelerator and evaluation type or WELP section, with matches tied to individual events.
- Group original reports, data, artifacts and citations near the top of model pages without changing the evidence.
- Redesign research publications and methodology as a connected reading experience with wider figures, clearer navigation and self-hosted display typography.
- Improve reading size, simplify catalog navigation to model and matching event links, and surface evidence actions and capability, performance and context findings on model pages.

## v0.24 - Research and evidence access

- Clarify current publication status and separate capability counts from performance coverage. Reveal targeted evaluation results on direct links. Keep verified gameplay available as a download without bringing back inline playback.

- Surface recent published evidence on the homepage and add report contents, citations, Atom discovery, and print summaries.
- Filter the evaluation catalog by tested accelerator and recorded WELP section, with links to the events that satisfy both filters.
- Link directly to immutable structured exports instead of embedding duplicate JSON. Preserve original reports, scores, chart data, and compatibility URLs.
- Remove inline HelicopterBench playback while preserving its measurements, methodology, and original evidence.
- Add the WELP review-to-publication diagram, repository-managed security headers, and two advisory project skills.

## v0.23 - Website design refinement

- Clarify mobile navigation and homepage routes, improve keyboard focus, and keep model names visible when scrolling the mobile catalog.
- Refine chart typography, research report tables, methodology navigation, and Links & Contact without changing scientific results or evidence links.
- Add six pinned, project-scoped design skills for substantial design work, with no new gate for routine evaluation publication.

## v0.22 - Scientific visualizations for model evaluations

- Chart accepted capability counts, measured generation and latency, and recorded occupied-context timings on model evaluation pages.
- Keep results tied to their tested configuration, with explicit denominators, visible limitations, and expandable exact evidence.
- Make event histories easier to browse without changing the searchable catalog or evidence links.

## v0.21 - Homepage cleanup and links directory

- Remove the homepage research-hardware panel; keep hardware and runtime evidence in its evaluation and report context.
- Expand `/contact/` into Links & Contact, grouping research destinations, personal profiles, and correspondence.
- Label primary navigation Links and simplify the footer to one directory link.

## v0.20 - Evaluation readability

- Keep one prominent homepage research destination set alongside global navigation.
- Remove catalog workflow classifications from public columns and search metadata.
- Use one findings-first presentation across all model evaluations, preserving independent event results, failed checks, methodology attribution, report links, and gameplay evidence.
- Keep exact configurations and raw provenance accessible through native expandable details; retain immutable registry pins and source records.

## v0.17 — WELP v1.0 publication

- Publish the accepted eight-section methodology and preserve legacy result boundaries.
- Bind public visibility to HUMAN_ACCEPTED scientific review and exact section manifests.
- Verify event-specific gameplay assets and render supplementary MP4 players.
- Restore standing review-to-publication closeout without a second campaign approval.
- Honor central recommendation/context attribution; newer benchmark-only profiles never replace the selected serving profile.

## Unreleased — offline WELP section publication

- Preserve configuration-specific WELP section findings and provenance in event rendering.
- Reject held successor exports at the existing consumer boundary.
- Verify deterministic private staged rendering without public deployment or activation.

## v0.16 - Research website refocus

### Changed
- Repositioned the public site around evaluations, research reports, and methodology.
- Removed Projects from primary navigation and the homepage. Former project URLs remain as unlisted compatibility pages.
- Preserved `/records/` and presented it as Research.
- Replaced the detailed Methodology page with a WELP under-construction holding page.
- Added a catalog-wide historical evaluation notice. Protocol snapshots are shown only when already recorded on an event or export.

## v0.15 - WELP model-aware execution

### Changed
- Reconciled Methodology with the accepted and active October 13 Model Configuration Authority tooling successor.
- Explained qualified per-model execution settings across normal, reasoning, and Agentic paths, without inherited model-specific defaults.
- Clarified preserved scientific controls and full-GPU execution scope; retained dynamic intake, runtime neutrality, validated S00–S15 methodology, 0/5 fresh-model stabilization, and unreleased v1.0 status.

## v0.14 - Homepage priorities and project listings

### Changed
- Removed Monolith from the Projects directory and homepage public-project list; retained its existing direct page.
- Ordered homepage primary routes as Evaluations, wumbOS, then LLMGauge.
- Clarified all four node descriptions while retaining current workstation, compute, storage, and DNS roles.
- Updated project-membership validation for LLMGauge and wumbOS only.

## v0.13 - Systems and WELP reality sync

### Changed
- Updated current system context: WumboMobile is the primary interactive workstation; WumboJetsII is headless Radeon AI PRO R9700 compute; WumboServer and WumboMini remain infrastructure.
- Reconciled Methodology with validated S00–S15 science and accepted October 13 dynamic model intake, while preserving 0/5 fresh-model stabilization and unreleased v1.0 status.
- Scoped runtime qualification to the tested model, artifact, hardware, build, and configuration; distinguished LLMGauge implementation choices from WELP scientific policy.
- Preserved historical RTX 5070 reports, registry-derived evaluations, public Projects membership, routes, and Furnace Plum styling.
- Corrected the catalog smoke test's stale assumption that page size 25 includes every model; coverage now checks sorted page boundaries and page-size reset behavior.

## Furnace Plum visual identity

### Changed
- Replaced lime branding with semantic dark-plum surfaces, ceramic-bone text, restrained persimmon accents, and independent status colors.
- Integrated the approved mark and horizontal lockup into compact header/footer branding, browser and Apple icons, and a wide social card; retained all three source-quality masters.
- Preserved public routes, content, responsive layouts, calm archive/project hover behavior, and evaluation catalog interactions.
- Improved muted-text and form-boundary contrast and removed decorative glow and scanlines.
- Made local-link validation resolve URL paths independently of cache-version queries and fragments.

## v0.08 - Lab Console Redesign

### Added
- Added lab-console homepage layout focused on current lab state, recent activity, projects on the bench, field notes, and system inventory.
- Added project record page template for WumboLabs project pages.
- Added record-style section indexes for Projects, Lab Notes, and Benchmarks.
- Added general record-style page layout for About, Contact, Lab Notes, and Benchmark detail pages.
- Added terminal-console typography and panel styling.
- Replaced the benchmark placeholder with a real local LLM baseline note.

### Changed
- Shifted the site from a generic technical landing-page layout toward a public lab record / active workbench structure.
- Updated homepage copy to better reflect WumboLabs as a place where ongoing work lives.
- Updated section and project page presentation to reduce generic card-grid structure.
- Updated visible footer version to v0.08.

### Notes
- No route changes.
- No new dependencies.
- Monolith website sync remains manual.
- The live site keeps static Zola output with no browser-side GitHub fetch.

## v0.07 - Monolith Website Sync

### Added
- Added broader Monolith website sync script.
- Added generated Monolith status metadata from `docs/website/public_status.json`.
- Added generated Monolith roadmap content from the public marker block in `docs/ROADMAP.md`.
- Added Zola shortcode for rendering generated Markdown content.
- Added Zola shortcode for rendering synced Monolith status, capabilities, caveats, current focus, and technical details.
- Added developer documentation for the manual Monolith website sync workflow.
- Kept legacy roadmap sync command as a compatibility wrapper.

### Changed
- Updated the Monolith project page to render synced metadata and roadmap content instead of manually duplicated project facts.
- Updated visible footer version to v0.07.

### Notes
- The website remains static and deterministic.
- Sync is manual for now via `python scripts/sync_monolith.py`.
- The website renders local generated files and does not fetch GitHub from the browser.
- The website has no write access to the Monolith repo.
- No GitHub Actions or automatic deployment behavior is required yet.

## v0.07 - Monolith Roadmap Sync

### Added
- Added website-side Monolith roadmap sync script.
- Added generated local roadmap content from Monolith's canonical `docs/ROADMAP.md`.
- Added Zola shortcode for rendering generated Markdown content.
- Added developer documentation for the manual Monolith roadmap sync workflow.

### Changed
- Updated the Monolith project page to render synced roadmap content instead of hardcoded roadmap text.
- Updated visible footer version to v0.07.

### Notes
- The website remains static and deterministic.
- The sync is manual for now via `python scripts/sync_monolith_roadmap.py`.
- The website only consumes the public marker block from Monolith's roadmap.
- There is no browser-side GitHub fetch, no GitHub Actions requirement, and no write access to the Monolith repo.

## v0.06 - Project Pages Pass

### Added
- Expanded LLMGauge project page with scan-first project structure.
- Expanded Wumbo Core project page as the home network and homelab infrastructure layer.
- Expanded WumboJetsII project page as the Linux workstation and local AI test rig.
- Added WumboJetsII to the homepage featured projects section.
- Added old project URL aliases for LLMGauge.

### Changed
- Added contextual back links for project, section, About, and Contact pages.
- Removed duplicate top-level content headings now handled by page templates.
- Renamed the public-facing Quant Lab project to LLMGauge.
- Updated active website references from Quant Lab and WumboGauge to LLMGauge.
- Updated Projects index to remove duplicate project card rendering.
- Updated project page descriptions for cleaner automatic project cards.
- Updated visible footer version to v0.06.

### Notes
- The local/internal quant-lab directory name remains unchanged outside the website.
- Old public URLs for Quant Lab and WumboGauge are preserved through page aliases.

## v0.05 - Monolith Project Page

### Added
- Expanded the Monolith project page into a scan-first public project overview.
- Added alpha v0.11.9 status and current project positioning.
- Added At a Glance status cards for release, status, audience, setup, local UI, and license.
- Added capability cards for model profiles, local eval workflows, context scaling, agent-backend testing, setup diagnostics, and workstation visibility.
- Added current roadmap summary for alpha v0.11.10 through alpha v0.11.13.
- Added collapsible Technical Details section for deeper project information.

### Changed
- Reworked the Monolith page to reduce long-scroll friction while preserving technical detail.
- Updated homepage Monolith card copy.
- Added reusable CSS for project info cards, feature cards, roadmap rows, and details panels.
- Clarified Monolith as a technical public alpha and source-available project, not open source.

### Notes
- Monolith currently has no open-source license selected.
- The page intentionally prioritizes fast scanning first, with deeper technical detail available on demand.

## v0.04 - Brand Identity Pass

### Added
- Added WumboLabs logo assets
- Added favicon
- Added branded Open Graph image
- Added header logo mark
- Added footer logo mark
- Updated homepage tagline to "Real hardware. Real testing. No hype."

### Changed
- Updated CSS palette to locked WumboLabs brand colors
- Tuned links, cards, buttons, footer, and contact cards around restrained lime accents
- Updated visible footer version to v0.04

### Notes
This release applies the locked WumboLabs Monochrome Lime identity to the public site.

## v0.03 - Public Launch Polish

### Added
- Updated About page with clearer WumboLabs origin story
- Updated Contact page with public email, X/Twitter, and GitHub cards
- Updated footer navigation
- Bumped visible site version to v0.03

### Infrastructure
- Verified Cloudflare Email Routing for contact@wumbocore.com
- Confirmed contact@wumbocore.com forwards to Proton Mail
- Kept Cloudflare Pages deployment flow unchanged

### Notes
This release polishes the public launch version of WumboLabs after confirming the site, custom domain, GitHub repository, and email routing are working.

## v0.02 - Contact and Footer

### Added
- Contact page
- contact@wumbocore.com email routing
- X/Twitter contact link
- Footer versioning

## v0.01 - Initial Baseline

### Added
- Zola static site foundation
- GitHub repository
- Cloudflare Pages deployment
- Custom domain setup
- Initial homepage, project pages, lab notes, benchmarks, and about page

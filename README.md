# WumboLabs

WumboLabs is a static website for local language-model evaluations, technical reports, and methodology notes.

The site is built with Zola and deployed with Cloudflare Pages.

## Live Site

- https://wumbolabs.dev
- https://wumbolabs.pages.dev

## Stack

- Zola
- Markdown
- Plain CSS
- GitHub
- Cloudflare Pages

## Local Development

Start the local development server:

    zola serve

Or on WumboJetsII, use the local alias:

    weblab

Then open:

    http://127.0.0.1:1111

## Build

    zola build

The static site is generated into:

    public/

## Content ownership

- **Evaluations** is the registry-backed model catalog and historical evidence surface.
- **Research** keeps long-form reports, benchmarks, experiments, fit tests, and investigations at `/records/`.
- **Methodology** explains the current WELP framework, its eight sections, and the boundaries for comparing current and historical results.
- **Project URLs** under `/projects/` are unlisted compatibility pages. They are not primary navigation.

See [docs/site-content-ownership.md](docs/site-content-ownership.md) for the operational contract.

## Updating Evaluations

Each tested model has exactly one canonical Evaluation page under `/evaluations/`,
generated from an immutable `WumboLabs/evaluations` registry pin by deterministic sync.
Reports retain direct `/records/<slug>/` URLs for long-form evidence. See
[docs/labs-publication-workflow.md](docs/labs-publication-workflow.md).

`data/evaluations-source.json` is the website's source pin. The local registry,
cached exports, model pages, and indexes are generated derivatives, not separate
publication authorities. Never create an `eval-*` repository or hand-edit generated
registry entries. Public citations use central repository + full commit SHA + path.

Canonical sync command:

    python3 scripts/sync_labs.py

`scripts/labs_findings_render.py` supplies the shared findings-first model-page
presentation. Edit that renderer or `templates/lab_model.html`, not generated
Markdown, frozen source exports, or the registry pin.

## Validation

    python3 scripts/sync_labs.py --check
    python3 scripts/sync_labs.py selftest
    zola build
    python3 scripts/check_site_content.py
    python3 scripts/check_evaluations_site.py
    node scripts/test_evaluations_catalog.js

## Brand assets

WumboLabs Standard is the year-round palette: graphite #181A1D, off-white
#E6E8EA, and signal orange #FF6423. Use orange for the logo and primary
controls, not to encode findings. Readable warm accents and the site surface
colors live in `static/css/style.css`. Status colors stay independent of brand
emphasis; evaluation classification text is authoritative.

`static/img/brand/` contains the three approved, unchanged PNG masters and their
locally cropped/resized derivatives. `mark.png` serves the compact header/footer;
`favicon-32.png`, `favicon-192.png`, and `apple-touch-icon.png` use the mark alone.
`share-card-standard.png` is the 1200×630 link preview for Open Graph and X. Its SVG source is in `docs/brand/`. The older `og-card.png` stays available for existing shares. The stacked master
is retained without adding redundant page branding. Metadata lives in
`templates/base.html`; the canonical release value remains
`zola.toml` → `[extra].site_version`.

The interface and technical headings use [IBM Plex Sans Variable from Fontsource 5.3.0](https://www.npmjs.com/package/@fontsource-variable/ibm-plex-sans/v/5.3.0)
([source `02b28c0`](https://github.com/fontsource/font-files/tree/02b28c06b126c852a5b966b44aef777ca923f6f6)).
Editorial report headings use [Source Serif 4 from Fontsource 5.3.1](https://www.npmjs.com/package/@fontsource/source-serif-4/v/5.3.1)
([source `c3f4e3e`](https://github.com/fontsource/font-files/tree/c3f4e3e5a664d2c3002e800050ce809a790d7281/fonts/google/source-serif-4)).
One Latin WOFF2 per family is self-hosted with its OFL notice in `static/fonts/`.
System sans, serif and monospace fallbacks work without a font service.

## Design review

For substantial presentation work, use `better-interface` to scope the screen or flow,
the installed `better-layout`, `better-typography`, `better-ui`, and
`better-accessibility` skills for the affected details, and `interface-review` for
an explicit change review. Start from the rendered page and report what actually
changed at desktop and narrow widths. Check keyboard focus, reflow, data and link
preservation, and any applicable empty or expanded states.

The six Markdown skills and their local references are under `.agents/skills/`,
pinned to [Jakub Krehel's skills at `672ae44`](https://github.com/jakubkrehel/skills/tree/672ae44ace6aaed65b86cbb1e2fd6fbea0e79578).
The upstream MIT notice is included. Use `interface-review` only on request;
it is adapted to keep verification local by default. In OMP, use `skill://<name>`
or `/skill:<name>`. In ZCode, look under Settings → Skills or the `/` menu.
The same checked-in Markdown can also be read directly. No installer is required.

[Hallmark](https://github.com/Nutlope/hallmark/tree/04977e15f3dfd6ee4b74c887dac3eb52665d6c92)
is a reference for restrained before/after audits;
[Diagram Design](https://github.com/cathrynlavery/diagram-design/tree/8a6398c954b61fd98e0a7cfbd4f384ec10e1b7d6)
for source-grounded, accessible figures; and
[UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/9ef93c0d87e466c23a5352ca0bc59f10c5fcca9f)
for targeted layout, chart, typography, and UX ideas. These references are not
installed. Treat all upstream guidance as advisory: no scripts, hooks, remote
services, or imported design systems without separate authorization.

[Impeccable’s read/operate distinction](https://github.com/pbakaus/impeccable/blob/2c8eadfe116fd49e53ac8bc7e0b90495758335e5/.omp/skills/impeccable/SKILL.md#L33-L42)
and [Emil Kowalski’s motion-performance notes](https://github.com/emilkowalski/skills/blob/f2a50de0df80919bea4a498af1c7d2b38bce5ebf/skills/animation-performance/SKILL.md)
are optional design references. No upstream tooling is needed for these guidelines.

For website quality and research work, use the local Markdown-only
[static-site-quality](.agents/skills/static-site-quality/SKILL.md) and
[research-communication](.agents/skills/research-communication/SKILL.md)
skills alongside the design skills above. Each links to its reviewed upstream
revisions and records the limits of the guidance. These are WumboLabs workflows,
not copies of upstream toolkits: they require no installer, scripts, accounts,
network services or additional publication gate.

Keep the WumboLabs Standard tokens, branding, research routes, Zola templates, and
native interactions. Charts keep their original semantics, exact values and
scope; a figure must cite its source and work without JavaScript or remote assets.
Routine evaluation publication continues through the shared renderer and existing
scientific checks without an additional design-review gate.

The repository owns the Cloudflare Pages headers in `static/_headers`.
Framing and embedded objects are blocked; a separate CSP reports stricter
resource-policy violations to the browser console only. Do not enforce that
policy until the production-injected challenge and email protection have
been checked. No external report collector is configured.

## Deployment

Deployments are handled automatically by Cloudflare Pages when changes are pushed to the main branch.

## Project Goals

- No npm dependency chain
- Markdown-first content
- Simple static deployment
- Low maintenance
- Project-centric structure
- Practical documentation over polish-first design

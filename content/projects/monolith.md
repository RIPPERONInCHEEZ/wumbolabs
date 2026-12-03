+++
title = "Monolith"
description = "Local-first AI workbench for testing, comparing, and evaluating local LLMs on real hardware."
template = "project.html"
weight = 3
in_search = false
[extra]
back_label = "Back to Home"
back_url = "/"
release_status = "TECHNICAL PUBLIC ALPHA · v0.11.12"
public_project = false
content_kind = "compatibility"
+++

## Try Monolith

Monolith is a local web interface for tracking models and importing LLMGauge results.

It is a technical public alpha. Setup is still manual, and it is intended for users comfortable with Linux, Python, local model files, GGUF, and llama.cpp-style workflows.

<div class="feature-grid">
  <div class="feature-card">
    <h3>1. Open the repo</h3>
    <p>Start from the GitHub repository and read the current public alpha setup notes.</p>
  </div>

  <div class="feature-card">
    <h3>2. Clone it locally</h3>
    <p>Monolith runs as a local web UI. It is not a hosted service or production deployment target.</p>
  </div>

  <div class="feature-card">
    <h3>3. Run setup checks</h3>
    <p>Use the setup diagnostics to confirm the local environment before adding real model profiles.</p>
  </div>

  <div class="feature-card">
    <h3>4. Start the local UI</h3>
    <p>The current local interface runs at <code>http://127.0.0.1:8765/</code>.</p>
  </div>
</div>

<div class="start-actions page-start-actions">
  <a href="https://github.com/WumboLabs/monolith">GitHub Repository</a>
  <a href="https://github.com/WumboLabs/monolith/blob/main/docs/public_alpha.md">Public Alpha Notes</a>
</div>

## Current Development Note

The current public alpha release is **v0.11.12**. Development at this release centers on repo-local bootstrap and guided-setup preparation: clean-clone install validation, setup diagnostics, dependency and runtime detection, and safer model onboarding. The next planned milestone is **v0.11.13**, the guided setup wizard.

{{ monolith_status() }}

<a id="current-roadmap"></a>

{{ generated_markdown(path="data/generated/monolith-roadmap.md") }}

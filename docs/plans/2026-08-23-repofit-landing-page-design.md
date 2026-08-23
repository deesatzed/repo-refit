# RepoFit Landing Page Design

Date: 2026-08-23

Status: approved for implementation and publication.

## Purpose

Give an engineering leader, model-platform owner, or open-model evaluator a
clear answer to three questions within one page:

1. What expensive problem does RepoFit address?
2. How is its assurance method different from a model leaderboard or generic
   eval runner?
3. What is verified today, what is active research, and what remains gated?

The page is educational documentation. It must not imply that the RepoFit
compiler, benchmark compiler, grading engine, workflow assurance, or release
candidate already exists.

## Selected approach

Build a dependency-free static site under `site/` and deploy it to GitHub Pages
with a GitHub Actions workflow.

This approach was selected over React/Vite and Jekyll because the first landing
page has no application state, persistence, routing, or framework-specific
interaction requirement. Plain HTML, CSS, and a small progressive-enhancement
script reduce supply-chain surface, make local review immediate, and keep the
published artifact portable.

## Audience and message

Primary audience:

- engineering leaders responsible for model migration risk;
- AI platform and evaluation engineers;
- owners of repositories with expensive model-specific prompts, parsers,
  guardrails, tests, and operating knowledge.

Primary headline:

> Change models without throwing away what your repository already learned.

Primary promise:

RepoFit aims to convert repository-specific evidence into a reproducible change
assurance decision for an exact call site and deployment specimen. It does not
promise universal model safety or automatic migration.

## Information architecture

The page contains one route and the following sequence:

1. Compact sticky navigation with RepoFit wordmark, method, roadmap, status,
   GitHub, and mobile menu.
2. Hero with the primary headline, two calls to action, exact status language,
   and a CSS-rendered assurance flow.
3. Problem section showing what is lost when a model is swapped by ID or score
   alone.
4. Method section showing the evidence chain:
   repository surface, assurance contract, deployment specimen, validated pack,
   change evidence, and bounded disposition.
5. Guardrail-transfer experiment showing the four frozen A-D arms and the
   separate adapted E arm without suggesting that the experiment has run.
6. Current-status section separating verified Model Lab substrate, active
   Section 0 research, and gated future capability.
7. Seven-stage roadmap with only Section 0 marked active.
8. Evidence-principles section covering local-first operation, exact specimen
   identity, deterministic oracles, critical gates, and honest evidence labels.
9. Final call to action linking to `GOAL.md`, `ROADMAP.md`, and the GitHub
   repository.
10. Footer with current research status and no release claim.

## Visual direction

Use an editorial technical aesthetic rather than generic AI gradients:

- near-black ink and warm off-white surfaces;
- electric chartreuse as the active/evidence accent;
- coral only for risk and critical-gate markers;
- monospace labels paired with a strong system sans-serif hierarchy;
- thin grid lines, registration marks, specimen IDs, and evidence-receipt
  motifs;
- restrained motion based on opacity and translation, disabled under
  `prefers-reduced-motion`;
- CSS geometry only, with no generated or stock imagery required.

The design must remain readable without JavaScript and at narrow mobile widths.

## Interaction and behavior

- Anchor navigation with visible focus states and offset-aware scrolling.
- Mobile navigation implemented as a progressively enhanced disclosure.
- Optional intersection-based reveal animation; content is visible by default
  when JavaScript is absent.
- Current year may be filled by script but must have a readable static fallback.
- External links identify GitHub clearly; no new-window requirement.
- No analytics, cookies, forms, trackers, remote fonts, external scripts, or
  runtime API calls.

## Accessibility

- Semantic landmarks and one `h1`.
- Logical heading hierarchy and meaningful link text.
- Keyboard-operable mobile navigation.
- Minimum 44px touch targets for primary controls.
- High-contrast text, borders, focus indicators, and status labels.
- Color never carries status alone.
- Decorative graphics are hidden from assistive technology.
- Motion honors `prefers-reduced-motion`.

## Deployment

- Source: `site/index.html`, `site/styles.css`, `site/script.js`.
- GitHub Pages workflow: `.github/workflows/pages.yml`.
- The workflow uploads only `site/` and deploys from `main` using GitHub's
  official Pages actions.
- Include `site/.nojekyll` to prevent transformation of the static artifact.
- Repository-relative links use the public GitHub repository URL so they work
  both locally and at `/repo-refit/` on Pages.

## Verification

Before publication:

- deterministic site contract tests parse the HTML and verify required sections,
  links, status language, one `h1`, local assets, and no remote runtime assets;
- CSS/JavaScript syntax and balanced-delimiter checks pass;
- every local asset referenced by the HTML exists;
- a local HTTP request returns the page and assets successfully;
- existing `pytest -q` remains green;
- `git diff --check` passes;
- staged scope includes only the landing page, workflow, tests, and truthful
  project documentation updates.

## Non-goals

- No RepoFit product UI, dashboard, login, model execution, benchmark run,
  compiler implementation, telemetry, contact collection, or hosted API.
- No claim that later roadmap sections are implemented or validated.
- No custom domain, analytics, SEO campaign, package publication, or production
  model deployment.

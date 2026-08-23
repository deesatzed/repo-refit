# RepoFit Landing Page Implementation Plan

> **For Codex:** REQUIRED SUB-SKILL: Use `@executing-plans` to implement this plan task-by-task.

**Goal:** Build and publish an accessible, dependency-free RepoFit landing page that explains the need, method, current evidence, and gated roadmap without claiming unimplemented capability.

**Architecture:** Serve plain HTML, CSS, and progressive-enhancement JavaScript from `site/`; deploy only that directory through GitHub Pages. Add portable Python contract tests for semantic structure, truthful status language, local assets, accessibility hooks, and workflow configuration while preserving the existing Model Lab test suite.

**Tech Stack:** HTML5; modern CSS; small vanilla JavaScript; Python standard library and pytest; GitHub Actions Pages deployment.

---

### Task 1: Add failing landing-page contract tests

**Files:**

- Create: `tests/test_landing_page.py`

**Step 1: Write the failing file-presence test**

Require `site/index.html`, `site/styles.css`, `site/script.js`, `site/.nojekyll`,
and `.github/workflows/pages.yml`.

**Step 2: Write semantic and truth tests**

Use `html.parser.HTMLParser` to assert:

- exactly one `h1`;
- landmarks `header`, `nav`, `main`, and `footer`;
- section IDs `problem`, `method`, `experiment`, `status`, `roadmap`, and
  `principles`;
- visible phrases `Section 0`, `Active research`, `Verified substrate`,
  `Gated`, `not yet run`, and `not implemented`;
- links to the public repository, `GOAL.md`, and `ROADMAP.md`;
- no `form`, remote script, remote stylesheet, iframe, or analytics marker.

**Step 3: Write asset, CSS, script, and workflow tests**

Assert referenced local assets exist; CSS contains `:focus-visible`, responsive
rules, `prefers-reduced-motion`, and balanced braces; JavaScript contains mobile
navigation ARIA state; the workflow uses GitHub's official Pages actions and
uploads only `site/`.

**Step 4: Run the focused test and observe failure**

Run:

```bash
pytest -q tests/test_landing_page.py
```

Expected: FAIL because `site/` and the Pages workflow do not exist.

### Task 2: Build the semantic page shell and truthful content

**Files:**

- Create: `site/index.html`
- Create: `site/.nojekyll`
- Test: `tests/test_landing_page.py`

**Step 1: Add document metadata and navigation**

Use a site-specific title and description, canonical GitHub Pages URL, theme
color, semantic header/nav, skip link, and repository/section anchors. Keep all
runtime assets local.

**Step 2: Add the complete content hierarchy**

Implement the approved sequence: hero/evidence flow, problem, method,
factorized A-D/E experiment, verified/active/gated status, seven-stage roadmap,
evidence principles, CTA, and footer.

**Step 3: Check claim boundaries**

The page must state that Section 0 is active, the method experiment is not yet
run, and the compiler is not implemented. Model Lab capabilities must use the
phrase `Verified substrate`, not RepoFit product-completion language.

**Step 4: Run the focused semantic tests**

Run:

```bash
pytest -q tests/test_landing_page.py
```

Expected: asset/style/script tests still fail; semantic and truth tests pass.

### Task 3: Implement the responsive visual system

**Files:**

- Create: `site/styles.css`
- Test: `tests/test_landing_page.py`

**Step 1: Define the visual tokens**

Add near-black, warm off-white, chartreuse, coral, muted ink, grid-line, radius,
space, and type variables. Use local system sans and monospace stacks.

**Step 2: Style the first viewport and assurance graphic**

Create the editorial hero, registration-grid background, status chip, primary
and secondary calls to action, specimen receipt, and CSS-only evidence chain.

**Step 3: Style the content systems**

Implement problem cards, numbered method chain, A-D/E experiment matrix, status
columns, roadmap timeline, principles, CTA, and footer. Active/gated/risk states
must use text in addition to color.

**Step 4: Add responsive and accessibility behavior**

Support wide, tablet, and narrow mobile layouts; 44px controls; visible focus;
skip-link behavior; legible line lengths; high contrast; and reduced motion.

**Step 5: Run focused tests**

Run:

```bash
pytest -q tests/test_landing_page.py
```

Expected: only JavaScript/workflow requirements remain failing.

### Task 4: Add progressive enhancement

**Files:**

- Create: `site/script.js`
- Test: `tests/test_landing_page.py`

**Step 1: Implement accessible mobile navigation**

Toggle `aria-expanded`, the navigation data state, and close behavior after a
navigation selection, Escape, or a return to desktop width. Without JavaScript,
mobile links remain visible.

**Step 2: Add optional reveal behavior and current year**

Use `IntersectionObserver` only when available. Content remains visible without
JavaScript, and reduced-motion users receive no reveal transitions. Fill the
footer year from a static fallback.

**Step 3: Verify JavaScript syntax**

Run:

```bash
node --check site/script.js
```

Expected: exit 0 with no output.

**Step 4: Run focused tests**

Run:

```bash
pytest -q tests/test_landing_page.py
```

Expected: only workflow requirements remain failing.

### Task 5: Add GitHub Pages deployment

**Files:**

- Create: `.github/workflows/pages.yml`
- Test: `tests/test_landing_page.py`

**Step 1: Add the Pages workflow**

Trigger on `main` changes to `site/**` or the workflow and on manual dispatch.
Set minimum read/pages/id-token permissions, one Pages concurrency group, and
the `github-pages` environment.

**Step 2: Use official artifact deployment actions**

Use `actions/checkout@v4`, `actions/configure-pages@v5`,
`actions/upload-pages-artifact@v3` with `path: site`, and
`actions/deploy-pages@v4`.

**Step 3: Run focused tests**

Run:

```bash
pytest -q tests/test_landing_page.py
```

Expected: PASS.

### Task 6: Align public documentation and project truth

**Files:**

- Modify: `README.md`
- Modify: `DECISIONS.md`
- Modify: `PROGRESS.md`

**Step 1: Add the public site link to README**

Add `https://deesatzed.github.io/repo-refit/` while retaining the repository
truth-file navigation and exact research status.

**Step 2: Record the communication-surface decision**

Document that the landing page is a static educational surface, not RepoFit
compiler implementation or model-experiment evidence.

**Step 3: Record only verified implementation facts**

List files, checks, and deployment state. Do not call the site live until the
Pages endpoint returns successfully.

### Task 7: Validate the complete site locally

**Files:**

- No product-source changes unless a verification defect is found.

**Step 1: Run all portable tests**

Run:

```bash
pytest -q
```

Expected: all existing 28 tests plus landing-page tests pass.

**Step 2: Run syntax and hygiene checks**

Run:

```bash
node --check site/script.js
git diff --check
```

Expected: both exit 0.

**Step 3: Serve and probe local assets**

Run a bounded `python3 -m http.server` rooted at `site/`; request `/`,
`/styles.css`, and `/script.js`; then stop the server.

Expected: HTTP 200 for all three.

**Step 4: Inspect responsive output when browser tooling is available**

Use a local browser preview only after the meaningful page compiles. Check one
desktop and one mobile viewport, navigation keyboard behavior, no horizontal
overflow, and no browser console errors. If browser tooling is unavailable,
report that limitation rather than claiming visual QA.

### Task 8: Commit, publish, and verify GitHub Pages

**Files:**

- Stage only the implementation plan, site, workflow, tests, README, and
  truthful decision/progress updates.

**Step 1: Audit staged scope and secrets**

Run `git status --short`, `git diff --cached --stat`, a high-confidence staged
secret scan, and `git diff --cached --check`.

Expected: no nested repositories, local environments, generated caches, or
secret candidates.

**Step 2: Commit**

```bash
git commit -m "feat: publish RepoFit landing page"
```

**Step 3: Push main**

```bash
git push origin main
```

**Step 4: Enable or confirm Pages workflow publishing**

Use the repository Pages API only if required to select the workflow build
type. Do not configure a custom domain.

**Step 5: Verify remote revision and deployment**

Confirm local HEAD equals `refs/heads/main`, inspect the Pages workflow result,
and request `https://deesatzed.github.io/repo-refit/` until it returns the new
page or a bounded deployment timeout is reached.

Expected: remote revision matches, workflow succeeds, and the public URL
returns the RepoFit title. If GitHub deployment is delayed, report commit/push
success separately from pending live availability.

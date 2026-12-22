# Differences from upstream (MonoSketch)

Potaty started as a copy of MonoSketch. This page records where it came from, how much of the
current code still matches the upstream project, and what was added or changed in this
repository.

## Upstream

| Item | Value |
|---|---|
| Project | [MonoSketch](https://github.com/tuanchauict/MonoSketch) |
| Copyright holder | Tuan Chau (GitHub `tuanchauict`) |
| Licence | Apache License 2.0 |
| Base commit | `5f94dad0a12ec58fc91130a60a90919dabac9f5d` on `main`, 2026-01-24 ("Merge pull request #679 from tuanchauict/update-readme") |
| Imported in | Potaty commit `c70cee0` ("Initial Potaty import"), 2026-06-23 |
| Upstream git history | Not carried into this repository. The import is a single commit. |

Licence and notices at the base commit:

- The upstream `LICENSE` is the plain Apache-2.0 text. Its only "Copyright" line is the appendix
  template (`Copyright [yyyy] [name of copyright owner]`). Potaty's [LICENSE](../LICENSE) is
  byte-identical to the upstream file (same git blob, `261eeb9e`).
- Upstream has no `NOTICE` file.
- Upstream copyright notices are in source file headers: 237 files with
  `Copyright (c) 2023, tuanchauict`, 2 with `Copyright (c) 2023-2024, tuanchauict` and 1 with
  `Copyright (c) 2024, tuanchauict`. [NOTICE](../NOTICE) uses the combined line
  `Copyright (c) 2023-2024, tuanchauict`.
- Every upstream-derived file still in this repository keeps its upstream header line. Potaty
  adds a separate `Copyright (c) 2026, Potaty` line below it.

Why this base: with the method below, the import commit `c70cee0` matches `5f94dad0` in 99.9%
of non-blank lines (277 of 284 text files identical after normalization). It matches the
upstream tag `v1.3.5` in 97.3% (255 files) and the later upstream commit `6eeb753b`
(2026-10-01) in 98.1% (241 files). `5f94dad0` was the tip of upstream `main` from 2026-01-24
until `6eeb753b`. No upstream change after `5f94dad0` has been merged into Potaty.

## How the comparison was measured

Tool: [`tools/provenance/compare_upstream.py`](../tools/provenance/compare_upstream.py). The
method is described at the top of the script. In short:

1. Export both trees with `git archive` (upstream `5f94dad0`, Potaty at the commit being
   measured).
2. Normalize each line: `com.potaty` becomes `mono`, `Potaty{Bitmap,Board,File}` become
   `Mono…`, and the words MonoSketch, Potaty and MonoFlow become a placeholder. Drop blank lines
   and copyright header lines.
3. Pair files by normalized path, or by basename when the files are at least 50% similar.
4. Count matching lines per file with `difflib.SequenceMatcher(autojunk=False)`. A line of
   Potaty that is not part of a matching block counts as new.
5. Exclude lockfiles (`package-lock.json`, `kotlin-js-store/yarn.lock`, `Pipfile.lock`) and
   binary files from line counts. Compare binaries by SHA-256.

Command and environment for the figures below: `python -I tools/provenance/compare_upstream.py
<upstream-tree> <potaty-tree> <label>`, Python 3.14 on Windows, run on 2026-12-21. The figures
were first produced during a provenance audit of this repository and then re-run on fresh
`git archive` exports with the same results.

That audit also cross-checked the result with a second, order-insensitive method that is not
included in this repository: it compares the multiset of normalized non-blank lines of the
whole tree, once with all lines and once with only lines of at least 25 characters. The two
methods agree to within two percentage points.

## Results

### Import commit `c70cee0` against `5f94dad0`

| Measure | Value |
|---|---|
| Text files compared | 284 |
| Identical after normalization | 277 |
| Near-identical (similarity >= 0.9) | 6 |
| Modified (similarity < 0.9) | 1 (`IndicatorView.kt`, the footer link) |
| New files | 0 |
| Non-blank lines matching upstream | 19,496 of 19,508 (99.9%) |
| Binary files identical to upstream | 6 of 6 |

The import changed the product name, removed upstream links from the README and from the
editor footer, and dropped upstream CI workflows and IDE settings. It added no NOTICE and no
README credit. `NOTICE` and `THIRD_PARTY_NOTICES.md` were added in `e9a605a` (2026-07-23), and
the footer credit was restored in December 2026 (commit "fix(ui): restore MonoSketch credit link
in the editor footer").

### Current code (`1b6d4d3`) against `5f94dad0`

`1b6d4d3` is the last commit before the December 2026 attribution changes (from the footer
credit commit on), which add notices, documentation, the comparison script and the footer link.
The figures below are for `1b6d4d3`. Re-measured after the commit "docs(readme): name
MonoSketch up front and disclose agent-built work" with the same script, 19,057 of
59,167 non-blank lines match upstream (32.2%; 67.8% new) and `libs/` is 98.0% upstream.

| Scope | Non-blank lines | Matching upstream | New in Potaty |
|---|---|---|---|
| All text files (532) | 58,771 | 19,049 (32.4%) | 39,722 (67.6%) |
| Excluding Markdown and `docs/` (511) | 57,402 | 19,045 (33.2%) | 38,357 (66.8%) |
| Kotlin `.kt` files (402) | 51,026 | 16,413 (32.2%) | 34,613 (67.8%) |

The audit's order-insensitive cross-check gave 67.2% new (all non-blank lines) and 69.2% new
(lines of 25 or more characters). About two-thirds (67-69%) of the current non-blank lines are
therefore new, depending on the method.

By top-level directory:

| Directory | Files | Non-blank lines | Matching upstream | Origin |
|---|---|---|---|---|
| `backend/` | 154 | 25,517 | 0 (0.0%) | New: Ktor API, persistence, jobs, GitHub and transcript ingestion, provider adapters |
| `libs/` | 234 | 17,400 | 17,065 (98.1%) | Upstream MonoSketch editor, renamed, with small Potaty changes |
| `shared/` | 57 | 7,750 | 0 (0.0%) | New: Diagram IR, layout engine, renderers, workbench client |
| `src/` | 31 | 2,970 | 924 (31.1%) | Mixed: upstream entry point and styles, new Studio styles and fonts |
| `app/` | 7 | 2,175 | 186 (8.6%) | Mixed: upstream application shell, new workbench controller |
| Root files | 26 | 1,652 | 863 (52.2%) | Mixed: upstream build files, new project documents |
| `docs/` | 12 | 895 | 0 (0.0%) | New |
| `.github/` | 7 | 335 | 0 (0.0%) | New |
| `gradle/` | 2 | 66 | 11 (16.7%) | Mixed |
| `webpack.config.d/` | 2 | 11 | 0 (0.0%) | New |

What "new" does and does not mean:

- "New" counts lines with no match in upstream. It includes documentation and CI
  configuration, not only source code.
- "New" does not mean written by hand. Part of the post-import code was produced by AI coding
  agents run through workflow scripts the owner wrote (see the README section
  "Development history").
- `shared/` has no line-level match, but it is not independent of MonoSketch.
  `shared/layout-engine/.../LabelFormatter.kt` adapts the label-wrapping code of upstream
  `libs/shape/.../Text.kt` (about 30 lines; its header credits the upstream file).
  `shared/layout-engine` depends on the upstream `commons` and `graphicsgeo` modules, and
  `shared/render-core` also depends on `shape`. `shared/renderer-ascii` depends directly on
  the upstream `graphicsgeo`, `shape`, `potaty-bitmap`, `potaty-bitmap-manager` and
  `potaty-board` modules (upstream `monobitmap`, `monobitmap-manager` and `monoboard`). Its
  source is one 72-line file, `AsciiRenderer.kt`, which draws the laid-out diagram with the
  MonoSketch bitmap and board engine (`PotatyBitmapManager`, `PotatyBoard`). The ASCII
  rendering path therefore reuses the MonoSketch engine at build time and at run time.

## Post-import changes

Line counts come from `git log --numstat`. "Files" and "+/-" use rename detection (`-M`);
the last column repeats the count without rename detection, where the package rename shows up
as deletions plus additions. Binary files are counted as files but not as lines.

| Commit | Date | Summary | Files | +/- (`-M`) | +/- (`--no-renames`) |
|---|---|---|---|---|---|
| `c70cee0` | 2026-06-23 | Initial Potaty import: rebranded copy of upstream `5f94dad0` | 293 | +27,144 / -0 | same |
| `e9a605a` | 2026-07-23 | feat: publish the source-grounded Potaty preview | 538 (277 added, 52 modified, 206 renamed, 3 deleted) | +51,923 / -2,634 | 744 files, +70,076 / -20,787 |
| `71755bc` | 2026-07-23 | chore: fix Dependabot Docker scope | 1 | +0 / -9 | same |
| `1b6d4d3` | 2026-07-23 | docs: polish public repository presentation (#12) | 38 (22 deleted, 15 modified, 1 renamed) | +114 / -5,663 | 39 files, +235 / -5,784 |
| (by subject) | 2026-12-21 | fix(ui): restore MonoSketch credit link in the editor footer | 1 | +23 / -1 | same |
| (by subject) | 2026-12-21 | docs(license): add MonoSketch change notices and upstream comparison | 5 | +396 / -3 | same |
| (by subject) | 2026-12-21 | docs(readme): name MonoSketch up front and disclose agent-built work | 3 | +53 / -7 | same |
| (by subject) | 2026-12-21 | docs: re-measure upstream overlap with the attribution changes | 1 | +13 / -8 | same |
| (by subject) | 2026-12-21 | fix(deps): update CSS build lockfile to clear npm audit advisories | 2 | +30 / -29 | same |

Net change from the import to `1b6d4d3` (`git diff --shortstat -M c70cee0 1b6d4d3`): 529 files,
+46,555 / -2,824.

`e9a605a` holds almost all of the new work in one commit, so the history does not show how the
backend, Diagram IR or renderers evolved. Its main parts, by `git log --numstat -M`:

| Area | Files | Lines |
|---|---|---|
| `backend/` | 154 | +27,886 |
| `shared/` | 57 | +8,682 |
| `src/` | 19 | +2,359 / -37 |
| `app/` | 5 changed + 2 renamed | +2,208 / -31 |
| `docs/` | 24 | +1,826 |
| `libs/` package and module rename | 204 renamed | +1,467 / -1,195 |
| `libs/` other edits | 32 | +213 / -35 |
| `tools/`: 6 new agent workflow and review files, plus one added header line in the upstream script `tools/devops/remove_success_test_report` | 7 | +919 |
| Planning document `llm_anything_to_diagram_service_plan.md` | 1 | +3,527 |
| `.github/`, project documents, build files, lockfile | remaining files | see `git show --numstat e9a605a` |

`1b6d4d3` removed the agent workflow scripts and review notes under `tools/review/`, the review
reports under `docs/reviews/`, `docs/REPOSITORY_SETTINGS.md`, the planning document, and the
upstream `Pipfile`, `Pipfile.lock`, `tools/dev-runner.py`,
`tools/devops/remove_success_test_report`, `.run/` configurations and `libs/commons/README.md`.

The 2026-12-21 commits are named by subject because their commit IDs depend on how they are
merged into `main`; find one with `git log --grep "<subject>"`. The table stops at the lockfile
commit. The commits that made later corrections to this page are not listed; run
`git log --numstat -M 1b6d4d3..` to see all December 2026 commits.

## What remains upstream code

- **Manual ASCII editor (`libs/`).** 98.1% of non-blank lines match upstream. Of 234 files, 169
  are identical after normalization, 58 are near-identical (mostly the package rename), 5 are
  modified and 2 are new. Potaty's changes there:
  - packages renamed from `mono.*` to `com.potaty.*`; modules `monobitmap`,
    `monobitmap-manager` and `monoboard` renamed to `potaty-bitmap`, `potaty-bitmap-manager`
    and `potaty-board`; `Mono*` classes renamed to `Potaty*`;
  - new `libs/commons/.../DisplayCells.kt` and its test, for Hangul, CJK and full-width
    character widths, used by `Text.kt` and `TextBitmapFactory.kt`;
  - saved files use the `.potaty` extension, and `.mono` files can still be opened
    (`FileMediator.kt`);
  - the window title uses "Potaty" and falls back to "Untitled" for blank workspace names
    (`BrowserManager.kt`); the footer text changed (`IndicatorView.kt`);
  - two upstream files removed in `e9a605a` (`CharDrawable.kt`, `MockLifecycleOwner.kt`).
- **Application shell (`app/`).** `PotatyApplication.kt` and `PotatyAppModel.kt` are the
  upstream application files, renamed and lightly edited. The workbench controller and its
  tests are new.
- **Build and entry files.** `build.gradle.kts`, `settings.gradle.kts`, `ktlint.gradle`,
  `gradle/libs.versions.toml` and parts of `src/` come from upstream and were changed for the
  new modules, dependency versions and Studio styles. `src/main/resources/index.html` was
  largely rewritten. `gradlew`, `gradle/wrapper/gradle-wrapper.properties` and
  `gradle-wrapper.jar` are byte-identical to upstream. `gradlew.bat` has the same text; upstream
  stores it with CRLF line endings, this repository stores it with LF and `.gitattributes`
  converts it to CRLF on checkout.
- **Binary files.** Six binaries are identical to upstream: `gradle-wrapper.jar`,
  `favicon.png` and four JetBrains Mono `.woff2` fonts.

The `backend/`, `shared/`, `docs/`, `.github/` and `tools/provenance/` trees are new in Potaty,
apart from the label-wrapping code in `shared/layout-engine/.../LabelFormatter.kt` noted above.

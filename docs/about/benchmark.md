# Testing and benchmark

How this reference is checked, and how complete it is next to the official NetExec wiki.

## Benchmark: reference completeness

**Question:** of what NetExec v1.5.1 actually ships, how much does a reference document, and how much
of what it documents is real?

| Reference | Module precision | Module recall | Module F1 | Stale / misspelt names | Long-flag recall |
|---|---|---|---|---|---|
| This guide | 1.000 | 1.000 (126/126) | 1.000 | 0 | 1.000 (176/176) |
| Official wiki (`-M` example) | 0.957 (66/69) | 0.524 (66/126) | 0.677 | 3 | 0.557 (98/176) |

- Wiki modules mentioned anywhere (not only as a runnable `-M` example): 85/126.
- Stale names in the wiki: `mimikatz` (deleted upstream), `ldap-checker` (marked removed), and the typo
  `get-userPasswsord`.
- Wiki modules with no runnable example include `gpp_password`, `masky`, `procdump`, `wdigest`, `timeroast`,
  `slinky`, `laps`, `hash_spider` and `dpapi_hash` (full list in `bench/results.json`).
- Curated layer: 126/126 live modules have phase, prerequisites, opsec and usage notes.
- Runtime (4-core cloud VM, Python 3.13): re-introspect NetExec 1.7 s, render docs/ 0.15 s,
  `mkdocs build --strict` 2.3 s, benchmark 2.3 s.

### Honest reading of the numbers

- The guide's 1.000 scores are a **consistency check, not a win**: its pages are generated from the same
  introspected source the scorer uses as ground truth. What they prove is that nothing is dropped between
  NetExec and the site (two things were, before this benchmark: see below).
- The wiki is hand-written prose and has depth this benchmark does not measure (worked examples, screenshots,
  explanations of core flags). The benchmark only measures coverage and staleness.
- "Precision" here is the share of documented module names that exist in the pinned build. A stale name is
  the closest thing a reference has to a false positive: it sends you to a module that is not there
  (wiki: 3/69 = 4.3 %). There is no detection step, so a classic false-positive rate does not apply.

### Corpus and method

- **Ground truth:** `data/generated/nxc.json`, introspected from NetExec at commit `3999b0ab` (v1.5.1).
  Live modules = not marked `[REMOVED]`, excluding the `example module` template. Flags = every long
  (`--`) flag in every protocol's argparse groups; short flags are too ambiguous to grep.
- **Wiki:** `Pennyw0rth/NetExec-Wiki` at commit `403b4c0` (2026-11-17), all Markdown, GitBook
  escapes (`gpp\_password`) removed before matching.
- **Module documented (wiki):** a runnable `-M <name>` example. **Module documented (guide):** its own page
  not flagged as removed.
- **Flag shown:** the exact flag appears as a whole token anywhere in the reference.
- Scorer: `bench/reference_coverage.py` (read-only; never executes its inputs). Results:
  `bench/results.json`.

### Baselines not run

- **`nxc --help` / `nxc <proto> -L`:** same source as the ground truth, so 100 % by construction, but it
  carries no phase, prerequisites, output or opsec. Nothing to measure.
- **Third-party cheat sheets and blog posts:** not versioned or pinnable to a NetExec release, so a score
  would not be reproducible.

### Reproduce

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt pytest pytest-cov
make benchmark      # clones the wiki at the pinned commit, writes bench/results.json
make integration    # installs NetExec 3999b0ab, re-introspects, requires a byte-identical nxc.json
```

## Bugs this work found and fixed

- `notepad++` rendered to `notepad.md` and overwrote the `notepad` page; both linked to the same page.
  Slugs now spell `+` out (`notepad-plus-plus.md`) and any collision fails the build.
- Multi-line module option docs escaped their collapsible block and code fence: 36 module pages showed
  raw option text below the "Module options" box. Every line is now indented into the block.
- The `-M` / `-o` / `-L` / `--options` flags (argparse group "Modules") were never rendered on any protocol
  page. They are now, with the 137-name `-M` choice list replaced by a link to the module index.
- Curated protocol data: the LDAP page suggested `gpp_password` (SMB-only), the WMI and WinRM pages
  suggested `test_connection` (SMB/MSSQL-only), and the SMB/LDAP notes gave stale module counts (95, 34
  vs 88, 30).
- The weekly sync check would open a new issue every week while drift persisted; it now comments on the
  open `docs-sync` issue.

## Test suite

`make test` (233 tests, under 1 s), CI on Python 3.10 / 3.12 / 3.13 with a 95 % coverage gate:

- **Unit (table-driven, labelled):** slugs, clipping, access-tier rules, loud/quiet opsec classification,
  option-table parsing, escaping helpers.
- **Golden:** regenerating into a temp dir must reproduce the committed `docs/` and `nav_snippet.yml`
  byte for byte, and two runs must be identical.
- **Adversarial:** hostile upstream text (script/img tags, `javascript:` links, pipes, newlines, backtick
  fences, double encoding) must render inert in the real Markdown pipeline and keep every table's column
  count; unexpected module/protocol/category names are refused; 600 kB descriptions and pathological opsec
  text stay linear.
- **Data integrity:** every live module curated with valid phase and known requirement tags, protocol
  "first touch" modules exist and run on that protocol, module counts in notes match the data, every
  argparse flag appears on its protocol page, walkthrough links resolve.
- **Introspection:** AST extraction never executes a module file and survives missing classes, syntax
  errors, undecodable bytes and oversized attributes.
- **Integration (CI):** installs NetExec `3999b0ab` into a venv, re-introspects, and requires the committed
  `nxc.json` byte for byte. Pinned to Python 3.13: argparse files the `-h`/`--verbose`/`--debug` flags into
  different groups on 3.12, and 3.13 dedents docstrings (introspection now normalises those with `cleandoc`). Then `mkdocs build --strict` fails on any broken link.

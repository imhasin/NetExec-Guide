# Changelog

All notable changes to this project are documented here. Format follows
[Keep a Changelog](https://keepachangelog.com/) and
[Semantic Versioning](https://semver.org/); this is a documentation site, so "changes"
means content, structure, tooling and CI rather than tool behaviour.
For this site a major version means a break for readers or anything that consumes it: page URLs
moving or disappearing, or the `data/generated/nxc.json` format changing. New pages, content and
tooling are minor; corrections are patches.

## [Unreleased]

### Added
- "Troubleshooting: gotchas that eat real time" subsection on the methodology page
  (`data/curated/walkthrough.md`): a response-code table (`STATUS_LOGON_FAILURE`,
  `STATUS_PASSWORD_MUST_CHANGE`, `STATUS_ACCOUNT_DISABLED`, `STATUS_ACCOUNT_LOCKED_OUT`,
  `STATUS_ACCOUNT_RESTRICTED`, `STATUS_USER_SESSION_DELETED`) and worked explanations of
  `-u`/`-p` file-pairing semantics with `--no-bruteforce`/`--continue-on-success`.
- Null-session vs. guest-session distinction, Kerberos clock-skew (`KRB_AP_ERR_SKEW`) and
  `STATUS_ACCOUNT_RESTRICTED` → `-k` fallback guidance, and a Kerberoast/AS-REP →
  hashcat (modes `13100`/`18200`) hand-off note, folded into the Scenario 1/2 walkthrough
  steps and the `smb`/`ldap` protocol page notes.
- MSSQL `--local-auth`/`sa`-spray step called out explicitly in Scenario 2, and in the
  `mssql` protocol page notes.

### Changed
- `enable_cmdshell` module note reworded: clarifies that `-x` over MSSQL already toggles
  `xp_cmdshell` automatically, so the module is for deliberate manual control only, not a
  prerequisite for `-x`.

## [1.2.0] - 2026-12-02

### Added
- Test suite (233 tests): table-driven unit tests, golden check of the generated `docs/`, adversarial
  rendering tests through the real Markdown pipeline, curated-data integrity, introspection tests.
- CI (`ci.yml`): Python 3.10/3.12/3.13, 95 % coverage gate, golden + strict site build, an integration job
  that re-introspects NetExec `3999b0ab` and requires a byte-identical `nxc.json`, and a benchmark job.
- Reference-completeness benchmark against the official NetExec wiki (`bench/`, `make benchmark`) and a
  "Testing and benchmark" page on the docs site.
- This changelog.

### Changed
- Reworked the README front page: added an explicit "what this is / why it exists" framing and a
  comparison against the other ways of looking NetExec's surface up (`--help`/`-L`, the official wiki,
  reading the source), and a note that this repo is a documentation site rather than a benchmarkable CLI.
- README trimmed to a front door (what it is, how to read or build it, how it works, why it
  exists); layout, regeneration, curated-field reference and publishing notes move to the docs
  site's About pages.

### Fixed
- `tools/introspect.py` failed on a fresh NetExec install because `~/.nxc/modules` did not exist yet;
  it now creates it.
- `notepad++` overwrote the `notepad` module page (slug collision); collisions now fail the build.
- Multi-line module option docs broke out of their collapsible block on 36 module pages.
- The "Modules" flag group (`-M`, `-o`, `-L`, `--options`) was missing from every protocol page.
- Curated protocol cards pointed at modules that do not run on that protocol (LDAP, WMI, WinRM), and two
  notes had stale module counts.
- Upstream text: `[ ]`, `|` and backticks are escaped and newlines folded, so a description cannot become a
  link or break a table; choices/defaults are escaped; unexpected module/protocol/category names are refused.
- Weekly sync check no longer opens a duplicate issue each week; upstream names go in a code block.

### Security
- CI: `issues: write` moved out of the job that installs and runs upstream NetExec code, into a
  separate job that only files the sync issue.
- Docs deploy moved to `actions/upload-pages-artifact` v4 (v3 is retired and the deploy was
  failing); the deploy job now also refuses to run from any branch but `main`.

## [1.1.0] - 2026-12-01

No page URL changed in the redesign, so it is a minor release.

### Added
- Added a full AD engagement walkthrough to the methodology page.
- Reworked the methodology page around situational why/when reasoning with tiered grouping.

### Changed
- Redesigned the reference as an operator-first, visually scannable site (navigation by task/target,
  per-module phase/prereq/output/opsec, sortable module index).

### Security
- Escape upstream NetExec text when rendering so module/option strings can't inject markup into the
  generated pages.
- Vendor `tablesort` (5.2.1, integrity-checked) locally instead of loading a CDN script without SRI.
- Least-privilege CI: the build job (which pip-installs and runs third-party NetExec code) is read-only;
  Pages/OIDC write is granted to the deploy job alone.
- Pinned GitHub Actions to commit SHAs and scoped workflow token permissions down to what each job needs.

## [1.0.0] - 2026-11-28

### Added
- Source-generated documentation for NetExec v1.5.1: 10 protocols, 126 active modules (137 tracked),
  each tagged with phase, prerequisites and output, plus a kill-chain/methodology view.
- `tools/introspect.py` regenerates `data/generated/nxc.json` from an installed NetExec; `tools/build_site.py`
  renders the MkDocs Material source; `sync-check.yml` diffs the latest NetExec weekly and opens an issue for
  anything new or undocumented.
- MIT license for this documentation (NetExec itself is BSD-2-Clause; see LICENSE).

[Unreleased]: https://github.com/imhasin/NetExec-Guide/compare/v1.2.0...HEAD
[1.2.0]: https://github.com/imhasin/NetExec-Guide/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/imhasin/NetExec-Guide/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/imhasin/NetExec-Guide/releases/tag/v1.0.0

# Changelog

All notable changes to this project are documented here. Format follows
[Keep a Changelog](https://keepachangelog.com/); this is a documentation site, so "changes"
means content, structure, tooling and CI rather than tool behaviour.

## [Unreleased]

### Changed
- Reworked the README front page: added an explicit "what this is / why it exists" framing and a
  comparison against the other ways of looking NetExec's surface up (`--help`/`-L`, the official wiki,
  reading the source), and a note that this repo is a documentation site rather than a benchmarkable CLI.

### Added
- This changelog.

## Security hardening — 2026 (#2)
- Escape upstream NetExec text when rendering so module/option strings can't inject markup into the
  generated pages.
- Vendor `tablesort` (5.2.1, integrity-checked) locally instead of loading a CDN script without SRI.
- Least-privilege CI: the build job (which pip-installs and runs third-party NetExec code) is read-only;
  Pages/OIDC write is granted to the deploy job alone.

## CI least-privilege tokens (#1)
- Pinned GitHub Actions to commit SHAs and scoped workflow token permissions down to what each job needs.

## Site redesign
- Redesigned the reference as an operator-first, visually scannable site (navigation by task/target,
  per-module phase/prereq/output/opsec, sortable module index).

## Methodology
- Added a full AD engagement walkthrough to the methodology page.
- Reworked the methodology page around situational why/when reasoning with tiered grouping.

## Initial release — NetExec reference (v1.5.1)
- Source-generated documentation for NetExec v1.5.1: 10 protocols, 126 active modules (137 tracked),
  each tagged with phase, prerequisites and output, plus a kill-chain/methodology view.
- `tools/introspect.py` regenerates `data/generated/nxc.json` from an installed NetExec; `tools/build_site.py`
  renders the MkDocs Material source; `sync-check.yml` diffs the latest NetExec weekly and opens an issue for
  anything new or undocumented.
- MIT license for this documentation (NetExec itself is BSD-2-Clause; see LICENSE).

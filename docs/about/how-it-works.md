# How it works and why it exists

This is a documentation site about [NetExec](https://github.com/Pennyw0rth/NetExec), not a tool with a command line of its own. The other repos in this set are standalone tools with a benchmarkable output. This one is organised around reference completeness and engagement flow instead of a flag manual, and the [benchmark](benchmark.md) measures reference completeness, not detection.

## How the reference is generated

Every protocol and every module is introspected straight from NetExec's own code (flags, options, hooks and docstrings), then hand-annotated with the one thing the code cannot tell you: *when* to reach for each module in a real engagement. Each module carries a phase, its prerequisites, what it produces and its detection footprint. The whole thing is navigable both as a flat module index and as a kill-chain walkthrough.

It is built against **v1.5.1** ("Yippie-Ki-Yay", commit `3999b0ab`): 10 protocols and 126 active modules (137 tracked including historical and removed ones), including modules not listed in the official wiki at the time of writing (for example `slinky`).

### Layout

```
data/generated/nxc.json   mechanical facts, introspected from NetExec's source (flags, options, hooks, docstrings)
data/curated/*.yml        hand-written fields per module: phase, requires, produces, opsec, notes
tools/introspect.py       regenerates data/generated/nxc.json against an installed NetExec
tools/build_site.py       renders data/generated + data/curated into docs/ (MkDocs Material source)
docs/                     generated Markdown (index, protocols, modules, methodology) plus the hand-written about/ pages
mkdocs.yml                site config
.github/workflows/deploy.yml       builds docs/ and deploys to GitHub Pages on push to main
.github/workflows/sync-check.yml   weekly: installs latest NetExec, diffs its modules/protocols against
                                    data/curated/, opens an issue if anything new or undocumented shows up
```

Only `docs/about/` is written by hand. Do not hand-edit the other pages: re-run `tools/build_site.py` instead, because the golden test fails on any difference.

### Curated field reference

- `ph` (phase): `discovery`, `vulnerability-check`, `enumeration`, `credential-access`, `privilege-escalation`, `execution`, `persistence`, `exfiltration`
- `req` (requires): prerequisites such as `valid-cred`, `admin-cred`, `share-write`, `listener`
- `prod` (produces): outputs such as `hashes`, `cleartext-creds`, `shell`, `ntlm-auth-capture`, `config-change`
- `opsec`: footprint and detection notes
- `note`: methodology notes, meaning why and when to use it and what it pairs with

### Regenerating against a newer NetExec release

```bash
python -m venv .venv && source .venv/bin/activate
pip install git+https://github.com/Pennyw0rth/NetExec pyyaml
python tools/introspect.py data/generated/nxc.json
python tools/build_site.py          # regenerates docs/
```

Then add curated entries (`ph`, `req`, `prod`, `opsec`, `note`) for any new module in `data/curated/modules_*.yml` and re-run `build_site.py`. `sync-check.yml` automates the "did anything change" detection on a weekly schedule and opens an issue listing anything undocumented.

## Why it exists

- **Versus `nxc --help` / `-L` / `--options`:** the built-in help is per-invocation and terse, so you see a module's flags only once you know it exists. This is the whole surface at once: every module on a page with its phase, prerequisites, output and opsec, searchable, cross-linked, and grouped by what you are trying to do.
- **Versus the official wiki:** the wiki is curated prose and lags the code. Modules ship or change faster than it is updated (`slinky` was not listed when this was built). Here the mechanical facts are regenerated from the installed package (`tools/introspect.py`), and `sync-check.yml` diffs the latest NetExec weekly and opens an issue when something new or undocumented appears, so drift is caught instead of accumulating.
- **Versus reading the source:** the source is authoritative but not a map. This keeps the source-derived facts exact while adding the engagement context, the kill-chain view and the per-module "why / when / pairs with" notes, that you would otherwise rebuild in your head every time.

The trade-off is that this is a snapshot pinned to a NetExec version, not the live tool. It is a faster way to plan and look things up. Always confirm a flag against your installed `nxc` before you run it, and regenerate when you upgrade NetExec.

## Scope

This documents NetExec's own protocols and modules as shipped upstream: attack techniques already built into a widely used, actively maintained open-source pentesting tool, with notes on detection footprint so defenders and operators alike know what each module touches.

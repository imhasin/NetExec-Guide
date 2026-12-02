# NetExec Reference

📖 **Documentation: https://imhasin.github.io/NetExec-Guide/** — [Methodology / kill-chain walkthrough](https://imhasin.github.io/NetExec-Guide/methodology/) · [Protocols](https://imhasin.github.io/NetExec-Guide/protocols/) · [Modules](https://imhasin.github.io/NetExec-Guide/modules/)

A source-generated, operator-first reference for [NetExec](https://github.com/Pennyw0rth/NetExec) (nxc):
every protocol and every module introspected straight from NetExec's own code — flags, options, hooks and
docstrings — then hand-annotated with the one thing the code can't tell you: *when* to reach for each module in
a real engagement. Each module carries a phase, its prerequisites, what it produces, and its detection
footprint, and the whole thing is navigable both as a flat module index and as a kill-chain walkthrough. Built
against **v1.5.1** ("Yippie-Ki-Yay", commit `3999b0ab`): 10 protocols, 126 active modules (137 total tracked
including historical/removed ones), including modules not listed in the official wiki at the time of writing
(e.g. `slinky`).

**Benchmark:** covers 126/126 live modules and 176/176 long flags of NetExec v1.5.1; the official wiki
has a runnable example for 66/126 modules and shows 98/176 flags ([method and caveats](https://imhasin.github.io/NetExec-Guide/about/benchmark/)).
Tests: `make test` (233 tests), CI re-introspects pinned NetExec and requires byte-identical output.

> **Not a CLI tool.** The other repos in this set are standalone tools with a benchmarkable output; this one is
> a documentation site *about* NetExec, so it's structured around reference completeness and engagement flow
> rather than a feature/flag manual of its own. The benchmark measures reference completeness, not detection.

## Why this exists (vs the other NetExec references)

- **vs `nxc --help` / `-L` / `--options`:** the built-in help is per-invocation and terse — you see a module's
  flags only once you know it exists. This is the whole surface at once: every module on a page with its phase,
  prerequisites, output and opsec, searchable, cross-linked, and grouped by what you're trying to *do*.
- **vs the official wiki:** the wiki is curated prose and lags the code — modules ship or change faster than
  it's updated (`slinky` wasn't listed when this was built). Here the mechanical facts are regenerated from the
  installed package (`tools/introspect.py`), and `sync-check.yml` diffs the latest NetExec weekly and opens an
  issue when something new or undocumented appears, so drift is caught instead of accumulating.
- **vs reading the source:** the source is authoritative but not a map. This keeps the source-derived facts
  exact while adding the engagement context — the kill-chain/methodology view and per-module "why/when/pairs
  with" notes — that you'd otherwise rebuild in your head every time.

The trade-off is honest: this is a snapshot pinned to a NetExec version, not the live tool. It's a faster way to
*plan and look things up*; always confirm a flag against your installed `nxc` before you run it, and
regenerate (below) when you upgrade NetExec.

Free to use, copy, modify and redistribute by anyone — see [License](#license).

## Layout

```
data/generated/nxc.json   mechanical facts, introspected from NetExec's source (flags, options, hooks, docstrings)
data/curated/*.yml        hand-written fields per module: phase, requires, produces, opsec, notes
tools/introspect.py       regenerates data/generated/nxc.json against an installed NetExec
tools/build_site.py       renders data/generated + data/curated into docs/ (MkDocs Material source)
docs/                     generated Markdown — do not hand-edit, re-run build_site.py instead
mkdocs.yml                site config
.github/workflows/deploy.yml       builds docs/ and deploys to GitHub Pages on push to main
.github/workflows/sync-check.yml   weekly: installs latest NetExec, diffs its modules/protocols against
                                    data/curated/, opens an issue if anything new or undocumented shows up
```

## Regenerating against a newer NetExec release

```bash
python -m venv .venv && source .venv/bin/activate
pip install git+https://github.com/Pennyw0rth/NetExec pyyaml
python tools/introspect.py data/generated/nxc.json
python tools/build_site.py          # regenerates docs/
```

Then add curated entries (`ph`, `req`, `prod`, `opsec`, `note`) for any new module in `data/curated/modules_*.yml`
and re-run `build_site.py`. `sync-check.yml` automates the "did anything change" detection on a weekly schedule
and opens an issue listing anything undocumented.

## Local preview

```bash
pip install -r requirements.txt
mkdocs serve
```

## Publishing to GitHub Pages

1. Push this repo to GitHub.
2. In the repo's **Settings → Pages**, set **Source** to **GitHub Actions**.
3. Push to `main` (or run the `Build and deploy docs` workflow manually) — `deploy.yml` builds and publishes
   automatically to `https://<user>.github.io/<repo>/`.

## Curated field reference

- `ph` (phase): `discovery`, `vulnerability-check`, `enumeration`, `credential-access`, `privilege-escalation`,
  `execution`, `persistence`, `exfiltration`
- `req` (requires): prerequisites such as `valid-cred`, `admin-cred`, `share-write`, `listener`
- `prod` (produces): outputs such as `hashes`, `cleartext-creds`, `shell`, `ntlm-auth-capture`, `config-change`
- `opsec`: footprint/detection notes
- `note`: methodology notes — why/when to use it, what it pairs with

## Scope note

This documents NetExec's own protocols and modules as shipped upstream — attack techniques already built into
a widely used, actively maintained open-source pentesting tool, with notes on detection footprint so defenders
and operators alike know what each module touches.

## License

[MIT](LICENSE) — free for anyone to use, copy, modify and redistribute, with no cost and no restriction beyond
keeping the copyright notice. NetExec itself is BSD-2-Clause; see the LICENSE file for how the two apply.

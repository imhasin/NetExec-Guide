# NetExec Reference

Comprehensive documentation for [NetExec](https://github.com/Pennyw0rth/NetExec) (nxc), built from the source
rather than transcribed from `--help`, with a methodology/kill-chain view layered on top.

Built against **v1.5.1** ("Yippie-Ki-Yay", commit `3999b0ab`): 10 protocols, 126 active modules (137 total
tracked including historical/removed ones), each tagged with phase, prerequisites and output — including modules
not listed in the official wiki at the time of writing (e.g. `slinky`).

Live site: **https://imhasin.github.io/NetExec-Guide/**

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

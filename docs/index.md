# NetExec reference

Comprehensive, generated-from-source documentation of [NetExec](https://github.com/Pennyw0rth/NetExec) (nxc),
built against **v1.5.1** ("Yippie-Ki-Yay", commit `3999b0ab`).

- **10** protocols documented with every command-line flag.
- **127** active modules documented (plus 11 tracked as removed/historical), each tagged with
  phase, prerequisites, and output, including modules not listed on the official wiki (e.g. `slinky`).
- A [methodology view](methodology/index.md) groups every module by kill-chain phase instead of by protocol,
  so you can go from "what do I have" to "what can I run" directly.

## How this is built

All mechanical facts (flags, options, hooks, docstrings) are introspected directly from the NetExec source
with `tools/introspect.py` — nothing here is hand-transcribed from `--help` output. Phase/requires/produces/opsec
fields are curated by hand in `data/curated/` on top of that. See the repo README for how to regenerate against
a newer nxc release.

## Start here

- [Protocol reference](protocols/index.md) — classic per-protocol docs (flags + modules)
- [Methodology / kill-chain view](methodology/index.md) — modules grouped by attack phase

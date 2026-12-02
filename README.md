# NetExec Reference

A source-generated, operator-first reference for [NetExec](https://github.com/Pennyw0rth/NetExec) (`nxc`): every protocol and every module, with flags and options taken from NetExec's own code and annotated with when to use each module in a real engagement. It is a documentation site, not a tool, and it is built against NetExec v1.5.1.

**Docs: https://imhasin.github.io/NetExec-Guide/** · [Changelog](CHANGELOG.md)

## Install

There is nothing to install: read it at https://imhasin.github.io/NetExec-Guide/. To build it locally:

```
git clone https://github.com/imhasin/netexec-guide.git
cd netexec-guide
pip install -r requirements.txt
mkdocs serve
```

## How it works

Flags, options, hooks and docstrings are introspected from the installed NetExec package into `data/generated/nxc.json`. Hand-written per-module fields (phase, prerequisites, output, detection footprint, notes) live in `data/curated/`. `tools/build_site.py` renders both into the MkDocs Material pages, and CI re-introspects the pinned NetExec and fails on any difference. A weekly check diffs the latest NetExec and opens an issue when something new or undocumented appears.

## Why it exists

`nxc --help` shows a module's flags only once you know the module exists, the official wiki is hand-written prose that lags the code, and the source is authoritative but not a map. This reference regenerates the mechanical facts from the source and adds the engagement context on top. In the benchmark it covers 126/126 live modules and 176/176 long flags of NetExec v1.5.1, where the official wiki has a runnable example for 66/126 modules ([method and caveats](https://imhasin.github.io/NetExec-Guide/about/benchmark/)).

## Documentation

The [docs site](https://imhasin.github.io/NetExec-Guide/) has the [kill-chain walkthrough](https://imhasin.github.io/NetExec-Guide/methodology/), the [protocol](https://imhasin.github.io/NetExec-Guide/protocols/) and [module](https://imhasin.github.io/NetExec-Guide/modules/) references, [how it works and why it exists](https://imhasin.github.io/NetExec-Guide/about/how-it-works/), [testing and benchmark](https://imhasin.github.io/NetExec-Guide/about/benchmark/) and [development](https://imhasin.github.io/NetExec-Guide/about/development/) notes. Sources are in [`docs/`](docs/).

## License

[MIT](LICENSE). NetExec itself is BSD-2-Clause; see the LICENSE file for how the two apply.

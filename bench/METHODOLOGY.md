# Benchmark methodology

Full write-up, results and caveats: [docs/about/benchmark.md](../docs/about/benchmark.md)
(published at https://imhasin.github.io/NetExec-Guide/about/benchmark/).

- Ground truth: `data/generated/nxc.json`, NetExec `3999b0ab` (v1.5.1).
- Compared reference: `Pennyw0rth/NetExec-Wiki` @ `403b4c09ea790e2eba99ac3b09af72f5cc6ee65d`.
- Scorer: `reference_coverage.py`. Output: `results.json` (CI re-runs it and requires the same numbers).
- Run: `make benchmark`.

# Development

## Local preview

```bash
pip install -r requirements.txt
mkdocs serve
```

## Tests

`make test` runs the suite (233 tests). CI re-introspects the pinned NetExec and requires byte-identical output. The suite and the benchmark are described on the [testing and benchmark](benchmark.md) page.

## Publishing to GitHub Pages

1. Push the repo to GitHub.
2. In the repo's **Settings > Pages**, set **Source** to **GitHub Actions**.
3. Push to `main` (or run the `Build and deploy docs` workflow manually). `deploy.yml` builds and publishes automatically to `https://<user>.github.io/<repo>/`.

The workflow follows least privilege: the build job, which installs and runs third-party packages, has `contents: read` only. Pages and OIDC write access is granted to the deploy job alone, and the deploy job runs only on `main`. Actions are pinned by full commit SHA.

## License notes

The repository is [MIT](https://github.com/imhasin/NetExec-Guide/blob/main/LICENSE): free for anyone to use, copy, modify and redistribute, with no cost and no restriction beyond keeping the copyright notice. NetExec itself is BSD-2-Clause; see the LICENSE file for how the two apply.

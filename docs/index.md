# NetExec Reference

Operator-first, generated-from-source documentation of
[NetExec](https://github.com/Pennyw0rth/NetExec) (nxc), built against **v1.5.1**
("Yippie-Ki-Yay", commit `3999b0ab`).

<div class="grid cards" markdown>

-   :material-sitemap: __Methodology / kill-chain__

    ---

    The fastest way in. Four engagement scenarios start-to-finish, then every module
    grouped by *what you already hold* → *what you can run next*.

    [:octicons-arrow-right-24: Open the kill-chain view](methodology/index.md)

-   :material-console-network: __Protocols__

    ---

    Per-protocol reference: every command-line flag, plus the modules that ride each
    protocol with their phase and loot at a glance.

    [:octicons-arrow-right-24: Browse 10 protocols](protocols/index.md)

-   :material-view-grid-plus: __All modules__

    ---

    127 active modules (11 more tracked as removed), each tagged with
    access tier, phase, prerequisites and output. Grouped by phase, sortable.

    [:octicons-arrow-right-24: Module index](modules/index.md)

-   :material-source-branch: __How it's built__

    ---

    Flags and docstrings are introspected from source; phase/requires/produces/opsec
    are curated on top. Nothing is transcribed from `--help`.

    [:octicons-arrow-right-24: How it works and regenerating against a newer nxc](about/how-it-works.md)

</div>

## First three commands on any engagement

```bash
nxc smb <range> --generate-hosts-file hosts.txt    # sweep: who's domain-joined, who's standalone
nxc smb <dc> -u '' -p '' --pass-pol                 # lockout policy before you spray anything
nxc ldap <dc> -u '' -p ''                           # confirm the domain name, try an anon bind
```

!!! tip "Start from what you hold"
    If you already have a credential, skip straight to the
    [module quick reference by situation](methodology/index.md#module-quick-reference-by-situation) —
    it's organised around exactly that question.

## Where to go next

- [How it works and why it exists](about/how-it-works.md)
- [Testing and benchmark](about/benchmark.md)
- [Development](about/development.md)
- [Changelog](https://github.com/imhasin/NetExec-Guide/blob/main/CHANGELOG.md)

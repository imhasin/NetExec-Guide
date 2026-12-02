# `certipy-find`

> certipy find command with options to export the result to text/csv/json. Default: Show only vulnerable templates

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">domain info</span> <span class="nxc-badge nb-prod">files</span> |

!!! tip "When to use it"

    Wraps Certipy's find logic inside nxc. By default only vulnerable templates are shown; options export text/csv/json.

!!! success "Opsec — quiet"

    LDAP reads; large queries against the Configuration partition.

??? note "Module options (`-o KEY=value`)"

    ```text
    VULN        Show only vulnerable configurations (Default: True)
    ENABLED     Show only enabled templates

    Export options:
    TEXT        Export results to a plain text file
    CSV         Export results to a CSV file
    JSON        Export results to a JSON file
    ```

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M certipy-find
```

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/certipy-find.py` (142 lines)</small>

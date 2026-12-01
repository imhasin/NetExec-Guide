# `mssql_cbt`

> Checks whether Channel Binding is enabled on the MSSQL database

<p class="nxc-badges"><span class="nxc-badge nb-none">No cred</span> <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">mssql</span></p>

| | |
|---|---|
| **Access tier** | You have no credential yet |
| **Phase** | :material-bug-check: Vulnerability checks |
| **Protocols** | `mssql` |
| **Requires** | `none` |
| **Produces** | <span class="nxc-badge nb-prod">vuln status</span> |

!!! tip "When to use it"

    Checks whether Channel Binding (EPA) is enabled, relevant for NTLM relay to MSSQL.

!!! note "Opsec / footprint"

    Connection attempts only.

??? note "Module options (`-o KEY=value`)"

    ```text
    No options available
    ```

## Usage

```bash
nxc mssql <target> -u <user> -p <pass> -M mssql_cbt
```

## See also

[`mssql` protocol](../protocols/mssql.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/mssql_cbt.py` (58 lines)</small>

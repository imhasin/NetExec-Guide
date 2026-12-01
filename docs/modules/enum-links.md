# `enum_links`

> Enumerate linked SQL Servers and their login configurations.

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">mssql</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `mssql` |
| **Requires** | `sql-login` |
| **Produces** | <span class="nxc-badge nb-prod">domain info</span> |

!!! warning "Extra prerequisite"

    On top of the access tier above, this needs **a SQL login**.

!!! tip "When to use it"

    Lists linked servers and how their logins are mapped.

!!! note "Opsec / footprint"

    SQL reads.

## Usage

```bash
nxc mssql <target> -u <user> -p <pass> -M enum_links
```

## See also

[`mssql` protocol](../protocols/mssql.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/enum_links.py` (55 lines)</small>

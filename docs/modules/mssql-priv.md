# `mssql_priv`

> Enumerate and exploit MSSQL privileges

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">mssql</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-arrow-up-bold-box: Privilege escalation / abuse |
| **Protocols** | `mssql` |
| **Requires** | `sql-login` |
| **Produces** | <span class="nxc-badge nb-prod">config change</span> |

!!! warning "Extra prerequisite"

    On top of the access tier above, this needs **a SQL login**.

!!! tip "When to use it"

    Enumerate (ACTION=enum_priv) and exploit (privesc/rollback) MSSQL privilege paths such as impersonation and ownership chains.

!!! note "Opsec / footprint"

    Impersonation-based privilege changes inside SQL Server.

??? note "Module options (`-o KEY=value`)"

    ```text
    ACTION    Specifies the action to perform:
        - enum_priv (default)
        - privesc
        - rollback (remove sysadmin privilege)
    ```

## Usage

```bash
nxc mssql <target> -u <user> -p <pass> -M mssql_priv
```

## See also

[`mssql` protocol](../protocols/mssql.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/mssql_priv.py` (471 lines)</small>

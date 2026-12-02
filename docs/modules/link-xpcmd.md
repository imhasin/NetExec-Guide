# `link_xpcmd`

> Run xp_cmdshell commands on a linked SQL server

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-execution">Execution</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">mssql</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-flash: Execution / shells |
| **Protocols** | `mssql` |
| **Requires** | `sql-login`, `linked-server` |
| **Produces** | <span class="nxc-badge nb-prod-hot">shell</span> |

!!! warning "Extra prerequisite"

    On top of the access tier above, this needs **a SQL login, a linked SQL server**.

!!! tip "When to use it"

    Run OS commands on a linked SQL server.

!!! note "Opsec / footprint"

    Runs xp_cmdshell on the linked server.

??? note "Module options (`-o KEY=value`)"

    ```text
    Defines the options for running xp_cmdshell commands on a linked server.
    LINKED_SERVER    The name of the linked SQL server to target.
    CMD              The command to run via xp_cmdshell.
    ```

## Usage

```bash
nxc mssql <target> -u <user> -p <pass> -M link_xpcmd
```

## See also

[`mssql` protocol](../protocols/mssql.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/link_xpcmd.py` (53 lines)</small>

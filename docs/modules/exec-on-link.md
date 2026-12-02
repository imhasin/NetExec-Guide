# `exec_on_link`

> Execute commands on a SQL Server linked server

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

    Pivot through linked servers.

!!! note "Opsec / footprint"

    Executes commands on the remote linked server under the link's mapped login.

??? note "Module options (`-o KEY=value`)"

    ```text
    LINKED_SERVER: The name of the linked server to execute the command on.
    COMMAND: The command to execute on the linked server.
    ```

## Usage

```bash
nxc mssql <target> -u <user> -p <pass> -M exec_on_link
```

## See also

[`mssql` protocol](../protocols/mssql.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/exec_on_link.py` (44 lines)</small>

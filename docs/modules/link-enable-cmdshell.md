# `link_enable_cmdshell`

> Enable or disable xp_cmdshell on a linked MSSQL server

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">mssql</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-arrow-up-bold-box: Privilege escalation / abuse |
| **Protocols** | `mssql` |
| **Requires** | `sql-login`, `linked-server` |
| **Produces** | <span class="nxc-badge nb-prod">config change</span> |

!!! warning "Extra prerequisite"

    On top of the access tier above, this needs **a SQL login, a linked SQL server**.

!!! tip "When to use it"

    Remote equivalent of enable_cmdshell.

!!! note "Opsec / footprint"

    Reconfigures xp_cmdshell on the linked server.

??? note "Module options (`-o KEY=value`)"

    ```text
    Defines the options for enabling or disabling xp_cmdshell on the linked server.
    ACTION           Specifies whether to enable or disable:
                      - enable (default)
                      - disable
    LINKED_SERVER    The name of the linked SQL server to target.
    ```

## Usage

```bash
nxc mssql <target> -u <user> -p <pass> -M link_enable_cmdshell
```

## See also

[`mssql` protocol](../protocols/mssql.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/link_enable_cmdshell.py` (103 lines)</small>

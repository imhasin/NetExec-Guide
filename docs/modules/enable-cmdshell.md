# `enable_cmdshell`

> Enable or disable xp_cmdshell in MSSQL Server

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">mssql</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-arrow-up-bold-box: Privilege escalation / abuse |
| **Protocols** | `mssql` |
| **Requires** | `sql-sysadmin` |
| **Produces** | <span class="nxc-badge nb-prod">config change</span> |

!!! tip "When to use it"

    Manually enables or disables xp_cmdshell. nxc's -x already toggles xp_cmdshell on and off automatically around each command, so you only need this module for deliberate manual control (e.g. leaving it enabled across several -x calls, or re-disabling it afterwards for opsec).

!!! note "Opsec / footprint"

    Reconfigures the SQL Server (sp_configure); logged in SQL error log and often alerted.

??? note "Module options (`-o KEY=value`)"

    ```text
    ACTION      enable or disable xp_cmdshell

    Examples
    --------
    netexec mssql $TARGET -u $username -p $password -M enable_cmdshell -o ACTION=enable
    netexec mssql $TARGET -u $username -p $password -M enable_cmdshell -o ACTION=disable
    ```

## Usage

```bash
nxc mssql <target> -u <user> -p <pass> -M enable_cmdshell
```

## See also

[`mssql` protocol](../protocols/mssql.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/enable_cmdshell.py` (80 lines)</small>

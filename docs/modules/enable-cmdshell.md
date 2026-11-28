# enable_cmdshell

`Low-priv` · protocols: `mssql` · category: Privilege Escalation

Enable or disable xp_cmdshell in MSSQL Server

- **Phase:** `privilege-escalation`
- **Requires:** sql-sysadmin
- **Produces:** config-change

## Opsec

Reconfigures the SQL Server (sp_configure); logged in SQL error log and often alerted.

## Notes

Enables or disables xp_cmdshell so that -x works.

## Module options

```text
ACTION      enable or disable xp_cmdshell

Examples
--------
netexec mssql $TARGET -u $username -p $password -M enable_cmdshell -o ACTION=enable
netexec mssql $TARGET -u $username -p $password -M enable_cmdshell -o ACTION=disable
```

## Example

```bash
nxc mssql <target> -u user -p pass -M enable_cmdshell
```

Source: `nxc/modules/enable_cmdshell.py` (80 lines)
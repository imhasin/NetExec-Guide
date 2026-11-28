# link_enable_cmdshell

`Low-priv` · protocols: `mssql` · category: Privilege Escalation

Enable or disable xp_cmdshell on a linked MSSQL server

- **Phase:** `privilege-escalation`
- **Requires:** sql-login, linked-server
- **Produces:** config-change

## Opsec

Reconfigures xp_cmdshell on the linked server.

## Notes

Remote equivalent of enable_cmdshell.

## Module options

```text
Defines the options for enabling or disabling xp_cmdshell on the linked server.
ACTION           Specifies whether to enable or disable:
                  - enable (default)
                  - disable
LINKED_SERVER    The name of the linked SQL server to target.
```

## Example

```bash
nxc mssql <target> -u user -p pass -M link_enable_cmdshell
```

Source: `nxc/modules/link_enable_cmdshell.py` (103 lines)
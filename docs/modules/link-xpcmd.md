# link_xpcmd

`Low-priv` · protocols: `mssql` · category: Privilege Escalation

Run xp_cmdshell commands on a linked SQL server

- **Phase:** `execution`
- **Requires:** sql-login, linked-server
- **Produces:** shell

## Opsec

Runs xp_cmdshell on the linked server.

## Notes

Run OS commands on a linked SQL server.

## Module options

```text
Defines the options for running xp_cmdshell commands on a linked server.
LINKED_SERVER    The name of the linked SQL server to target.
CMD              The command to run via xp_cmdshell.
```

## Example

```bash
nxc mssql <target> -u user -p pass -M link_xpcmd
```

Source: `nxc/modules/link_xpcmd.py` (53 lines)
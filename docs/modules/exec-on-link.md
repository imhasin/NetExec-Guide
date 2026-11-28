# exec_on_link

`Low-priv` · protocols: `mssql` · category: Privilege Escalation

Execute commands on a SQL Server linked server

- **Phase:** `execution`
- **Requires:** sql-login, linked-server
- **Produces:** shell

## Opsec

Executes commands on the remote linked server under the link's mapped login.

## Notes

Pivot through linked servers.

## Module options

```text
LINKED_SERVER: The name of the linked server to execute the command on.
COMMAND: The command to execute on the linked server.
```

## Example

```bash
nxc mssql <target> -u user -p pass -M exec_on_link
```

Source: `nxc/modules/exec_on_link.py` (44 lines)
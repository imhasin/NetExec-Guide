# mssql_priv

`Low-priv` · protocols: `mssql` · category: Privilege Escalation

Enumerate and exploit MSSQL privileges

- **Phase:** `privilege-escalation`
- **Requires:** sql-login
- **Produces:** config-change

## Opsec

Impersonation-based privilege changes inside SQL Server.

## Notes

Enumerate (ACTION=enum_priv) and exploit (privesc/rollback) MSSQL privilege paths such as impersonation and ownership chains.

## Module options

```text
ACTION    Specifies the action to perform:
    - enum_priv (default)
    - privesc
    - rollback (remove sysadmin privilege)
```

## Example

```bash
nxc mssql <target> -u user -p pass -M mssql_priv
```

Source: `nxc/modules/mssql_priv.py` (471 lines)
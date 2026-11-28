# enum_logins

`Low-priv` · protocols: `mssql` · category: Enumeration

Enumerate SQL Server logins (SQL, Domain, Local users)

- **Phase:** `enumeration`
- **Requires:** sql-login
- **Produces:** domain-info

## Opsec

SQL reads.

## Notes

Lists SQL, domain and local logins on the instance.

## Example

```bash
nxc mssql <target> -u user -p pass -M enum_logins
```

Source: `nxc/modules/enum_logins.py` (87 lines)
# enum_links

`Low-priv` · protocols: `mssql` · category: Enumeration

Enumerate linked SQL Servers and their login configurations.

- **Phase:** `enumeration`
- **Requires:** sql-login
- **Produces:** domain-info

## Opsec

SQL reads.

## Notes

Lists linked servers and how their logins are mapped.

## Example

```bash
nxc mssql <target> -u user -p pass -M enum_links
```

Source: `nxc/modules/enum_links.py` (55 lines)
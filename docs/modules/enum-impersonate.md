# enum_impersonate

`Low-priv` · protocols: `mssql` · category: Enumeration

Enumerate users with impersonation privileges

- **Phase:** `enumeration`
- **Requires:** sql-login
- **Produces:** domain-info

## Opsec

SQL reads.

## Notes

Lists logins that can be impersonated (IMPERSONATE permission).

## Example

```bash
nxc mssql <target> -u user -p pass -M enum_impersonate
```

Source: `nxc/modules/enum_impersonate.py` (49 lines)
# mssql_cbt

`Low-priv` · protocols: `mssql` · category: Enumeration

Checks whether Channel Binding is enabled on the MSSQL database

- **Phase:** `vulnerability-check`
- **Requires:** none
- **Produces:** vuln-status

## Opsec

Connection attempts only.

## Notes

Checks whether Channel Binding (EPA) is enabled, relevant for NTLM relay to MSSQL.

## Module options

```text
No options available
```

## Example

```bash
nxc mssql <target> -u user -p pass -M mssql_cbt
```

Source: `nxc/modules/mssql_cbt.py` (58 lines)
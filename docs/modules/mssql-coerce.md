# mssql_coerce

`Low-priv` · protocols: `mssql` · category: Privilege Escalation

Execute SQL commands To interact with a specified LISTENER for coercion/exfiltration

- **Phase:** `privilege-escalation`
- **Requires:** sql-login, listener
- **Produces:** ntlm-auth-capture

## Opsec

Uses SQL procedures (e.g. xp_dirtree style UNC access) to make the SQL service account authenticate to LISTENER.

## Notes

SQL-based coercion of the service account's NTLM authentication.

## Module options

```text
LISTENER       LISTENER for exploitation
L              Alias for LISTENER
```

## Example

```bash
nxc mssql <target> -u user -p pass -M mssql_coerce
```

Source: `nxc/modules/mssql_coerce.py` (80 lines)
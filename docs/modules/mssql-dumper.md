# mssql_dumper

`Low-priv` · protocols: `mssql` · category: Credential Dumping

Search for Sensitive Data across all databases

- **Phase:** `credential-access`
- **Requires:** sql-login
- **Produces:** cleartext-creds, files

## Opsec

Scans all accessible databases; heavy queries.

## Notes

Searches all databases for sensitive data using presets, regex or LIKE patterns.

## Module options

```text
SHOW_DATA    Display the actual row data values of the matched columns (default: True)
REGEX        Semicolon-separated regex(es) to search for in **Cell Values**
LIKE_SEARCH  Comma-separated list or filename of column names to specifically look for
USE_PRESET   Use a predefined set of regex patterns for common PII (default: True)
SAVE         Save the output to sqlite database (default: True)
```

## Example

```bash
nxc mssql <target> -u user -p pass -M mssql_dumper
```

Source: `nxc/modules/mssql_dumper.py` (148 lines)
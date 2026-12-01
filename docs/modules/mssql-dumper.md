# `mssql_dumper`

> Search for Sensitive Data across all databases

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">mssql</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `mssql` |
| **Requires** | `sql-login` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod">files</span> |

!!! warning "Extra prerequisite"

    On top of the access tier above, this needs **a SQL login**.

!!! tip "When to use it"

    Searches all databases for sensitive data using presets, regex or LIKE patterns.

!!! note "Opsec / footprint"

    Scans all accessible databases; heavy queries.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `SHOW_DATA` | Display the actual row data values of the matched columns (default: True) |
    | `REGEX` | Semicolon-separated regex(es) to search for in **Cell Values** |
    | `LIKE_SEARCH` | Comma-separated list or filename of column names to specifically look for |
    | `USE_PRESET` | Use a predefined set of regex patterns for common PII (default: True) |
    | `SAVE` | Save the output to sqlite database (default: True) |

## Usage

```bash
nxc mssql <target> -u <user> -p <pass> -M mssql_dumper -o SHOW_DATA=<value>
```

Options: `SHOW_DATA`, `REGEX`, `LIKE_SEARCH`, `USE_PRESET`, `SAVE` — pass with `-o KEY=value`.

## See also

[`mssql` protocol](../protocols/mssql.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/mssql_dumper.py` (148 lines)</small>

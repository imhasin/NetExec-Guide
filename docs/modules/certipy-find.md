# certipy-find

`Low-priv` · protocols: `ldap` · category: Enumeration

certipy find command with options to export the result to text/csv/json. Default: Show only vulnerable templates

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** domain-info, files

## Opsec

LDAP reads; large queries against the Configuration partition.

## Notes

Wraps Certipy's find logic inside nxc. By default only vulnerable templates are shown; options export text/csv/json.

## Module options

```text
VULN        Show only vulnerable configurations (Default: True)
ENABLED     Show only enabled templates

Export options:
TEXT        Export results to a plain text file
CSV         Export results to a CSV file
JSON        Export results to a JSON file
```

## Example

```bash
nxc ldap <target> -u user -p pass -M certipy-find
```

Source: `nxc/modules/certipy-find.py` (142 lines)
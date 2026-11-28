# whoami

`Low-priv` · protocols: `ldap` · category: Enumeration

Get details of provided user

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** domain-info

## Opsec

LDAP reads.

## Notes

Shows details of a given user (groups, flags, attributes).

## Module options

```text
USER  Enumerate information about a different SamAccountName
```

## Example

```bash
nxc ldap <target> -u user -p pass -M whoami
```

Source: `nxc/modules/whoami.py` (134 lines)
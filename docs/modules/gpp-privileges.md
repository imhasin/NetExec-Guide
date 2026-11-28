# gpp_privileges

`Low-priv` · protocols: `smb` · category: Enumeration

Extracts privileges assigned via GPOs and resolves SIDs via LDAP.

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** domain-info

## Opsec

Reads SYSVOL and does LDAP SID resolution.

## Notes

Extracts restricted-group/privilege GPO settings, useful for finding who was granted local admin via GPO.

## Module options

```text
NO_LDAP      If set to True, disables LDAP queries for resolving SIDs.
```

## Example

```bash
nxc smb <target> -u user -p pass -M gpp_privileges
```

Source: `nxc/modules/gpp_privileges.py` (234 lines)
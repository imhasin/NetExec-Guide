# entra-id

`Low-priv` · protocols: `ldap` · category: Enumeration

Find the Entra ID sync server

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** host-info

## Opsec

LDAP reads.

## Notes

Finds the Entra ID (Azure AD Connect) sync server so it can be targeted with the msol module.

## Module options

```text
No options available.
```

## Example

```bash
nxc ldap <target> -u user -p pass -M entra-id
```

Source: `nxc/modules/entra-id.py` (83 lines)
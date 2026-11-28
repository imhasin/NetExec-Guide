# obsolete

`Low-priv` · protocols: `ldap` · category: Enumeration

Extract all obsolete operating systems from LDAP

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** host-info

## Opsec

LDAP reads.

## Notes

Lists computer objects running obsolete operating systems.

## Module options

```text
No module-specific options required.
```

## Example

```bash
nxc ldap <target> -u user -p pass -M obsolete
```

Source: `nxc/modules/obsolete.py` (86 lines)
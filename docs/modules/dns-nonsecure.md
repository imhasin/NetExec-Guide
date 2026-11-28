# dns-nonsecure

`Low-priv` · protocols: `ldap` · category: Enumeration

Detects DNS zones that allow nonsecure dynamic updates

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** domain-info

## Opsec

LDAP reads.

## Notes

Finds AD-integrated DNS zones allowing nonsecure dynamic updates.

## Module options

```text
No options available
```

## Example

```bash
nxc ldap <target> -u user -p pass -M dns-nonsecure
```

Source: `nxc/modules/dns-nonsecure.py` (68 lines)
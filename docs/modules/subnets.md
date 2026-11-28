# subnets

`Low-priv` · protocols: `ldap` · category: Enumeration

Retrieves the different Sites and Subnets of an Active Directory

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** domain-info

## Opsec

LDAP reads.

## Notes

Lists AD Sites and Subnets, useful for scoping internal ranges.

## Module options

```text
SHOWSERVERS    Toggle printing of servers (default: true)
```

## Example

```bash
nxc ldap <target> -u user -p pass -M subnets
```

Source: `nxc/modules/subnets.py` (110 lines)
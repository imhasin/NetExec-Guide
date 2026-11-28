# badsuccessor

`Low-priv` · protocols: `ldap` · category: Enumeration

Check if vulnerable to bad successor attack (DMSA)

- **Phase:** `vulnerability-check`
- **Requires:** valid-cred
- **Produces:** vuln-status

## Opsec

LDAP reads only.

## Notes

Checks for the dMSA (delegated Managed Service Account) condition behind the BadSuccessor issue by reviewing permissions on OUs.

## Module options

```text
No options available
```

## Example

```bash
nxc ldap <target> -u user -p pass -M badsuccessor
```

Source: `nxc/modules/badsuccessor.py` (216 lines)
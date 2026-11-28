# sccm

`Low-priv` · protocols: `ldap` · category: Enumeration

Find a SCCM infrastructure in the Active Directory

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** host-info

## Opsec

LDAP reads.

## Notes

Locates SCCM/MECM infrastructure (site servers, management points) through the System Management container.

## Module options

```text
BASE_DN            The base domain name for the LDAP query
REC_RESOLVE        Resolve members of groups recursively. Default: False
```

## Example

```bash
nxc ldap <target> -u user -p pass -M sccm
```

Source: `nxc/modules/sccm.py` (287 lines)
# adcs

`Low-priv` · protocols: `ldap` · category: Enumeration

Find PKI Enrollment Services in Active Directory and Certificate Templates Names

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** domain-info

## Opsec

LDAP reads only; queries the Configuration partition.

## Notes

First step of the AD CS workflow. Lists enrollment services (CAs) and template names, which feed later template review.

## Module options

```text
SERVER             PKI Enrollment Server to enumerate templates for. Default is None, use CN name
BASE_DN            The base domain name for the LDAP query
```

## Example

```bash
nxc ldap <target> -u user -p pass -M adcs
```

Source: `nxc/modules/adcs.py` (132 lines)
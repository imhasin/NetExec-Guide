# laps

`Low-priv` · protocols: `ldap` · category: Credential Dumping

Retrieves all LAPS passwords which the account has read permissions for.

- **Phase:** `credential-access`
- **Requires:** valid-cred, laps-read-rights
- **Produces:** cleartext-creds

## Opsec

LDAP reads of ms-Mcs-AdmPwd / msLAPS-Password attributes.

## Notes

Reads every LAPS password the current account is allowed to read. Plain LAPS and Windows LAPS are both handled.

## Module options

```text
COMPUTER    Computer name or wildcard ex: WIN-S10, WIN-* etc. Default: *
```

## Example

```bash
nxc ldap <target> -u user -p pass -M laps
```

Source: `nxc/modules/laps.py` (71 lines)
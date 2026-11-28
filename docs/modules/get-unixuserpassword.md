# get-unixUserPassword

`Low-priv` · protocols: `ldap` · category: Credential Dumping

Get unixUserPassword attribute from all users in ldap

- **Phase:** `credential-access`
- **Requires:** valid-cred
- **Produces:** cleartext-creds, hashes

## Opsec

LDAP reads.

## Notes

Reads unixUserPassword for all users.

## Example

```bash
nxc ldap <target> -u user -p pass -M get-unixUserPassword
```

Source: `nxc/modules/get-unixUserPassword.py` (46 lines)
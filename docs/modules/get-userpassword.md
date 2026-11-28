# get-userPassword

`Low-priv` · protocols: `ldap` · category: Credential Dumping

Get userPassword attribute from all users in ldap

- **Phase:** `credential-access`
- **Requires:** valid-cred
- **Produces:** cleartext-creds, hashes

## Opsec

LDAP reads.

## Notes

Reads userPassword for all users.

## Example

```bash
nxc ldap <target> -u user -p pass -M get-userPassword
```

Source: `nxc/modules/get-userPassword.py` (46 lines)
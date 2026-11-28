# get-info-users

`Low-priv` · protocols: `ldap` · category: Credential Dumping

Get the info field of all users. May contain password

- **Phase:** `credential-access`
- **Requires:** valid-cred
- **Produces:** cleartext-creds

## Opsec

LDAP reads.

## Notes

Dumps the info attribute of users, which sometimes holds passwords.

## Module options

```text
FILTER    Apply the FILTER (grep-like) (default: '')
```

## Example

```bash
nxc ldap <target> -u user -p pass -M get-info-users
```

Source: `nxc/modules/get-info-users.py` (45 lines)
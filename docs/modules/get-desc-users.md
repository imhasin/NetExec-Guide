# get-desc-users

`Low-priv` · protocols: `ldap` · category: Credential Dumping

Get description of the users. May contain password

- **Phase:** `credential-access`
- **Requires:** valid-cred
- **Produces:** cleartext-creds

## Opsec

LDAP reads.

## Notes

Dumps user description attributes, which sometimes contain passwords. See also user-desc for a more configurable version.

## Module options

```text
FILTER    Apply the FILTER (grep-like) (default: '')
PASSWORDPOLICY    Is the windows password policy enabled ? (default: False)
MINLENGTH    Minimum password length to match, only used if PASSWORDPOLICY is True (default: 6)
```

## Example

```bash
nxc ldap <target> -u user -p pass -M get-desc-users
```

Source: `nxc/modules/get-desc-users.py` (98 lines)
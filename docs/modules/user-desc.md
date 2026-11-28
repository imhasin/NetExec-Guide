# user-desc

`Low-priv` · protocols: `ldap` · category: Credential Dumping

Get user descriptions stored in Active Directory

- **Phase:** `credential-access`
- **Requires:** valid-cred
- **Produces:** cleartext-creds

## Opsec

LDAP reads.

## Notes

Configurable description search (filters, keyword lists) for secrets left in user descriptions.

## Module options

```text
LDAP_FILTER     Custom LDAP search filter (fully replaces the default search)
DESC_FILTER     An additional search filter for descriptions (supports wildcard *)
DESC_INVERT     An additional search filter for descriptions (shows non matching)
USER_FILTER     An additional search filter for usernames (supports wildcard *)
USER_INVERT     An additional search filter for usernames (shows non matching)
KEYWORDS        Use a custom set of keywords (comma separated)
ADD_KEYWORDS    Add additional keywords to the default set (comma separated)
```

## Example

```bash
nxc ldap <target> -u user -p pass -M user-desc
```

Source: `nxc/modules/user-desc.py` (168 lines)
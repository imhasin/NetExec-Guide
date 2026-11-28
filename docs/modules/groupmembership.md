# groupmembership

`Low-priv` · protocols: `ldap` · category: Enumeration

Query the groups to which a user belongs.

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** domain-info

## Opsec

LDAP reads.

## Notes

Shows the groups a user belongs to.

## Module options

```text
USER    Choose a username to query group membership
```

## Example

```bash
nxc ldap <target> -u user -p pass -M groupmembership
```

Source: `nxc/modules/groupmembership.py` (86 lines)
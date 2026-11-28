# tombstone

`Low-priv` · protocols: `ldap` · category: Enumeration

Query, restore and delete AD objects

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** domain-info

## Opsec

LDAP reads; restore and delete actions modify the directory.

## Notes

Query, restore or delete objects in the Deleted Objects container.

## Module options

```text
ACTION      Specify the action to execute: query, restore or delete. Default is query.
ID          The id of which object you want to restore.
DN          The DN of which object you want to delete.

Usage:
nxc ldap $DC-IP -u Username -p Password -M tombstone
nxc ldap $DC-IP -u Username -p Password -M tombstone -o ACTION=query
nxc ldap $DC-IP -u Username -p Password -M tombstone -o ACTION=restore ID=5ad162c9-97b1-4a90-a17c-5c2aedb7d1e3
nxc ldap $DC-IP -u Username -p Password -M tombstone -o ACTION=delete DN="CN=test,OU=Users,DC=test,DC=local"
```

## Example

```bash
nxc ldap <target> -u user -p pass -M tombstone
```

Source: `nxc/modules/tombstone.py` (134 lines)
# `tombstone`

> Query, restore and delete AD objects

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">domain info</span> |

!!! tip "When to use it"

    Query, restore or delete objects in the Deleted Objects container.

!!! success "Opsec — quiet"

    LDAP reads; restore and delete actions modify the directory.

??? note "Module options (`-o KEY=value`)"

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

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M tombstone
```

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/tombstone.py` (134 lines)</small>

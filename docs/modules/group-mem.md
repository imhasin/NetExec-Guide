# `group-mem`

> \[REMOVED\] Retrieves all the members within a Group

!!! warning "Removed from current NetExec"

    Kept here for historical reference only — not shipped in the documented build.

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Protocols** | `ldap` |
| **Requires** | `none` |
| **Produces** | <span class="nxc-badge nb-prod">—</span> |

!!! note "Opsec / footprint"

    _not documented_

??? note "Module options (`-o KEY=value`)"

    ```text
    [REMOVED] Use the ldap flag '--groups "Administrators"' instead of the module group-mem.

    group-mem: Specify group-mem to call the module
    GROUP: Specify the GROUP option to query for that group's members
    Usage: nxc ldap $DC-IP -u Username -p Password -M group-mem -o GROUP="domain admins"
           nxc ldap $DC-IP -u Username -p Password -M group-mem -o GROUP="domain controllers"
    ```

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M group-mem
```

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/group-mem.py` (97 lines)</small>

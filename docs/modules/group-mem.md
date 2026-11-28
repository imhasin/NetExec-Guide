# group-mem

`Low-priv` · protocols: `ldap` · category: Enumeration

> **Removed from current NetExec** — kept here for historical reference only.

[REMOVED] Retrieves all the members within a Group

## Module options

```text
[REMOVED] Use the ldap flag '--groups "Administrators"' instead of the module group-mem.

group-mem: Specify group-mem to call the module
GROUP: Specify the GROUP option to query for that group's members
Usage: nxc ldap $DC-IP -u Username -p Password -M group-mem -o GROUP="domain admins"
       nxc ldap $DC-IP -u Username -p Password -M group-mem -o GROUP="domain controllers"
```

## Example

```bash
nxc ldap <target> -u user -p pass -M group-mem
```

Source: `nxc/modules/group-mem.py` (97 lines)
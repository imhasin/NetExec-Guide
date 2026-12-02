# `reg-query`

> Performs a registry query on the machine

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> |

!!! tip "When to use it"

    General-purpose remote registry query/delete tool.

!!! note "Opsec / footprint"

    Remote registry read (and optional delete).

??? note "Module options (`-o KEY=value`)"

    ```text
    PATH    Registry key path to query
    KEY     Registry key value to retrieve
    VALUE   Registry key value to set (only used for modification)
            Will add a new registry key if the registry key does not already exist
    TYPE    Type of registry to modify, add or delete. Default type : REG_SZ.
            Type supported: REG_NONE, REG_SZ, REG_EXPAND_SZ,REG_BINARY, REG_DWORD, REG_DWORD_BIG_ENDIAN, REG_LINK, REG_MULTI_SZ, REG_QWORD
    DELETE  If set to True, delete a registry key if it does exist
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M reg-query
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/reg-query.py` (162 lines)</small>

# reg-query

`Admin-tier` · protocols: `smb` · category: Enumeration

Performs a registry query on the machine

- **Phase:** `enumeration`
- **Requires:** admin-cred
- **Produces:** host-info

## Opsec

Remote registry read (and optional delete).

## Notes

General-purpose remote registry query/delete tool.

## Module options

```text
PATH    Registry key path to query
KEY     Registry key value to retrieve
VALUE   Registry key value to set (only used for modification)
        Will add a new registry key if the registry key does not already exist
TYPE    Type of registry to modify, add or delete. Default type : REG_SZ.
        Type supported: REG_NONE, REG_SZ, REG_EXPAND_SZ,REG_BINARY, REG_DWORD, REG_DWORD_BIG_ENDIAN, REG_LINK, REG_MULTI_SZ, REG_QWORD
DELETE  If set to True, delete a registry key if it does exist
```

## Example

```bash
nxc smb <target> -u user -p pass -M reg-query
```

Source: `nxc/modules/reg-query.py` (162 lines)
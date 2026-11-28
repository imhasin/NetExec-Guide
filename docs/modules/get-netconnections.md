# get_netconnections

`Admin-tier` · protocols: `smb`, `wmi` · category: Enumeration

Uses WMI to query network connections.

- **Phase:** `enumeration`
- **Requires:** admin-cred
- **Produces:** host-info

## Opsec

WMI query.

## Notes

Lists active network connections, an alternative to netstat without a shell.

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M get_netconnections
```

Source: `nxc/modules/get_netconnections.py` (36 lines)
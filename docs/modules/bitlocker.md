# bitlocker

`Admin-tier` · protocols: `smb`, `wmi` · category: Enumeration

Enumerating BitLocker Status on target(s) If it is enabled or disabled.

- **Phase:** `enumeration`
- **Requires:** admin-cred
- **Produces:** host-info

## Opsec

WMI query.

## Notes

Reports BitLocker protection status per volume.

## Module options

```text
USAGE:

NetExec smb <IP> -u <username> -p <password> -M bitlocker
NetExec wmi <IP> -u <username> -p <password> -M bitlocker (Better option to use on real life.)
```

## Example

```bash
nxc smb <target> -u user -p pass -M bitlocker
```

Source: `nxc/modules/bitlocker.py` (116 lines)
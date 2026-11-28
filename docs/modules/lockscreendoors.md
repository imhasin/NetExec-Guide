# lockscreendoors

`Admin-tier` · protocols: `smb` · category: Enumeration

Detect Windows lock screen backdoors by checking FileDescriptions of accessibility binaries.

- **Phase:** `enumeration`
- **Requires:** admin-cred
- **Produces:** host-info

## Opsec

Reads file metadata for accessibility binaries.

## Notes

Detects lock-screen backdoors (sticky-keys style persistence) by checking replaced accessibility binaries.

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M lockscreendoors
```

Source: `nxc/modules/lockscreendoors.py` (89 lines)
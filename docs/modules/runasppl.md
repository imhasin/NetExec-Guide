# runasppl

`Admin-tier` · protocols: `smb` · category: Enumeration

Check if the registry value RunAsPPL is set or not

- **Phase:** `enumeration`
- **Requires:** admin-cred
- **Produces:** host-info

## Opsec

Remote registry read.

## Notes

Checks whether RunAsPPL (LSA protection) is enabled, which affects whether lsass-dump modules will work.

## Example

```bash
nxc smb <target> -u user -p pass -M runasppl
```

Source: `nxc/modules/runasppl.py` (53 lines)
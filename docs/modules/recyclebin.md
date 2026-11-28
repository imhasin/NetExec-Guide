# recyclebin

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Lists and exports users' recycle bins

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** files

## Opsec

Lists and copies files from each user's Recycle Bin.

## Notes

Looks for sensitive deleted-but-recoverable files.

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M recyclebin
```

Source: `nxc/modules/recyclebin.py` (106 lines)
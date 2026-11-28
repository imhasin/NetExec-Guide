# notepad++

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Extracts notepad++ unsaved files.

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** files

## Opsec

Reads Notepad++ backup/unsaved files from user profiles.

## Notes

Same idea as notepad, for Notepad++'s unsaved-file cache.

## Example

```bash
nxc smb <target> -u user -p pass -M notepad++
```

Source: `nxc/modules/notepad++.py` (55 lines)
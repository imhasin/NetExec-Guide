# recent_files

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Extracts recently modified files

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** files

## Opsec

Enumerates recently modified files across user profiles.

## Notes

Quick loot pass for interesting recently-touched files.

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M recent_files
```

Source: `nxc/modules/recent_files.py` (39 lines)
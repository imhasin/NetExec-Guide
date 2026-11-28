# rclone

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Searches for rclone.conf and deobscures credentials

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** cleartext-creds

## Opsec

Reads rclone.conf and deobscures the obscured passwords (reversible obscuring, not real encryption).

## Notes

Common exfil-tool config credential recovery.

## Module options

```text
No module options.
```

## Example

```bash
nxc smb <target> -u user -p pass -M rclone
```

Source: `nxc/modules/rclone.py` (88 lines)
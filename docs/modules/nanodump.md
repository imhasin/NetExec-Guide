# nanodump

`Admin-tier` · protocols: `smb`, `mssql` · category: Credential Dumping

Get lsass dump using nanodump and parse the result with pypykatz

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** hashes

## Opsec

Drops and runs nanodump, a minimal-footprint lsass dumper; still detectable by behavior-based EDR.

## Notes

Alternative lsass-dump method to lsassy/procdump when those are signatured.

## Module options

```text
TMP_DIR             Path where process dump should be saved on target system (default: C:\\Windows\\Temp\\)
NANO_PATH           Path where nano.exe is on your system (default: OS temp directory)
NANO_EXE_NAME       Name of the nano executable (default: nano.exe)
DIR_RESULT          Location where the dmp are stored (default: DIR_RESULT = NANO_PATH)
```

## Example

```bash
nxc smb <target> -u user -p pass -M nanodump
```

Source: `nxc/modules/nanodump.py` (268 lines)
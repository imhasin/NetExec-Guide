# procdump

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Get lsass dump using procdump64 and parse the result with pypykatz

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** hashes

## Opsec

Drops and runs Sysinternals procdump64.exe; file-write + process-create events, commonly signatured by EDR.

## Notes

Classic lsass dump via Sysinternals procdump + pypykatz parsing.

## Module options

```text
TMP_DIR             Path where process dump should be saved on target system (default: C:\\Windows\\Temp\\)
PROCDUMP_PATH       Path where procdump.exe is on your system (default: /tmp/), if changed embeded version will not be used
PROCDUMP_EXE_NAME   Name of the procdump executable (default: procdump.exe), if changed embeded version will not be used
DIR_RESULT          Location where the dmp are stored (default: DIR_RESULT = PROCDUMP_PATH)
```

## Example

```bash
nxc smb <target> -u user -p pass -M procdump
```

Source: `nxc/modules/procdump.py` (158 lines)
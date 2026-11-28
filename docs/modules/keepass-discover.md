# keepass_discover

`Admin-tier` · protocols: `smb` · category: Enumeration

Search for KeePass-related files and process.

- **Phase:** `enumeration`
- **Requires:** admin-cred
- **Produces:** host-info, files

## Opsec

Searches the filesystem and process list remotely.

## Notes

Finds KeePass installs/config/db files as a precursor to keepass_trigger.

## Module options

```text
SEARCH_TYPE     Specify what to search, between:
                  PROCESS     Look for running KeePass.exe process only
                  FILES       Look for KeePass-related files (KeePass.config.xml, .kdbx, KeePass.exe) only, may take some time
                  ALL         Look for running KeePass.exe process and KeePass-related files (default)

SEARCH_PATH     Comma-separated remote locations where to search for KeePass-related files (you must add single quotes around the paths if they include spaces)
                Default: 'C:\\Users\\','$env:PROGRAMFILES','env:ProgramFiles(x86)'
```

## Example

```bash
nxc smb <target> -u user -p pass -M keepass_discover
```

Source: `nxc/modules/keepass_discover.py` (71 lines)
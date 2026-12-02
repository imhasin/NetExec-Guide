# `keepass_discover`

> Search for KeePass-related files and process.

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> <span class="nxc-badge nb-prod">files</span> |

!!! tip "When to use it"

    Finds KeePass installs/config/db files as a precursor to keepass_trigger.

!!! note "Opsec / footprint"

    Searches the filesystem and process list remotely.

??? note "Module options (`-o KEY=value`)"

    ```text
    SEARCH_TYPE     Specify what to search, between:
                      PROCESS     Look for running KeePass.exe process only
                      FILES       Look for KeePass-related files (KeePass.config.xml, .kdbx, KeePass.exe) only, may take some time
                      ALL         Look for running KeePass.exe process and KeePass-related files (default)

    SEARCH_PATH     Comma-separated remote locations where to search for KeePass-related files (you must add single quotes around the paths if they include spaces)
                    Default: 'C:\\Users\\','$env:PROGRAMFILES','env:ProgramFiles(x86)'
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M keepass_discover
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/keepass_discover.py` (71 lines)</small>

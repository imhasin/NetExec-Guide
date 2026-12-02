# `notepad`

> Extracts content from Windows Notepad tab state binary files.

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">files</span> |

!!! tip "When to use it"

    Recovers unsaved Notepad content left in tab-state binary files.

!!! note "Opsec / footprint"

    Reads Notepad tab-state files from user profiles.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `KILL` | Kill for notepad.exe process. Default: False |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M notepad -o KILL=<value>
```

Options: `KILL` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/notepad.py` (201 lines)</small>

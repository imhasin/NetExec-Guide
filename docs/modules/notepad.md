# `notepad++`

> Extracts notepad++ unsaved files.

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">files</span> |

!!! tip "When to use it"

    Same idea as notepad, for Notepad++'s unsaved-file cache.

!!! note "Opsec / footprint"

    Reads Notepad++ backup/unsaved files from user profiles.

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M notepad++
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/notepad++.py` (55 lines)</small>

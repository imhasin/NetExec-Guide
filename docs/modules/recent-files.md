# `recent_files`

> Extracts recently modified files

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">files</span> |

!!! tip "When to use it"

    Quick loot pass for interesting recently-touched files.

!!! note "Opsec / footprint"

    Enumerates recently modified files across user profiles.

??? note "Module options (`-o KEY=value`)"

    ```text
    No options available
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M recent_files
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/recent_files.py` (39 lines)</small>

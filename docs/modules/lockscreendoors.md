# `lockscreendoors`

> Detect Windows lock screen backdoors by checking FileDescriptions of accessibility binaries.

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> |

!!! tip "When to use it"

    Detects lock-screen backdoors (sticky-keys style persistence) by checking replaced accessibility binaries.

!!! success "Opsec — quiet"

    Reads file metadata for accessibility binaries.

??? note "Module options (`-o KEY=value`)"

    ```text
    No options available
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M lockscreendoors
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/lockscreendoors.py` (89 lines)</small>

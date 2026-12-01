# `install_elevated`

> Checks for AlwaysInstallElevated

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> |

!!! tip "When to use it"

    Checks AlwaysInstallElevated, a classic local-privesc misconfiguration, remotely across many hosts at once.

!!! note "Opsec / footprint"

    Remote registry read.

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M install_elevated
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/install_elevated.py` (71 lines)</small>

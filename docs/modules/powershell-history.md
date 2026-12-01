# `powershell_history`

> Extracts PowerShell history for all users and looks for sensitive commands.

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod">files</span> |

!!! tip "When to use it"

    Looks for secrets typed into PowerShell by past interactive sessions.

!!! note "Opsec / footprint"

    Reads PSReadLine history files from every user profile.

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M powershell_history
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/powershell_history.py` (65 lines)</small>

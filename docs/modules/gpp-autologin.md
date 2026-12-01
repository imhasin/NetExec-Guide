# `gpp_autologin`

> Searches the domain controller for registry.xml to find autologon information and returns the username and password.

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! tip "When to use it"

    Classic GPP autologon credential extraction from SYSVOL.

!!! success "Opsec — quiet"

    Reads SYSVOL (registry.xml) over SMB; no admin needed.

??? note "Module options (`-o KEY=value`)"

    ```text
    No options available.
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M gpp_autologin
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/gpp_autologin.py` (54 lines)</small>

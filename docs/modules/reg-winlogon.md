# `reg-winlogon`

> Collect autologon credential stored in the registry

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! tip "When to use it"

    Reads DefaultUserName/DefaultPassword autologon credentials from the registry.

!!! note "Opsec / footprint"

    Remote registry read of the Winlogon key.

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M reg-winlogon
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/reg-winlogon.py` (47 lines)</small>

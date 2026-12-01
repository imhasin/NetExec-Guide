# `snipped`

> Downloads screenshots taken by the (new) Snipping Tool.

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">files</span> |

!!! tip "When to use it"

    Recovers recent screenshots that may contain sensitive on-screen data.

!!! note "Opsec / footprint"

    Copies Snipping Tool cache files from user profiles.

??? note "Module options (`-o KEY=value`)"

    ```text
    USERS: Download only specified user(s); format: -o USERS=user1,user2,user3
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M snipped
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/snipped.py` (135 lines)</small>

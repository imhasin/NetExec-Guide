# `rclone`

> Searches for rclone.conf and deobscures credentials

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! tip "When to use it"

    Common exfil-tool config credential recovery.

!!! note "Opsec / footprint"

    Reads rclone.conf and deobscures the obscured passwords (reversible obscuring, not real encryption).

??? note "Module options (`-o KEY=value`)"

    ```text
    No module options.
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M rclone
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/rclone.py` (88 lines)</small>

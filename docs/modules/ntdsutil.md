# `ntdsutil`

> Dump NTDS with ntdsutil

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `admin-cred-dc` |
| **Produces** | <span class="nxc-badge nb-prod-hot">ntds</span> |

!!! warning "Extra prerequisite"

    On top of the access tier above, this needs **admin specifically on a DC**.

!!! tip "When to use it"

    NTDS dump using the built-in ntdsutil IFM method as an alternative to --ntds.

!!! note "Opsec / footprint"

    Runs ntdsutil.exe remotely via exec method; generates a VSS snapshot.

??? note "Module options (`-o KEY=value`)"

    ```text
    Dump NTDS with ntdsutil
    Module by @zblurx

    DIR_RESULT  Local dir to write ntds dump. If specified, the local dump will not be deleted after parsing
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M ntdsutil
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/ntdsutil.py` (179 lines)</small>

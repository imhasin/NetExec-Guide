# `msol`

> Dump MSOL cleartext password and Entra ID credentials from the localDB on the Entra ID Connect Server

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! tip "When to use it"

    Recovers the MSOL/Entra Connect sync account's cleartext password, which usually has DCSync rights.

!!! note "Opsec / footprint"

    Reads the ADSync localDB on the Entra Connect server; use enum_dns/entra-id first to find the right host.

??? note "Module options (`-o KEY=value`)"

    ```text
    No module options available.
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M msol
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/msol.py` (46 lines)</small>

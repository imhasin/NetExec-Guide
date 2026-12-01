# `wifi`

> Get key of all wireless interfaces

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span> <span class="nxc-badge nb-proto">winrm</span> <span class="nxc-badge nb-proto">mssql</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb`, `wmi`, `winrm`, `mssql` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! tip "When to use it"

    Pulls saved Wi-Fi PSKs from a host, useful when pivoting toward physical/network access.

!!! note "Opsec / footprint"

    Reads saved wireless profiles via netsh/registry.

??? note "Module options (`-o KEY=value`)"

    ```text
    No options available
    ```

## Usage

=== "smb"

    ```bash
    nxc smb <target> -u <user> -p <pass> -M wifi
    ```

=== "wmi"

    ```bash
    nxc wmi <target> -u <user> -p <pass> -M wifi
    ```

=== "winrm"

    ```bash
    nxc winrm <target> -u <user> -p <pass> -M wifi
    ```

=== "mssql"

    ```bash
    nxc mssql <target> -u <user> -p <pass> -M wifi
    ```

## See also

[`smb` protocol](../protocols/smb.md) · [`wmi` protocol](../protocols/wmi.md) · [`winrm` protocol](../protocols/winrm.md) · [`mssql` protocol](../protocols/mssql.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/wifi.py` (47 lines)</small>

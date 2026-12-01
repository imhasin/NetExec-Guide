# `wam`

> Dump access token from Token Broker Cache. More info here https://blog.xpnsec.com/wam-bam/. Module by zblurx

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span> <span class="nxc-badge nb-proto">winrm</span> <span class="nxc-badge nb-proto">mssql</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb`, `wmi`, `winrm`, `mssql` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod-hot">tickets</span> |

!!! tip "When to use it"

    Extracts cached Azure AD / Entra ID tokens left by Windows Account Manager.

!!! note "Opsec / footprint"

    Reads the Token Broker Cache (WAM) database.

??? note "Module options (`-o KEY=value`)"

    ```text
    No options available
    ```

## Usage

=== "smb"

    ```bash
    nxc smb <target> -u <user> -p <pass> -M wam
    ```

=== "wmi"

    ```bash
    nxc wmi <target> -u <user> -p <pass> -M wam
    ```

=== "winrm"

    ```bash
    nxc winrm <target> -u <user> -p <pass> -M wam
    ```

=== "mssql"

    ```bash
    nxc mssql <target> -u <user> -p <pass> -M wam
    ```

## See also

[`smb` protocol](../protocols/smb.md) · [`wmi` protocol](../protocols/wmi.md) · [`winrm` protocol](../protocols/winrm.md) · [`mssql` protocol](../protocols/mssql.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/wam.py` (45 lines)</small>

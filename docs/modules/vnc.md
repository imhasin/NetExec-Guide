# `vnc`

> Loot Passwords from VNC server and client configurations

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span> <span class="nxc-badge nb-proto">winrm</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb`, `wmi`, `winrm` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! tip "When to use it"

    Recovers VNC passwords (weakly obfuscated DES) from common VNC implementations.

!!! note "Opsec / footprint"

    Reads VNC server/client config files/registry remotely.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `NO_REMOTEOPS` | Do not use RemoteRegistry. Will not dump RealVNC, ThighVNC and TigerVNC passwords. Default is False |

## Usage

=== "smb"

    ```bash
    nxc smb <target> -u <user> -p <pass> -M vnc -o NO_REMOTEOPS=<value>
    ```

=== "wmi"

    ```bash
    nxc wmi <target> -u <user> -p <pass> -M vnc -o NO_REMOTEOPS=<value>
    ```

=== "winrm"

    ```bash
    nxc winrm <target> -u <user> -p <pass> -M vnc -o NO_REMOTEOPS=<value>
    ```

Options: `NO_REMOTEOPS` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [`wmi` protocol](../protocols/wmi.md) · [`winrm` protocol](../protocols/winrm.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/vnc.py` (216 lines)</small>

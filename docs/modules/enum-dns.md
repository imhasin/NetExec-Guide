# `enum_dns`

> Uses WMI to dump DNS from an AD DNS Server

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `smb`, `wmi` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> |

!!! tip "When to use it"

    Dumps DNS records via WMI on an AD-integrated DNS server; needs admin.

!!! success "Opsec — quiet"

    WMI query against the DNS server role.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `DOMAIN` | Domain to enumerate DNS for. Defaults to all zones. |

## Usage

=== "smb"

    ```bash
    nxc smb <target> -u <user> -p <pass> -M enum_dns -o DOMAIN=<value>
    ```

=== "wmi"

    ```bash
    nxc wmi <target> -u <user> -p <pass> -M enum_dns -o DOMAIN=<value>
    ```

Options: `DOMAIN` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [`wmi` protocol](../protocols/wmi.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/enum_dns.py` (69 lines)</small>

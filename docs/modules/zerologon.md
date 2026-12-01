# `zerologon`

> Module to check if the DC is vulnerable to Zerologon aka CVE-2020-1472

<p class="nxc-badges"><span class="nxc-badge nb-none">No cred</span> <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span></p>

| | |
|---|---|
| **Access tier** | You have no credential yet |
| **Phase** | :material-bug-check: Vulnerability checks |
| **Protocols** | `smb`, `wmi` |
| **Requires** | `none` |
| **Produces** | <span class="nxc-badge nb-prod">vuln status</span> |

!!! tip "When to use it"

    Checks CVE-2020-1472 exposure. Treat exploitation as a one-way, high-impact action.

!!! note "Opsec / footprint"

    Sends a bounded number of Netlogon auth attempts; the default check is non-destructive, but exploitation (not in this module) resets the DC machine account password and can break the domain if misused.

## Usage

=== "smb"

    ```bash
    nxc smb <target> -u <user> -p <pass> -M zerologon
    ```

=== "wmi"

    ```bash
    nxc wmi <target> -u <user> -p <pass> -M zerologon
    ```

## See also

[`smb` protocol](../protocols/smb.md) · [`wmi` protocol](../protocols/wmi.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/zerologon.py` (111 lines)</small>

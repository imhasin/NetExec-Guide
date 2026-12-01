# `ioxidresolver`

> This module helps you to identify hosts that have additional active interfaces

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `smb`, `wmi` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> |

!!! tip "When to use it"

    Finds additional network interfaces of a host via the DCOM OXID resolver, useful for multi-homed pivot discovery.

!!! success "Opsec — quiet"

    DCOM/RPC OXID resolver query; low footprint.

??? note "Module options (`-o KEY=value`)"

    ```text
    DIFFERENT show only ip address if different from target ip (Default: False)
    ```

## Usage

=== "smb"

    ```bash
    nxc smb <target> -u <user> -p <pass> -M ioxidresolver
    ```

=== "wmi"

    ```bash
    nxc wmi <target> -u <user> -p <pass> -M ioxidresolver
    ```

## See also

[`smb` protocol](../protocols/smb.md) · [`wmi` protocol](../protocols/wmi.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/ioxidresolver.py` (50 lines)</small>

# `bitlocker`

> Enumerating BitLocker Status on target(s) If it is enabled or disabled.

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `smb`, `wmi` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> |

!!! tip "When to use it"

    Reports BitLocker protection status per volume.

!!! success "Opsec — quiet"

    WMI query.

??? note "Module options (`-o KEY=value`)"

    ```text
    USAGE:

    NetExec smb <IP> -u <username> -p <password> -M bitlocker
    NetExec wmi <IP> -u <username> -p <password> -M bitlocker (Better option to use on real life.)
    ```

## Usage

=== "smb"

    ```bash
    nxc smb <target> -u <user> -p <pass> -M bitlocker
    ```

=== "wmi"

    ```bash
    nxc wmi <target> -u <user> -p <pass> -M bitlocker
    ```

## See also

[`smb` protocol](../protocols/smb.md) · [`wmi` protocol](../protocols/wmi.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/bitlocker.py` (116 lines)</small>

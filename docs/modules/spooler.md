# `spooler`

> Detect if print spooler is enabled or not

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `smb`, `wmi` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> |

!!! tip "When to use it"

    Flags whether the Print Spooler is running, a prerequisite for several coercion attacks (PrinterBug).

!!! note "Opsec / footprint"

    RPC probe to the spooler service.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `PORT` | Port to check (defaults to 135) |

## Usage

=== "smb"

    ```bash
    nxc smb <target> -u <user> -p <pass> -M spooler -o PORT=<value>
    ```

=== "wmi"

    ```bash
    nxc wmi <target> -u <user> -p <pass> -M spooler -o PORT=<value>
    ```

Options: `PORT` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [`wmi` protocol](../protocols/wmi.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/spooler.py` (109 lines)</small>

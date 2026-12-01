# `test_connection`

> Pings a host

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-discovery">Discovery</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">mssql</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-radar: Discovery (no credential yet) |
| **Protocols** | `smb`, `mssql` |
| **Requires** | `none` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> |

!!! tip "When to use it"

    Quick reachability check before running heavier modules against a host.

!!! note "Opsec / footprint"

    Simple ping/connectivity check.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `HOST` | Host to ping |

## Usage

=== "smb"

    ```bash
    nxc smb <target> -u <user> -p <pass> -M test_connection -o HOST=<value>
    ```

=== "mssql"

    ```bash
    nxc mssql <target> -u <user> -p <pass> -M test_connection -o HOST=<value>
    ```

Options: `HOST` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [`mssql` protocol](../protocols/mssql.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/test_connection.py` (38 lines)</small>

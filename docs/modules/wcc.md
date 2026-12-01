# `wcc`

> Check various security configuration items on Windows machines

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> <span class="nxc-badge nb-prod">files</span> |

!!! tip "When to use it"

    Batches a set of common Windows hardening checks (similar to a mini security baseline) in one pass.

!!! note "Opsec / footprint"

    Multiple registry/config reads bundled into one report.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `OUTPUT_FORMAT` | Format for report (Default: 'json') |
    | `OUTPUT` | Path for report |
    | `QUIET` | Do not print results to stdout (Default: False) |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M wcc -o OUTPUT_FORMAT=<value>
```

Options: `OUTPUT_FORMAT`, `OUTPUT`, `QUIET` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/wcc.py` (749 lines)</small>

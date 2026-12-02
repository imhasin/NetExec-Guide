# `dfscoerce`

> \[REMOVED\] Module to check if the DC is vulnerable to DFSCoerce, credit to @filip_dragovic/@Wh04m1001 and @topotam

!!! warning "Removed from current NetExec"

    Kept here for historical reference only — not shipped in the documented build.

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Protocols** | `smb` |
| **Requires** | `none` |
| **Produces** | <span class="nxc-badge nb-prod">—</span> |

!!! note "Opsec / footprint"

    _not documented_

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `LISTENER` | Listener Address (defaults to 127.0.0.1) |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M dfscoerce -o LISTENER=<value>
```

Options: `LISTENER` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/dfscoerce.py` (22 lines)</small>

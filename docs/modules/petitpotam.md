# `petitpotam`

> \[REMOVED\] Module to check if the DC is vulnerable to PetitPotam, credit to @topotam

!!! warning "Removed from current NetExec"

    Kept here for historical reference only — not shipped in the documented build.

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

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
    | `LISTENER` | IP of your listener |
    | `PIPE` | Default PIPE (default: lsarpc) |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M petitpotam -o LISTENER=<value>
```

Options: `LISTENER`, `PIPE` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/petitpotam.py` (23 lines)</small>

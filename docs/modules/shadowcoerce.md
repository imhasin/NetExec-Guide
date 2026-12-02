# `shadowcoerce`

> \[REMOVED\] Module to check if the target is vulnerable to ShadowCoerce, credit to @Shutdown and @topotam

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
    | `IPSC` | Use IsPathShadowCopied (default: False). ex. IPSC=true |
    | `LISTENER` | Listener IP address (default: 127.0.0.1) |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M shadowcoerce -o IPSC=<value>
```

Options: `IPSC`, `LISTENER` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/shadowcoerce.py` (24 lines)</small>

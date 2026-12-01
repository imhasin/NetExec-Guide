# `webdav`

> Checks whether the WebClient service is running on the target

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-bug-check: Vulnerability checks |
| **Protocols** | `smb` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">vuln status</span> |

!!! tip "When to use it"

    WebClient running is a prerequisite for several WebDAV-based coercion/relay tricks.

!!! note "Opsec / footprint"

    Checks WebClient service state only.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `MSG` | Info message when the WebClient service is running. '{}' is replaced by the target. |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M webdav -o MSG=<value>
```

Options: `MSG` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/webdav.py` (52 lines)</small>

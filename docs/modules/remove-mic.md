# `remove-mic`

> Check if host vulnerable to CVE-2019-1040

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-bug-check: Vulnerability checks |
| **Protocols** | `smb` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">vuln status</span> |

!!! tip "When to use it"

    Checks CVE-2019-1040 (NTLM MIC removal relay) exposure.

!!! note "Opsec / footprint"

    RPC probe only.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `PORT` | Port to check (defaults to 445) |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M remove-mic -o PORT=<value>
```

Options: `PORT` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/remove-mic.py` (191 lines)</small>

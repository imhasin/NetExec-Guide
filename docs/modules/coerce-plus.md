# `coerce_plus`

> Module to check if the Target is vulnerable to any coerce vulns. Set LISTENER IP for coercion.

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-bug-check: Vulnerability checks |
| **Protocols** | `smb` |
| **Requires** | `valid-cred`, `listener` |
| **Produces** | <span class="nxc-badge nb-prod">vuln status</span> <span class="nxc-badge nb-prod-hot">NTLM capture</span> |

!!! warning "Extra prerequisite"

    On top of the access tier above, this needs **a listener you control (for coercion)**.

!!! tip "When to use it"

    Without LISTENER it only checks whether coercion RPC interfaces are reachable; with ALWAYS and a LISTENER it actually triggers them.

!!! danger "Opsec — loud"

    Triggers RPC calls that make the target authenticate to LISTENER; noisy on the network and generates auth events on the listener.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `LISTENER` | LISTENER for exploitation (default: 127.0.0.1) |
    | `ALWAYS` | Always continue to all exploit (default: False) |
    | `METHOD` | Exploit method (Petitpotam, DFSCoerce, ShadowCoerce, Printerbug, MSEven, All   default: All) |
    | `M` | Alias for METHOD |
    | `L` | Alias for LISTENER |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M coerce_plus -o LISTENER=<value>
```

Options: `LISTENER`, `ALWAYS`, `METHOD`, `M`, `L` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/coerce_plus.py` (1272 lines)</small>

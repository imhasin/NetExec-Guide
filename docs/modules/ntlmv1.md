# `ntlmv1`

> Detect if lmcompatibilitylevel on the target is set to lower than 3 (which means ntlmv1 is enabled)

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-bug-check: Vulnerability checks |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">vuln status</span> |

!!! tip "When to use it"

    Flags hosts with LmCompatibilityLevel < 3 (NTLMv1 enabled), a relay/crack target.

!!! note "Opsec / footprint"

    Remote registry read.

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M ntlmv1
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/ntlmv1.py` (55 lines)</small>

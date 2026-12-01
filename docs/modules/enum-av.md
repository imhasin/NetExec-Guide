# `enum_av`

> Gathers information on all endpoint protection solutions installed on the the remote host(s) via LsarLookupNames (no privilege needed)

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `smb` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> |

!!! tip "When to use it"

    Identifies installed AV/EDR products — run this before choosing a credential-dumping module to pick an opsec-safe path.

!!! success "Opsec — quiet"

    RPC LsarLookupNames call, no admin needed, low footprint.

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M enum_av
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/enum_av.py` (467 lines)</small>

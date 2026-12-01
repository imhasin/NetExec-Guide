# `smbghost`

> Module to check for the SMB dialect 3.1.1 and compression capability of the host, which is an indicator for the SMBGhost vulnerability (CVE-2020-0796).

<p class="nxc-badges"><span class="nxc-badge nb-none">No cred</span> <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have no credential yet |
| **Phase** | :material-bug-check: Vulnerability checks |
| **Protocols** | `smb` |
| **Requires** | `none` |
| **Produces** | <span class="nxc-badge nb-prod">vuln status</span> |

!!! tip "When to use it"

    Checks SMBGhost (CVE-2020-0796) exposure via SMB 3.1.1 compression support.

!!! note "Opsec / footprint"

    SMB3 dialect/compression negotiation probe only.

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M smbghost
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/smbghost.py` (59 lines)</small>

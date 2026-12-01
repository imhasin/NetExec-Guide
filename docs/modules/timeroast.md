# `timeroast`

> Timeroasting exploits Windows NTP authentication to request password hashes of any computer or trust account

<p class="nxc-badges"><span class="nxc-badge nb-none">No cred</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have no credential yet |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `none` |
| **Produces** | <span class="nxc-badge nb-prod-hot">hashes</span> |

!!! tip "When to use it"

    Harvests crackable hashes for computer/trust accounts via NTP authentication, without any AD credential.

!!! success "Opsec — quiet"

    Sends NTP requests with crafted authenticators; no credential needed, fairly quiet since it rides on NTP.

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M timeroast
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/timeroast.py` (110 lines)</small>

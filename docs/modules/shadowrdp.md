# `shadowrdp`

> Enables or disables shadow RDP

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-arrow-up-bold-box: Privilege escalation / abuse |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">config change</span> |

!!! tip "When to use it"

    Toggle RDP Shadow so another logged-on user's session can be viewed/controlled.

!!! danger "Opsec — loud"

    Enables RDP Shadowing, letting you watch/control another user's session; highly intrusive.

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M shadowrdp
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/shadowrdp.py` (84 lines)</small>

# `remote-uac`

> Enable or disable remote UAC

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-arrow-up-bold-box: Privilege escalation / abuse |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">config change</span> |

!!! tip "When to use it"

    Enable/disable remote UAC restrictions, which affects whether local admin accounts can be used remotely.

!!! note "Opsec / footprint"

    Modifies the UAC registry key remotely.

??? note "Module options (`-o KEY=value`)"

    ```text
    Enables UAC (prevent non RID500 account to get high priv token remotely)
    Disables UAC (allow non RID500 account to get high priv token remotely)

    ACTION:     "enable" or "disable" (required)
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M remote-uac
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/remote-uac.py` (65 lines)</small>

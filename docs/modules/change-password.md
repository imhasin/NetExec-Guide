# `change-password`

> Change or reset user passwords via various protocols

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-arrow-up-bold-box: Privilege escalation / abuse |
| **Protocols** | `smb` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">config change</span> |

!!! tip "When to use it"

    Change or reset a user's password through SAMR/Kerberos.

!!! note "Opsec / footprint"

    Triggers a password change event (4723/4724); may lock the account out if done wrong.

??? note "Module options (`-o KEY=value`)"

    ```text
    Required (one of):
    NEWPASS     The new password of the user.
    NEWNTHASH   The new NT hash of the user.

    Optional:
    USER        The user account if the target is not the current user.

    Examples
    --------
    If STATUS_PASSWORD_MUST_CHANGE, STATUS_PASSWORD_EXPIRED or STATUS_NOLOGON_WORKSTATION_TRUST_ACCOUNT (Change password for current user)
        netexec smb <DC_IP> -u username -p oldpass -M change-password -o NEWNTHASH='nthash'
        netexec smb <DC_IP> -u username -H oldnthash -M change-password -o NEWPASS='newpass'

    If want to change other user's password (with forcechangepassword priv or admin rights)
        netexec smb <DC_IP> -u username -p password -M change-password -o USER='target_user' NEWPASS='target_user_newpass'
        netexec smb <DC_IP> -u username -p password -M change-password -o USER='target_user' NEWNTHASH='target_user_newnthash'
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M change-password
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/change-password.py` (149 lines)</small>

# change-password

`Low-priv` · protocols: `smb` · category: Privilege Escalation

Change or reset user passwords via various protocols

- **Phase:** `privilege-escalation`
- **Requires:** valid-cred
- **Produces:** config-change

## Opsec

Triggers a password change event (4723/4724); may lock the account out if done wrong.

## Notes

Change or reset a user's password through SAMR/Kerberos.

## Module options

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

## Example

```bash
nxc smb <target> -u user -p pass -M change-password
```

Source: `nxc/modules/change-password.py` (149 lines)
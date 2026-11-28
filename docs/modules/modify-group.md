# modify-group

`Low-priv` · protocols: `smb`, `ldap` · category: Privilege Escalation

Modify the group membership of users and computers

- **Phase:** `privilege-escalation`
- **Requires:** valid-cred, group-write-rights
- **Produces:** config-change

## Opsec

Changes group membership (audit events 4728/4732/4756). REMOVE=True reverts.

## Notes

Adds or removes a user or computer from a group via SAMR (SMB) or LDAP. Needs write rights on the group.

## Module options

```text
Required (at least one of):
GROUP       Name of the group to add/remove the user to/from
USER        Username of the account to modify

Optional:
REMOVE      Set to 'True' to remove the user from the specified group instead of adding (default: False)

Examples
--------
Adding a user to a group:
    netexec smb <DC_IP> -u adminuser -p password -M modify-group -o USER='targetuser' GROUP='Domain Admins'
    netexec ldap <DC_IP> -u adminuser -p password -M modify-group -o USER='targetuser' GROUP='Enterprise Admins'

Removing a user from a group:
    netexec smb <DC_IP> -u adminuser -p password -M modify-group -o USER='targetuser' GROUP='Domain Admins' REMOVE=True
    netexec ldap <DC_IP> -u adminuser -p password -M modify-group -o USER='targetuser' GROUP='Enterprise Admins' REMOVE=True

SMB/SAMR KNOWN LIMITATIONS:
    - SAMR only supports modification of Global security groups.
      Domain Local and Universal groups require the LDAP protocol.
    - Cross-domain groups (e.g. Enterprise Admins) cannot be modified via SAMR.
      Use LDAP instead.
```

## Example

```bash
nxc smb <target> -u user -p pass -M modify-group
```

Source: `nxc/modules/modify-group.py` (168 lines)
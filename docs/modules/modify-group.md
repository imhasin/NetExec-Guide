# `modify-group`

> Modify the group membership of users and computers

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-arrow-up-bold-box: Privilege escalation / abuse |
| **Protocols** | `smb`, `ldap` |
| **Requires** | `valid-cred`, `group-write-rights` |
| **Produces** | <span class="nxc-badge nb-prod">config change</span> |

!!! warning "Extra prerequisite"

    On top of the access tier above, this needs **write rights on a group**.

!!! tip "When to use it"

    Adds or removes a user or computer from a group via SAMR (SMB) or LDAP. Needs write rights on the group.

!!! note "Opsec / footprint"

    Changes group membership (audit events 4728/4732/4756). REMOVE=True reverts.

??? note "Module options (`-o KEY=value`)"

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

## Usage

=== "smb"

    ```bash
    nxc smb <target> -u <user> -p <pass> -M modify-group
    ```

=== "ldap"

    ```bash
    nxc ldap <target> -u <user> -p <pass> -M modify-group
    ```

## See also

[`smb` protocol](../protocols/smb.md) · [`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/modify-group.py` (168 lines)</small>

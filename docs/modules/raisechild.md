# `raisechild`

> Compromise parent domain from child domain via trust abuse

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-arrow-up-bold-box: Privilege escalation / abuse |
| **Protocols** | `ldap` |
| **Requires** | `domain-admin-child` |
| **Produces** | <span class="nxc-badge nb-prod-hot">tickets</span> <span class="nxc-badge nb-prod-hot">hashes</span> |

!!! warning "Extra prerequisite"

    On top of the access tier above, this needs **admin on a child domain**.

!!! tip "When to use it"

    Child-to-parent domain compromise through trust abuse (equivalent to Impacket raiseChild). Requires admin on the child domain.

!!! note "Opsec / footprint"

    Forges tickets using the trust key, with SID history of the parent domain's Enterprise Admins.

??? note "Module options (`-o KEY=value`)"

    ```text
    Forge a Kerberos TGT using the child domain's krbtgt hash, with an extra SID targeting privileged groups in the parent domain.
    Requires an existing trust with the parent.

    USER        Target username to forge the ticket for (default: Administrator)
    USER_ID     RID used as the user ID in the PAC (default: 500)
    RID         RID used for the extra SID (default: 519 = Enterprise Admins)
    ETYPE       Encryption type for the ticket: rc4, aes128, aes256 (default: aes256)

    Examples:
    netexec ldap <ip> -u <username> -p <password> -M raisechild -o USER=DC01$
    netexec ldap <ip> -u <username> -p <password> -M raisechild -o USER_ID=1001
    netexec ldap <ip> -u <username> -p <password> -M raisechild -o RID=512
    netexec ldap <ip> -u <username> -p <password> -M raisechild -o ETYPE=aes256
    ```

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M raisechild
```

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/raisechild.py` (576 lines)</small>

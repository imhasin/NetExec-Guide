# `pre2k`

> Identify pre-created computer accounts, save the results to a file, and obtain TGTs for each

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-arrow-up-bold-box: Privilege escalation / abuse |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">tickets</span> <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! tip "When to use it"

    Finds pre-created computer accounts whose password is predictable (lowercase hostname) and requests TGTs for them.

!!! note "Opsec / footprint"

    Requests TGTs for each candidate account; generates failed/successful Kerberos auth events (4768).

??? note "Module options (`-o KEY=value`)"

    ```text
    ALL     Attempt to authenticate for every computer object in the domain (default: False)

    Examples:
    nxc ldap $IP -u $USER -p $PASSWORD -M pre2k
    nxc ldap $IP -u $USER -p $PASSWORD -M pre2k -o ALL=True
    ```

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M pre2k
```

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/pre2k.py` (149 lines)</small>

# `dump-computers`

> Dumps FQDN and OS of all computers in the domain

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> |

!!! tip "When to use it"

    Lists FQDN and operating system of all computer objects; good for building target lists.

!!! success "Opsec — quiet"

    LDAP reads.

??? note "Module options (`-o KEY=value`)"

    ```text
    TYPE        Only dump NETBIOS or FQDN instead of 'FQDN (OS Version)'
    OUTPUT      Output to file in addition to printing to console

    Examples
    --------
    netexec ldap $DC-IP -u $username -p $password -M dump-computers
    netexec ldap $DC-IP -u $username -p $password -M dump-computers -o TYPE=netbios
    netexec ldap $DC-IP -u $username -p $password -M dump-computers -o TYPE=fqdn
    netexec ldap $DC-IP -u $username -p $password -M dump-computers -o TYPE=netbios OUTPUT=<location>
    ```

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M dump-computers
```

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/dump-computers.py` (71 lines)</small>

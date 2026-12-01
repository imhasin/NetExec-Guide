# `maq`

> Retrieves the MachineAccountQuota domain-level attribute, check SeMachineAccountPrivilege (GPO/SYSVOL) and containers where computers can be created

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">domain info</span> |

!!! tip "When to use it"

    Reads ms-DS-MachineAccountQuota and related privilege settings that decide whether add-computer will work.

!!! success "Opsec — quiet"

    LDAP reads; also checks SYSVOL/GPO for SeMachineAccountPrivilege.

??? note "Module options (`-o KEY=value`)"

    ```text
    No options available
    ```

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M maq
```

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/maq.py` (181 lines)</small>

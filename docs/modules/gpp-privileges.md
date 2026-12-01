# `gpp_privileges`

> Extracts privileges assigned via GPOs and resolves SIDs via LDAP.

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `smb` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">domain info</span> |

!!! tip "When to use it"

    Extracts restricted-group/privilege GPO settings, useful for finding who was granted local admin via GPO.

!!! note "Opsec / footprint"

    Reads SYSVOL and does LDAP SID resolution.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `NO_LDAP` | If set to True, disables LDAP queries for resolving SIDs. |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M gpp_privileges -o NO_LDAP=<value>
```

Options: `NO_LDAP` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/gpp_privileges.py` (234 lines)</small>

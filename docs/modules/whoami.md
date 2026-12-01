# `whoami`

> Get details of provided user

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">domain info</span> |

!!! tip "When to use it"

    Shows details of a given user (groups, flags, attributes).

!!! success "Opsec — quiet"

    LDAP reads.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `USER` | Enumerate information about a different SamAccountName |

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M whoami -o USER=<value>
```

Options: `USER` — pass with `-o KEY=value`.

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/whoami.py` (134 lines)</small>

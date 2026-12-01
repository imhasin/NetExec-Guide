# `get-network`

> Query all DNS records with the corresponding IP from the domain.

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> |

!!! tip "When to use it"

    Dumps DNS records and IPs from AD-integrated DNS.

!!! success "Opsec — quiet"

    LDAP reads of DNS zones.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `ALL` | Get DNS and IP (default: false) |
    | `ONLY_HOSTS` | Get DNS only (no ip) (default: false) |

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M get-network -o ALL=<value>
```

Options: `ALL`, `ONLY_HOSTS` — pass with `-o KEY=value`.

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/get-network.py` (340 lines)</small>

# `sccm`

> Find a SCCM infrastructure in the Active Directory

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> |

!!! tip "When to use it"

    Locates SCCM/MECM infrastructure (site servers, management points) through the System Management container.

!!! success "Opsec — quiet"

    LDAP reads.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `BASE_DN` | The base domain name for the LDAP query |
    | `REC_RESOLVE` | Resolve members of groups recursively. Default: False |

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M sccm -o BASE_DN=<value>
```

Options: `BASE_DN`, `REC_RESOLVE` — pass with `-o KEY=value`.

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/sccm.py` (287 lines)</small>

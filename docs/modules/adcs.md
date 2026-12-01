# `adcs`

> Find PKI Enrollment Services in Active Directory and Certificate Templates Names

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">domain info</span> |

!!! tip "When to use it"

    First step of the AD CS workflow. Lists enrollment services (CAs) and template names, which feed later template review.

!!! success "Opsec — quiet"

    LDAP reads only; queries the Configuration partition.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `SERVER` | PKI Enrollment Server to enumerate templates for. Default is None, use CN name |
    | `BASE_DN` | The base domain name for the LDAP query |

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M adcs -o SERVER=<value>
```

Options: `SERVER`, `BASE_DN` — pass with `-o KEY=value`.

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/adcs.py` (132 lines)</small>

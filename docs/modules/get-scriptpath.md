# `get-scriptpath`

> Get the scriptPath attribute of all users.

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">domain info</span> |

!!! tip "When to use it"

    Lists users' scriptPath logon script attribute; scripts on writable shares are a modification target.

!!! success "Opsec — quiet"

    LDAP reads.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `FILTER` | Apply the FILTER (grep-like) (default: '') |
    | `OUTPUTFILE` | Path to a file to save the results (default: None) |

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M get-scriptpath -o FILTER=<value>
```

Options: `FILTER`, `OUTPUTFILE` — pass with `-o KEY=value`.

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/get-scriptpath.py` (66 lines)</small>

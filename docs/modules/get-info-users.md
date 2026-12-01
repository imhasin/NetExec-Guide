# `get-info-users`

> Get the info field of all users. May contain password

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! tip "When to use it"

    Dumps the info attribute of users, which sometimes holds passwords.

!!! success "Opsec — quiet"

    LDAP reads.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `FILTER` | Apply the FILTER (grep-like) (default: '') |

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M get-info-users -o FILTER=<value>
```

Options: `FILTER` — pass with `-o KEY=value`.

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/get-info-users.py` (45 lines)</small>

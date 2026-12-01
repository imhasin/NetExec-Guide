# `get-desc-users`

> Get description of the users. May contain password

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! tip "When to use it"

    Dumps user description attributes, which sometimes contain passwords. See also user-desc for a more configurable version.

!!! success "Opsec — quiet"

    LDAP reads.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `FILTER` | Apply the FILTER (grep-like) (default: '') |
    | `PASSWORDPOLICY` | Is the windows password policy enabled ? (default: False) |
    | `MINLENGTH` | Minimum password length to match, only used if PASSWORDPOLICY is True (default: 6) |

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M get-desc-users -o FILTER=<value>
```

Options: `FILTER`, `PASSWORDPOLICY`, `MINLENGTH` — pass with `-o KEY=value`.

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/get-desc-users.py` (98 lines)</small>

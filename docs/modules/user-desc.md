# `user-desc`

> Get user descriptions stored in Active Directory

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! tip "When to use it"

    Configurable description search (filters, keyword lists) for secrets left in user descriptions.

!!! success "Opsec — quiet"

    LDAP reads.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `LDAP_FILTER` | Custom LDAP search filter (fully replaces the default search) |
    | `DESC_FILTER` | An additional search filter for descriptions (supports wildcard *) |
    | `DESC_INVERT` | An additional search filter for descriptions (shows non matching) |
    | `USER_FILTER` | An additional search filter for usernames (supports wildcard *) |
    | `USER_INVERT` | An additional search filter for usernames (shows non matching) |
    | `KEYWORDS` | Use a custom set of keywords (comma separated) |
    | `ADD_KEYWORDS` | Add additional keywords to the default set (comma separated) |

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M user-desc -o LDAP_FILTER=<value>
```

Options: `LDAP_FILTER`, `DESC_FILTER`, `DESC_INVERT`, `USER_FILTER`, `USER_INVERT`, `KEYWORDS`, `ADD_KEYWORDS` — pass with `-o KEY=value`.

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/user-desc.py` (168 lines)</small>

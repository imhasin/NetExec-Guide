# `laps`

> Retrieves all LAPS passwords which the account has read permissions for.

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred`, `laps-read-rights` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! warning "Extra prerequisite"

    On top of the access tier above, this needs **read rights on LAPS attributes**.

!!! tip "When to use it"

    Reads every LAPS password the current account is allowed to read. Plain LAPS and Windows LAPS are both handled.

!!! success "Opsec — quiet"

    LDAP reads of ms-Mcs-AdmPwd / msLAPS-Password attributes.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `COMPUTER` | Computer name or wildcard ex: WIN-S10, WIN-* etc. Default: * |

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M laps -o COMPUTER=<value>
```

Options: `COMPUTER` — pass with `-o KEY=value`.

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/laps.py` (71 lines)</small>

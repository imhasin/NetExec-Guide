# `get-unixUserPassword`

> Get unixUserPassword attribute from all users in ldap

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod-hot">hashes</span> |

!!! tip "When to use it"

    Reads unixUserPassword for all users.

!!! success "Opsec — quiet"

    LDAP reads.

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M get-unixUserPassword
```

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/get-unixUserPassword.py` (46 lines)</small>

# `wdigest`

> Creates/Deletes the 'UseLogonCredential' registry key enabling WDigest cred dumping on Windows &gt;= 8.1

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-arrow-up-bold-box: Privilege escalation / abuse |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">config change</span> |

!!! tip "When to use it"

    Flip WDigest on to make future logons leave a crackable cleartext password in lsass.

!!! note "Opsec / footprint"

    Writes the UseLogonCredential registry value; next interactive logon then caches a cleartext password for lsass dumping to pick up.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `ACTION` | Create/Delete the registry key (choices: enable, disable, check) |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M wdigest -o ACTION=<value>
```

Options: `ACTION` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/wdigest.py` (131 lines)</small>

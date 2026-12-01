# `teams_localdb`

> Retrieves the cleartext ssoauthcookie from the local Microsoft Teams database

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! tip "When to use it"

    Pulls the Teams SSO auth cookie, which can be reused to access Teams/Graph as the user.

!!! note "Opsec / footprint"

    Reads the local Teams/IndexedDB SQLite database.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `KILL` | Kill all Teams processes before retrieving the Cookies database. Default: False |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M teams_localdb -o KILL=<value>
```

Options: `KILL` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/teams_localdb.py` (57 lines)</small>

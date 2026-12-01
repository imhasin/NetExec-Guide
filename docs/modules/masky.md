# `masky`

> Remotely dump domain user credentials via an ADCS and a KDC

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `admin-cred`, `adcs-template` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! warning "Extra prerequisite"

    On top of the access tier above, this needs **a usable ADCS enrollment template**.

!!! tip "When to use it"

    Gets a user's NT hash via an ADCS certificate instead of touching lsass — much quieter than lsassy/procdump.

!!! note "Opsec / footprint"

    Requests a certificate and a TGT through ADCS/KDC; appears as normal certificate enrollment + Kerberos traffic.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `CA` | Certificate Authority Name (CA_SERVER\CA_NAME) |
    | `TEMPLATE` | Template name allowing users to authenticate with (default: User) |
    | `DC_IP` | IP Address of the domain controller |
    | `AGENT_EXE` | Path to a custom executable masky agent to be deployed |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M masky -o CA=<value>
```

Options: `CA`, `TEMPLATE`, `DC_IP`, `AGENT_EXE` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/masky.py` (121 lines)</small>

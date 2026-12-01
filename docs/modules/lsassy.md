# `lsassy`

> Dump lsass and parse the result remotely with lsassy

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">hashes</span> |

!!! tip "When to use it"

    The most common lsass-dump-and-parse module; pick METHOD to dodge specific EDR signatures.

!!! danger "Opsec — loud"

    Dumps lsass memory remotely (via comsvcs/procdump/other method); likely flagged by EDR.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `METHOD` | Method to use to dump lsass.exe with lsassy |
    | `DUMP_TICKETS` | If set, will dump Kerberos tickets (Default: True) |
    | `SAVE_DIR` | Directory to save dumped tickets |
    | `SAVE_TYPE` | Type of ticket to save, either 'kirbi' or 'ccache' (Default: 'ccache') |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M lsassy -o METHOD=<value>
```

Options: `METHOD`, `DUMP_TICKETS`, `SAVE_DIR`, `SAVE_TYPE` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/lsassy.py` (241 lines)</small>

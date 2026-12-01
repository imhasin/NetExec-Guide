# `eventlog_creds`

> Extracting Credentials From Windows Logs (Event ID: 4688 and SYSMON)

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! tip "When to use it"

    Scans event IDs 4688/Sysmon process-creation for passwords passed on the command line.

!!! danger "Opsec — loud"

    Reads the Security/Sysmon event logs remotely; heavy on large logs.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `METHOD` | EventLog method (Execute or RPCCALL), default: execute |
    | `M` | Alias for METHOD |
    | `LIMIT` | Limit of the number of records to be fetched, default: unlimited |
    | `L` | Alias for LIMIT |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M eventlog_creds -o METHOD=<value>
```

Options: `METHOD`, `M`, `LIMIT`, `L` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/eventlog_creds.py` (198 lines)</small>

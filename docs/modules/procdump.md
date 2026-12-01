# `procdump`

> Get lsass dump using procdump64 and parse the result with pypykatz

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">hashes</span> |

!!! tip "When to use it"

    Classic lsass dump via Sysinternals procdump + pypykatz parsing.

!!! danger "Opsec — loud"

    Drops and runs Sysinternals procdump64.exe; file-write + process-create events, commonly signatured by EDR.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `TMP_DIR` | Path where process dump should be saved on target system (default: C:\\Windows\\Temp\\) |
    | `PROCDUMP_PATH` | Path where procdump.exe is on your system (default: /tmp/), if changed embeded version will not be used |
    | `PROCDUMP_EXE_NAME` | Name of the procdump executable (default: procdump.exe), if changed embeded version will not be used |
    | `DIR_RESULT` | Location where the dmp are stored (default: DIR_RESULT = PROCDUMP_PATH) |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M procdump -o TMP_DIR=<value>
```

Options: `TMP_DIR`, `PROCDUMP_PATH`, `PROCDUMP_EXE_NAME`, `DIR_RESULT` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/procdump.py` (158 lines)</small>

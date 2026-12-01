# `handlekatz`

> Get lsass dump using handlekatz64 and parse the result with pypykatz

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">hashes</span> <span class="nxc-badge nb-prod">files</span> |

!!! tip "When to use it"

    lsass-dump via handle duplication, avoiding a direct process-open on lsass.

!!! danger "Opsec — loud"

    Drops and runs handlekatz64.exe on disk; likely to trigger EDR/AV.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `TMP_DIR` | Path where process dump should be saved on target system (default: C:\\Windows\\Temp\\) |
    | `HANDLEKATZ_PATH` | Path where handlekatz.exe is on your system (default: /tmp/) |
    | `HANDLEKATZ_EXE_NAME` | Name of the handlekatz executable (default: handlekatz.exe) |
    | `DIR_RESULT` | Location where the dmp are stored (default: DIR_RESULT = HANDLEKATZ_PATH) |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M handlekatz -o TMP_DIR=<value>
```

Options: `TMP_DIR`, `HANDLEKATZ_PATH`, `HANDLEKATZ_EXE_NAME`, `DIR_RESULT` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/handlekatz.py` (189 lines)</small>

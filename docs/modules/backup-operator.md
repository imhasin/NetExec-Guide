# `backup_operator`

> Exploit user in backup operator group to dump NTDS @mpgn_x64

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-arrow-up-bold-box: Privilege escalation / abuse |
| **Protocols** | `smb` |
| **Requires** | `valid-cred`, `backup-operator-member` |
| **Produces** | <span class="nxc-badge nb-prod-hot">ntds</span> <span class="nxc-badge nb-prod-hot">hashes</span> |

!!! tip "When to use it"

    Abuses Backup Operators group membership to dump the SAM/NTDS without full local admin.

!!! note "Opsec / footprint"

    Uses SeBackupPrivilege to remotely dump the registry/NTDS; generates file access + remote registry events.

??? note "Module options (`-o KEY=value`)"

    ```text
    NO OPTIONS
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M backup_operator
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/backup_operator.py` (294 lines)</small>

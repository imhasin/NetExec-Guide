# backup_operator

`Low-priv` · protocols: `smb` · category: Privilege Escalation

Exploit user in backup operator group to dump NTDS @mpgn_x64

- **Phase:** `privilege-escalation`
- **Requires:** valid-cred, backup-operator-member
- **Produces:** ntds, hashes

## Opsec

Uses SeBackupPrivilege to remotely dump the registry/NTDS; generates file access + remote registry events.

## Notes

Abuses Backup Operators group membership to dump the SAM/NTDS without full local admin.

## Module options

```text
NO OPTIONS
```

## Example

```bash
nxc smb <target> -u user -p pass -M backup_operator
```

Source: `nxc/modules/backup_operator.py` (294 lines)
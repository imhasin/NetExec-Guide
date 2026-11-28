# rdcman

`Admin-tier` · protocols: `smb`, `wmi`, `winrm`, `mssql` · category: Credential Dumping

Remotely dump Remote Desktop Connection Manager (sysinternals) credentials

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** cleartext-creds

## Opsec

Reads RDCMan .rdg files from user profiles.

## Notes

Extracts Sysinternals RDCMan saved RDP credentials.

## Example

```bash
nxc smb <target> -u user -p pass -M rdcman
```

Source: `nxc/modules/rdcman.py` (44 lines)
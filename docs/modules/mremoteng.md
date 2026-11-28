# mremoteng

`Admin-tier` · protocols: `smb`, `wmi`, `winrm`, `mssql` · category: Credential Dumping

Dump mRemoteNG Passwords in AppData and in Desktop / Documents folders (digging recursively in them) 

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** cleartext-creds

## Opsec

Searches user profile folders remotely.

## Notes

Extracts and decrypts mRemoteNG saved connection passwords.

## Module options

```text
SHARE           Share parsed. Default to C$
PASSWORD        Custom password to decrypt confCons.xml files
CUSTOM_PATH     Custom path to confCons.xml file
```

## Example

```bash
nxc smb <target> -u user -p pass -M mremoteng
```

Source: `nxc/modules/mremoteng.py` (167 lines)
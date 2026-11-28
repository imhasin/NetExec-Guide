# mobaxterm

`Admin-tier` · protocols: `smb`, `wmi`, `winrm`, `mssql` · category: Credential Dumping

Remotely dump MobaXterm credentials via RemoteRegistry or NTUSER.dat export

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** cleartext-creds

## Opsec

Reads registry/NTUSER.dat remotely.

## Notes

Extracts saved MobaXterm session passwords.

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M mobaxterm
```

Source: `nxc/modules/mobaxterm.py` (34 lines)
# wam

`Admin-tier` · protocols: `smb`, `wmi`, `winrm`, `mssql` · category: Credential Dumping

Dump access token from Token Broker Cache. More info here https://blog.xpnsec.com/wam-bam/. Module by zblurx

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** cleartext-creds, tickets

## Opsec

Reads the Token Broker Cache (WAM) database.

## Notes

Extracts cached Azure AD / Entra ID tokens left by Windows Account Manager.

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M wam
```

Source: `nxc/modules/wam.py` (45 lines)
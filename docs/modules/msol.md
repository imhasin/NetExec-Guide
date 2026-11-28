# msol

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Dump MSOL cleartext password and Entra ID credentials from the localDB on the Entra ID Connect Server

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** cleartext-creds

## Opsec

Reads the ADSync localDB on the Entra Connect server; use enum_dns/entra-id first to find the right host.

## Notes

Recovers the MSOL/Entra Connect sync account's cleartext password, which usually has DCSync rights.

## Module options

```text
No module options available.
```

## Example

```bash
nxc smb <target> -u user -p pass -M msol
```

Source: `nxc/modules/msol.py` (46 lines)
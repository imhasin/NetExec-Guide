# wifi

`Admin-tier` · protocols: `smb`, `wmi`, `winrm`, `mssql` · category: Credential Dumping

Get key of all wireless interfaces

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** cleartext-creds

## Opsec

Reads saved wireless profiles via netsh/registry.

## Notes

Pulls saved Wi-Fi PSKs from a host, useful when pivoting toward physical/network access.

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M wifi
```

Source: `nxc/modules/wifi.py` (47 lines)
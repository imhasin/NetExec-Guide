# iis

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Checks for credentials in IIS Application Pool configuration files using appcmd.exe

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** cleartext-creds

## Opsec

Runs appcmd.exe remotely via exec method.

## Notes

Reads IIS application pool identity passwords from configuration.

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M iis
```

Source: `nxc/modules/iis.py` (76 lines)
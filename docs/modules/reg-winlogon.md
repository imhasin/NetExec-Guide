# reg-winlogon

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Collect autologon credential stored in the registry

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** cleartext-creds

## Opsec

Remote registry read of the Winlogon key.

## Notes

Reads DefaultUserName/DefaultPassword autologon credentials from the registry.

## Example

```bash
nxc smb <target> -u user -p pass -M reg-winlogon
```

Source: `nxc/modules/reg-winlogon.py` (47 lines)
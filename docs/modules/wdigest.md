# wdigest

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Creates/Deletes the 'UseLogonCredential' registry key enabling WDigest cred dumping on Windows >= 8.1

- **Phase:** `privilege-escalation`
- **Requires:** admin-cred
- **Produces:** config-change

## Opsec

Writes the UseLogonCredential registry value; next interactive logon then caches a cleartext password for lsass dumping to pick up.

## Notes

Flip WDigest on to make future logons leave a crackable cleartext password in lsass.

## Module options

```text
ACTION  Create/Delete the registry key (choices: enable, disable, check)
```

## Example

```bash
nxc smb <target> -u user -p pass -M wdigest
```

Source: `nxc/modules/wdigest.py` (131 lines)
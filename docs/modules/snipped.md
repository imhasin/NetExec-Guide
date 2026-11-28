# snipped

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Downloads screenshots taken by the (new) Snipping Tool.

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** files

## Opsec

Copies Snipping Tool cache files from user profiles.

## Notes

Recovers recent screenshots that may contain sensitive on-screen data.

## Module options

```text
USERS: Download only specified user(s); format: -o USERS=user1,user2,user3
```

## Example

```bash
nxc smb <target> -u user -p pass -M snipped
```

Source: `nxc/modules/snipped.py` (135 lines)
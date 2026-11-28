# powershell_history

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Extracts PowerShell history for all users and looks for sensitive commands.

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** cleartext-creds, files

## Opsec

Reads PSReadLine history files from every user profile.

## Notes

Looks for secrets typed into PowerShell by past interactive sessions.

## Example

```bash
nxc smb <target> -u user -p pass -M powershell_history
```

Source: `nxc/modules/powershell_history.py` (65 lines)
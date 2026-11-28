# gpp_password

`Low-priv` · protocols: `smb` · category: Credential Dumping

Retrieves the plaintext password and other information for accounts pushed through Group Policy Preferences.

- **Phase:** `credential-access`
- **Requires:** valid-cred
- **Produces:** cleartext-creds

## Opsec

Reads SYSVOL Groups.xml etc over SMB; no admin needed.

## Notes

The classic cPassword GPP extraction (MS14-025). Always run this against a DC early.

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M gpp_password
```

Source: `nxc/modules/gpp_password.py` (105 lines)
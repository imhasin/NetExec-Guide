# gpp_autologin

`Low-priv` · protocols: `smb` · category: Credential Dumping

Searches the domain controller for registry.xml to find autologon information and returns the username and password.

- **Phase:** `credential-access`
- **Requires:** valid-cred
- **Produces:** cleartext-creds

## Opsec

Reads SYSVOL (registry.xml) over SMB; no admin needed.

## Notes

Classic GPP autologon credential extraction from SYSVOL.

## Module options

```text
No options available.
```

## Example

```bash
nxc smb <target> -u user -p pass -M gpp_autologin
```

Source: `nxc/modules/gpp_autologin.py` (54 lines)
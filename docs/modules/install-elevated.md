# install_elevated

`Admin-tier` · protocols: `smb` · category: Enumeration

Checks for AlwaysInstallElevated

- **Phase:** `enumeration`
- **Requires:** admin-cred
- **Produces:** host-info

## Opsec

Remote registry read.

## Notes

Checks AlwaysInstallElevated, a classic local-privesc misconfiguration, remotely across many hosts at once.

## Example

```bash
nxc smb <target> -u user -p pass -M install_elevated
```

Source: `nxc/modules/install_elevated.py` (71 lines)
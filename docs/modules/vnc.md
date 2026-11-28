# vnc

`Admin-tier` · protocols: `smb`, `wmi`, `winrm` · category: Credential Dumping

Loot Passwords from VNC server and client configurations

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** cleartext-creds

## Opsec

Reads VNC server/client config files/registry remotely.

## Notes

Recovers VNC passwords (weakly obfuscated DES) from common VNC implementations.

## Module options

```text
NO_REMOTEOPS     Do not use RemoteRegistry. Will not dump RealVNC, ThighVNC and TigerVNC passwords. Default is False
```

## Example

```bash
nxc smb <target> -u user -p pass -M vnc
```

Source: `nxc/modules/vnc.py` (216 lines)
# putty

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Query the registry for users who saved ssh private keys in PuTTY. Download the private keys if found.

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** files

## Opsec

Reads registry for saved sessions, downloads private key files if present.

## Notes

Finds PuTTY-saved SSH private keys.

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M putty
```

Source: `nxc/modules/putty.py` (230 lines)
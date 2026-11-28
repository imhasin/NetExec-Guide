# webdav

`Low-priv` · protocols: `smb` · category: Enumeration

Checks whether the WebClient service is running on the target

- **Phase:** `vulnerability-check`
- **Requires:** valid-cred
- **Produces:** vuln-status

## Opsec

Checks WebClient service state only.

## Notes

WebClient running is a prerequisite for several WebDAV-based coercion/relay tricks.

## Module options

```text
MSG     Info message when the WebClient service is running. '{}' is replaced by the target.
```

## Example

```bash
nxc smb <target> -u user -p pass -M webdav
```

Source: `nxc/modules/webdav.py` (52 lines)
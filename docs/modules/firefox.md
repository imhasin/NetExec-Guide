# firefox

`Admin-tier` · protocols: `smb` · category: Credential Dumping

> **Removed from current NetExec** — kept here for historical reference only.

[REMOVED] Dump credentials from Firefox

## Module options

```text
[REMOVED] use the --dpapi flag instead of the module firefox.

COOKIES    Get also Firefox cookies
```

## Example

```bash
nxc smb <target> -u user -p pass -M firefox
```

Source: `nxc/modules/firefox.py` (73 lines)
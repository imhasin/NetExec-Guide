# shadowcoerce

`Low-priv` · protocols: `smb` · category: Enumeration

> **Removed from current NetExec** — kept here for historical reference only.

[REMOVED] Module to check if the target is vulnerable to ShadowCoerce, credit to @Shutdown and @topotam

## Module options

```text
IPSC             Use IsPathShadowCopied (default: False). ex. IPSC=true
LISTENER         Listener IP address (default: 127.0.0.1)
```

## Example

```bash
nxc smb <target> -u user -p pass -M shadowcoerce
```

Source: `nxc/modules/shadowcoerce.py` (24 lines)
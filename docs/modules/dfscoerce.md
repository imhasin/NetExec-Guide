# dfscoerce

`Low-priv` · protocols: `smb` · category: Privilege Escalation

> **Removed from current NetExec** — kept here for historical reference only.

[REMOVED] Module to check if the DC is vulnerable to DFSCoerce, credit to @filip_dragovic/@Wh04m1001 and @topotam

## Module options

```text
LISTENER    Listener Address (defaults to 127.0.0.1)
```

## Example

```bash
nxc smb <target> -u user -p pass -M dfscoerce
```

Source: `nxc/modules/dfscoerce.py` (22 lines)
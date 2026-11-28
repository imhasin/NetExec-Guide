# printerbug

`Low-priv` · protocols: `smb` · category: Enumeration

> **Removed from current NetExec** — kept here for historical reference only.

[REMOVED] Module to check if the Target is vulnerable to PrinterBug. Set LISTENER IP for coercion.

## Module options

```text
LISTENER    Listener Address (defaults to 127.0.0.1)
```

## Example

```bash
nxc smb <target> -u user -p pass -M printerbug
```

Source: `nxc/modules/printerbug.py` (22 lines)
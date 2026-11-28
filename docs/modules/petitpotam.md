# petitpotam

`Low-priv` · protocols: `smb` · category: Enumeration

> **Removed from current NetExec** — kept here for historical reference only.

[REMOVED] Module to check if the DC is vulnerable to PetitPotam, credit to @topotam

## Module options

```text
LISTENER            IP of your listener
PIPE                Default PIPE (default: lsarpc)
```

## Example

```bash
nxc smb <target> -u user -p pass -M petitpotam
```

Source: `nxc/modules/petitpotam.py` (23 lines)
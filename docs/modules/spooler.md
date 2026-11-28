# spooler

`Low-priv` · protocols: `smb`, `wmi` · category: Enumeration

Detect if print spooler is enabled or not

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** host-info

## Opsec

RPC probe to the spooler service.

## Notes

Flags whether the Print Spooler is running, a prerequisite for several coercion attacks (PrinterBug).

## Module options

```text
PORT    Port to check (defaults to 135)
```

## Example

```bash
nxc smb <target> -u user -p pass -M spooler
```

Source: `nxc/modules/spooler.py` (109 lines)
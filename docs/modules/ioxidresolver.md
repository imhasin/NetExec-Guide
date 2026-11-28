# ioxidresolver

`Low-priv` · protocols: `smb`, `wmi` · category: Enumeration

This module helps you to identify hosts that have additional active interfaces

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** host-info

## Opsec

DCOM/RPC OXID resolver query; low footprint.

## Notes

Finds additional network interfaces of a host via the DCOM OXID resolver, useful for multi-homed pivot discovery.

## Module options

```text
DIFFERENT show only ip address if different from target ip (Default: False)
```

## Example

```bash
nxc smb <target> -u user -p pass -M ioxidresolver
```

Source: `nxc/modules/ioxidresolver.py` (50 lines)
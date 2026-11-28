# zerologon

`Low-priv` · protocols: `smb`, `wmi` · category: Enumeration

Module to check if the DC is vulnerable to Zerologon aka CVE-2020-1472

- **Phase:** `vulnerability-check`
- **Requires:** none
- **Produces:** vuln-status

## Opsec

Sends a bounded number of Netlogon auth attempts; the default check is non-destructive, but exploitation (not in this module) resets the DC machine account password and can break the domain if misused.

## Notes

Checks CVE-2020-1472 exposure. Treat exploitation as a one-way, high-impact action.

## Example

```bash
nxc smb <target> -u user -p pass -M zerologon
```

Source: `nxc/modules/zerologon.py` (111 lines)
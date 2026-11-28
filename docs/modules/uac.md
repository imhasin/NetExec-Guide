# uac

`Admin-tier` · protocols: `smb` · category: Enumeration

Checks UAC status

- **Phase:** `enumeration`
- **Requires:** admin-cred
- **Produces:** host-info

## Opsec

Remote registry read.

## Notes

Reports the UAC configuration of a host.

## Example

```bash
nxc smb <target> -u user -p pass -M uac
```

Source: `nxc/modules/uac.py` (40 lines)
# sccm-recon6

`Low-priv` · protocols: `smb` · category: Enumeration

Check if target is a Distribution point or Primary Site Server through winreg (RECON-6)

- **Phase:** `enumeration`
- **Requires:** admin-cred
- **Produces:** host-info

## Opsec

Remote registry read.

## Notes

Identifies SCCM Distribution Points / Primary Site Servers via registry (SCCM RECON-6 technique).

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M sccm-recon6
```

Source: `nxc/modules/sccm-recon6.py` (126 lines)
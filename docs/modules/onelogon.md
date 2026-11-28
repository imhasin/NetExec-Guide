# onelogon

`Admin-tier` · protocols: `smb` · category: Enumeration

Scan GPOs and registry for machine accounts vulnerable to Onelogon

- **Phase:** `enumeration`
- **Requires:** admin-cred
- **Produces:** host-info

## Opsec

Scans GPOs and registry.

## Notes

Finds machine accounts vulnerable to the OneLogon GPO misconfiguration.

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M onelogon
```

Source: `nxc/modules/onelogon.py` (85 lines)
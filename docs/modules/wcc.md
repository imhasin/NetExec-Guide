# wcc

`Admin-tier` · protocols: `smb` · category: Enumeration

Check various security configuration items on Windows machines

- **Phase:** `enumeration`
- **Requires:** admin-cred
- **Produces:** host-info, files

## Opsec

Multiple registry/config reads bundled into one report.

## Notes

Batches a set of common Windows hardening checks (similar to a mini security baseline) in one pass.

## Module options

```text
OUTPUT_FORMAT   Format for report (Default: 'json')
OUTPUT          Path for report
QUIET           Do not print results to stdout (Default: False)
```

## Example

```bash
nxc smb <target> -u user -p pass -M wcc
```

Source: `nxc/modules/wcc.py` (749 lines)
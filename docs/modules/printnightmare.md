# printnightmare

`Low-priv` · protocols: `smb` · category: Enumeration

Check if host vulnerable to printnightmare

- **Phase:** `vulnerability-check`
- **Requires:** valid-cred
- **Produces:** vuln-status

## Opsec

RPC probe to the spooler service; no exploitation by this module.

## Notes

Checks PrintNightmare (CVE-2021-1675/34527) exposure.

## Module options

```text
PORT    Port to check (defaults to 445)
```

## Example

```bash
nxc smb <target> -u user -p pass -M printnightmare
```

Source: `nxc/modules/printnightmare.py` (265 lines)
# ntlmv1

`Admin-tier` · protocols: `smb` · category: Enumeration

Detect if lmcompatibilitylevel on the target is set to lower than 3 (which means ntlmv1 is enabled)

- **Phase:** `vulnerability-check`
- **Requires:** admin-cred
- **Produces:** vuln-status

## Opsec

Remote registry read.

## Notes

Flags hosts with LmCompatibilityLevel < 3 (NTLMv1 enabled), a relay/crack target.

## Example

```bash
nxc smb <target> -u user -p pass -M ntlmv1
```

Source: `nxc/modules/ntlmv1.py` (55 lines)
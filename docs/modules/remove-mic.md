# remove-mic

`Low-priv` · protocols: `smb` · category: Enumeration

Check if host vulnerable to CVE-2019-1040

- **Phase:** `vulnerability-check`
- **Requires:** valid-cred
- **Produces:** vuln-status

## Opsec

RPC probe only.

## Notes

Checks CVE-2019-1040 (NTLM MIC removal relay) exposure.

## Module options

```text
PORT    Port to check (defaults to 445)
```

## Example

```bash
nxc smb <target> -u user -p pass -M remove-mic
```

Source: `nxc/modules/remove-mic.py` (191 lines)
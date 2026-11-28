# coerce_plus

`Low-priv` · protocols: `smb` · category: Privilege Escalation

Module to check if the Target is vulnerable to any coerce vulns. Set LISTENER IP for coercion.

- **Phase:** `vulnerability-check`
- **Requires:** valid-cred, listener
- **Produces:** vuln-status, ntlm-auth-capture

## Opsec

Triggers RPC calls that make the target authenticate to LISTENER; noisy on the network and generates auth events on the listener.

## Notes

Without LISTENER it only checks whether coercion RPC interfaces are reachable; with ALWAYS and a LISTENER it actually triggers them.

## Module options

```text
LISTENER       LISTENER for exploitation (default: 127.0.0.1)
ALWAYS         Always continue to all exploit (default: False)
METHOD         Exploit method (Petitpotam, DFSCoerce, ShadowCoerce, Printerbug, MSEven, All   default: All)
M              Alias for METHOD
L              Alias for LISTENER
```

## Example

```bash
nxc smb <target> -u user -p pass -M coerce_plus
```

Source: `nxc/modules/coerce_plus.py` (1272 lines)
# ntlmsign

`Low-priv` · protocols: `smb`, `ldap` · category: Enumeration

Actively probes NTLM signing enforcement (KB5135557 / ServerRequireNtlmSign)

- **Phase:** `vulnerability-check`
- **Requires:** valid-cred
- **Produces:** vuln-status

## Opsec

Sends probe authentications to the target.

## Notes

Tests whether NTLM signing is actually enforced on the target (KB5135557 / ServerRequireNtlmSign), beyond what SMB negotiation reports.

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M ntlmsign
```

Source: `nxc/modules/ntlmsign.py` (182 lines)
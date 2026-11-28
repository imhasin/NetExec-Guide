# enum_cve

`Low-priv` · protocols: `smb` · category: Enumeration

Enumerate common (useful) CVEs by querying the registry for the OS version and UBR.

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** host-info

## Opsec

Remote registry reads only.

## Notes

Flags common exploitable CVEs from OS version/UBR; good first-touch triage module.

## Module options

```text
Be aware that these checks solely rely on the OS version and UBR reported in the registry,
and do not check for the actual presence of the vulnerable components or mitigations.
Test the attack yourself to verify the host is actually vulnerable.

Currently supported CVEs:
- CVE-2025-33073 (NTLM Reflection)
- CVE-2025-58726 (Ghost SPN)
- CVE-2025-54918 (NTLM MIC Bypass)
- CVE-2025-53779 (BadSuccessor)
- CVE-2024-49019 (EKUwu / ESC15)
- CVE-2026-54121 (Certighost)
- CVE-2026-27912 (ResetNightmare)
- CVE-2026-102217 (PetitPotam WebDAV coercion)
- CVE-2026-118737 (Unsigned NTLM over HTTP)
- KB5126646 (LDAP Signing Bypass, no CVE assigned)

CVE             Filter for a specific CVE/KB identifier from the list above (default: All)
EXPLOITATION    Also provide sources for exploitation details (default: False)
```

## Example

```bash
nxc smb <target> -u user -p pass -M enum_cve
```

Source: `nxc/modules/enum_cve.py` (283 lines)
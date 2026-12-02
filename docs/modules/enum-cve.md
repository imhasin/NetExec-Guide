# `enum_cve`

> Enumerate common (useful) CVEs by querying the registry for the OS version and UBR.

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `smb` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> |

!!! tip "When to use it"

    Flags common exploitable CVEs from OS version/UBR; good first-touch triage module.

!!! note "Opsec / footprint"

    Remote registry reads only.

??? note "Module options (`-o KEY=value`)"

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

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M enum_cve
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/enum_cve.py` (283 lines)</small>

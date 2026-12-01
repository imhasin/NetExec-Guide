# `ntlmsign`

> Actively probes NTLM signing enforcement (KB5135557 / ServerRequireNtlmSign)

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-bug-check: Vulnerability checks |
| **Protocols** | `smb`, `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">vuln status</span> |

!!! tip "When to use it"

    Tests whether NTLM signing is actually enforced on the target (KB5135557 / ServerRequireNtlmSign), beyond what SMB negotiation reports.

!!! note "Opsec / footprint"

    Sends probe authentications to the target.

??? note "Module options (`-o KEY=value`)"

    ```text
    No options available
    ```

## Usage

=== "smb"

    ```bash
    nxc smb <target> -u <user> -p <pass> -M ntlmsign
    ```

=== "ldap"

    ```bash
    nxc ldap <target> -u <user> -p <pass> -M ntlmsign
    ```

## See also

[`smb` protocol](../protocols/smb.md) · [`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/ntlmsign.py` (182 lines)</small>

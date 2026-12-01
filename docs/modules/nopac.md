# `nopac`

> Check if the DC is vulnerable to CVE-2021-42278 and CVE-2021-42287 to impersonate DA from standard domain user

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-bug-check: Vulnerability checks |
| **Protocols** | `smb` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">vuln status</span> |

!!! tip "When to use it"

    Checks for the sAMAccountName spoofing issue (CVE-2021-42278/42287, noPac).

!!! danger "Opsec — loud"

    Low-noise check; does not exploit by default.

??? note "Module options (`-o KEY=value`)"

    ```text
    No options available
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M nopac
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/nopac.py` (55 lines)</small>

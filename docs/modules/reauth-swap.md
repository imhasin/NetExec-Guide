# `reauth_swap`

> Check if the server allows a cross-user re-auth swap on an SMB session (used to defeat enforced signing); needs a 2nd account

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-bug-check: Vulnerability checks |
| **Protocols** | `smb` |
| **Requires** | `valid-cred`, `second-account` |
| **Produces** | <span class="nxc-badge nb-prod">vuln status</span> |

!!! warning "Extra prerequisite"

    On top of the access tier above, this needs **a second account to test with**.

!!! tip "When to use it"

    Checks whether SMB signing enforcement can be bypassed by swapping the authenticated user mid-session.

!!! note "Opsec / footprint"

    Performs a second authentication over the same SMB session; needs a secondary account to test with.

??? note "Module options (`-o KEY=value`)"

    ```text
    PROBE_USER      second account, must differ from the login account (required)
    PROBE_PASS      second account password
    PROBE_NTHASH    second account NT hash (instead of PROBE_PASS)

    The second account is probed over NTLM; its privileges do not matter.

    Lockout warning: every target triggers one real NTLM logon as PROBE_USER
    (in the login account's domain). A correct password never increments
    badPwdCount, whether the host is patched (ACCESS_DENIED) or not (SUCCESS).
    A wrong PROBE_PASS/PROBE_NTHASH, or a PROBE_USER that does not exist in that
    domain, returns LOGON_FAILURE and raises badPwdCount once per host.
    Validate PROBE_USER on a single host before running wide.
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M reauth_swap
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/reauth_swap.py` (144 lines)</small>

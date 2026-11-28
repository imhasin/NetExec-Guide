# reauth_swap

`Low-priv` · protocols: `smb` · category: Enumeration

Check if the server allows a cross-user re-auth swap on an SMB session (used to defeat enforced signing); needs a 2nd account

- **Phase:** `vulnerability-check`
- **Requires:** valid-cred, second-account
- **Produces:** vuln-status

## Opsec

Performs a second authentication over the same SMB session; needs a secondary account to test with.

## Notes

Checks whether SMB signing enforcement can be bypassed by swapping the authenticated user mid-session.

## Module options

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

## Example

```bash
nxc smb <target> -u user -p pass -M reauth_swap
```

Source: `nxc/modules/reauth_swap.py` (144 lines)
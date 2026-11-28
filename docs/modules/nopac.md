# nopac

`Low-priv` · protocols: `smb` · category: Enumeration

Check if the DC is vulnerable to CVE-2021-42278 and CVE-2021-42287 to impersonate DA from standard domain user

- **Phase:** `vulnerability-check`
- **Requires:** valid-cred
- **Produces:** vuln-status

## Opsec

Low-noise check; does not exploit by default.

## Notes

Checks for the sAMAccountName spoofing issue (CVE-2021-42278/42287, noPac).

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M nopac
```

Source: `nxc/modules/nopac.py` (55 lines)
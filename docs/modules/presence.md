# presence

`Admin-tier` · protocols: `smb` · category: Enumeration

Traces Domain and Enterprise Admin presence in the target over SMB

- **Phase:** `enumeration`
- **Requires:** admin-cred
- **Produces:** host-info

## Opsec

SMB session enumeration across the target.

## Notes

Finds where Domain/Enterprise Admins have sessions, useful for hunting a path to a DA session to dump.

## Module options

```text
ALTUSER     Alternative domain user to enumerate admin groups with
ALTPASS     Password for ALTUSER
ALTDOMAIN   Domain FQDN of the alternative credentials
ALTDC       DC IP

When alternative credentials are supplied, Domain and Enterprise Admins are enumerated over SAMR against the DC using those credentials, rather than the local administrator session (which cannot enumerate these groups).
```

## Example

```bash
nxc smb <target> -u user -p pass -M presence
```

Source: `nxc/modules/presence.py` (276 lines)
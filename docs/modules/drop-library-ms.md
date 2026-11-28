# drop-library-ms

`Low-priv` · protocols: `smb` · category: Privilege Escalation

Creates and uploads an arbitrary .library-ms on writable shares, leveraging CVE-2025-24054 for looting NTLMv2 hash

- **Phase:** `privilege-escalation`
- **Requires:** share-write
- **Produces:** ntlm-auth-capture

## Opsec

Writes a file to every writable share; exploits CVE-2025-24054; triggers when a user opens/browses the share.

## Notes

Leaves a .library-ms file whose icon points to your listener, capturing NTLMv2 when a victim interacts with the share.

## Module options

```text
SERVER      Attacker machine
NAME        File name
IGNORE      Specific shares to ignore (comma separated, default: C$,ADMIN$,NETLOGON,SYSVOL)
CLEANUP     Cleaning option (True or False)
```

## Example

```bash
nxc smb <target> -u user -p pass -M drop-library-ms
```

Source: `nxc/modules/drop-library-ms.py` (91 lines)
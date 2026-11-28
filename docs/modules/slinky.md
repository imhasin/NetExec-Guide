# slinky

`Low-priv` · protocols: `smb` · category: Privilege Escalation

Creates windows shortcuts with the icon attribute containing a URI to the specified  server (default SMB) in all shares with write permissions

- **Phase:** `credential-access`
- **Requires:** share-write
- **Produces:** ntlm-auth-capture

## Opsec

Writes a .lnk file with a malicious icon URI to every writable share; triggers when Explorer renders the icon (just browsing the share is enough), capturing NTLMv2 against SERVER.

## Notes

Lighter-weight sibling of drop-sc/drop-library-ms/scuffy for coercing NTLM auth via share icon rendering. Not in the official wiki — found by reading nxc/modules/slinky.py directly.

## Module options

```text
SERVER        IP of the listening server (running Responder, etc)
NAME          LNK file name written to the share(s)
ICO_URI       Override full ICO path (e.g. http://192.168.1.2/evil.ico or \\\\192.168.1.2\\testing_path\\icon.ico)
SHARES        Specific shares to write to (comma separated, e.g. SHARES=share1,share2,share3)
IGNORE        Specific shares to ignore (comma separated, default: C$,ADMIN$,NETLOGON,SYSVOL)
CLEANUP       Cleanup (choices: True or False)
```

## Example

```bash
nxc smb <target> -u user -p pass -M slinky
```

Source: `nxc/modules/slinky.py` (99 lines)
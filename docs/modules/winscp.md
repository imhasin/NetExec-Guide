# winscp

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Looks for WinSCP.ini files in the registry and default locations and tries to extract credentials.

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** cleartext-creds

## Opsec

Reads WinSCP.ini from registry/disk.

## Notes

Decodes WinSCP saved site passwords.

## Module options

```text
PATH        Specify the Path if you already found a WinSCP.ini file. (Example: PATH="C:\\Users\\USERNAME\\Documents\\WinSCP_Passwords\\WinSCP.ini")

REQUIRES ADMIN PRIVILEGES:
As Default the script looks into the registry and searches for WinSCP.ini files in
    \"C:\\Users\\{USERNAME}\\Documents\\WinSCP.ini\" and in
    \"C:\\Users\\{USERNAME}\\AppData\\Roaming\\WinSCP.ini\",
    for every user found on the System.
```

## Example

```bash
nxc smb <target> -u user -p pass -M winscp
```

Source: `nxc/modules/winscp.py` (386 lines)
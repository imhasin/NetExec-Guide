# `winscp`

> Looks for WinSCP.ini files in the registry and default locations and tries to extract credentials.

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! tip "When to use it"

    Decodes WinSCP saved site passwords.

!!! note "Opsec / footprint"

    Reads WinSCP.ini from registry/disk.

??? note "Module options (`-o KEY=value`)"

    ```text
    PATH        Specify the Path if you already found a WinSCP.ini file. (Example: PATH="C:\\Users\\USERNAME\\Documents\\WinSCP_Passwords\\WinSCP.ini")

    REQUIRES ADMIN PRIVILEGES:
    As Default the script looks into the registry and searches for WinSCP.ini files in
        \"C:\\Users\\{USERNAME}\\Documents\\WinSCP.ini\" and in
        \"C:\\Users\\{USERNAME}\\AppData\\Roaming\\WinSCP.ini\",
        for every user found on the System.
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M winscp
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/winscp.py` (386 lines)</small>

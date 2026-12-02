# `presence`

> Traces Domain and Enterprise Admin presence in the target over SMB

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> |

!!! tip "When to use it"

    Finds where Domain/Enterprise Admins have sessions, useful for hunting a path to a DA session to dump.

!!! note "Opsec / footprint"

    SMB session enumeration across the target.

??? note "Module options (`-o KEY=value`)"

    ```text
    ALTUSER     Alternative domain user to enumerate admin groups with
    ALTPASS     Password for ALTUSER
    ALTDOMAIN   Domain FQDN of the alternative credentials
    ALTDC       DC IP

    When alternative credentials are supplied, Domain and Enterprise Admins are enumerated over SAMR against the DC using those credentials, rather than the local administrator session (which cannot enumerate these groups).
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M presence
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/presence.py` (276 lines)</small>

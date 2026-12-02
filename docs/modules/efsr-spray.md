# `efsr_spray`

> \[REMOVED\] Tries to activate the EFSR service by creating a file with the encryption attribute on some available share.

!!! warning "Removed from current NetExec"

    Kept here for historical reference only — not shipped in the documented build.

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Protocols** | `smb` |
| **Requires** | `none` |
| **Produces** | <span class="nxc-badge nb-prod">—</span> |

!!! note "Opsec / footprint"

    _not documented_

??? note "Module options (`-o KEY=value`)"

    ```text
    FILE_NAME      Name of the file which will be tried to create and afterwards delete
    SHARE_NAME     If set, ONLY this share will be used
    EXCLUDED_SHARES List of share names which will not be used, separated by comma
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M efsr_spray
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/efsr_spray.py` (20 lines)</small>

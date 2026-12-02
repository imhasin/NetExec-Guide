# `pi`

> Run command as logged on users via Process Injection

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-execution">Execution</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-flash: Execution / shells |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">shell</span> |

!!! tip "When to use it"

    Runs a command as a specific logged-on user via process injection — alternative to impersonate for targeting one PID.

!!! danger "Opsec — loud"

    Injects into a target process by PID; EDR process-injection detections may trigger.

??? note "Module options (`-o KEY=value`)"

    ```text
    PID       // Process ID for Target User, PID=pid
    EXEC      // Command to exec, EXEC='command'  Single quote is better to use

    This module reads the executed command output under the name C:\windows\temp\output.txt and deletes it. In case of a possible error, it may need to be deleted manually.
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M pi
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/pi.py` (89 lines)</small>

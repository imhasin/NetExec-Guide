# pi

`Admin-tier` · protocols: `smb` · category: Privilege Escalation

Run command as logged on users via Process Injection

- **Phase:** `execution`
- **Requires:** admin-cred
- **Produces:** shell

## Opsec

Injects into a target process by PID; EDR process-injection detections may trigger.

## Notes

Runs a command as a specific logged-on user via process injection — alternative to impersonate for targeting one PID.

## Module options

```text
PID       // Process ID for Target User, PID=pid
EXEC      // Command to exec, EXEC='command'  Single quote is better to use

This module reads the executed command output under the name C:\windows\temp\output.txt and deletes it. In case of a possible error, it may need to be deleted manually.
```

## Example

```bash
nxc smb <target> -u user -p pass -M pi
```

Source: `nxc/modules/pi.py` (89 lines)
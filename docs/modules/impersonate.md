# impersonate

`Admin-tier` · protocols: `smb` · category: Privilege Escalation

List and impersonate tokens to run command as locally logged on users

- **Phase:** `privilege-escalation`
- **Requires:** admin-cred
- **Produces:** shell

## Opsec

Token manipulation and process injection on the target; heavily monitored behavior by EDR.

## Notes

Lists logged-on users' tokens and lets you run a command as one of them.

## Module options

```text
TOKEN     // Token id to usurp
EXEC      // Command to exec
IMP_EXE   // Path to the Impersonate binary on your local computer
```

## Example

```bash
nxc smb <target> -u user -p pass -M impersonate
```

Source: `nxc/modules/impersonate.py` (110 lines)
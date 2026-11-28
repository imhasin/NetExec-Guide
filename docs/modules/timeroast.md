# timeroast

`Low-priv` · protocols: `smb` · category: Privilege Escalation

Timeroasting exploits Windows NTP authentication to request password hashes of any computer or trust account

- **Phase:** `credential-access`
- **Requires:** none
- **Produces:** hashes

## Opsec

Sends NTP requests with crafted authenticators; no credential needed, fairly quiet since it rides on NTP.

## Notes

Harvests crackable hashes for computer/trust accounts via NTP authentication, without any AD credential.

## Example

```bash
nxc smb <target> -u user -p pass -M timeroast
```

Source: `nxc/modules/timeroast.py` (110 lines)
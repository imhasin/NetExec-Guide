# get-network

`Low-priv` · protocols: `ldap` · category: Enumeration

Query all DNS records with the corresponding IP from the domain.

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** host-info

## Opsec

LDAP reads of DNS zones.

## Notes

Dumps DNS records and IPs from AD-integrated DNS.

## Module options

```text
ALL           Get DNS and IP (default: false)
ONLY_HOSTS    Get DNS only (no ip) (default: false)
```

## Example

```bash
nxc ldap <target> -u user -p pass -M get-network
```

Source: `nxc/modules/get-network.py` (340 lines)
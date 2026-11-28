# enum_dns

`Admin-tier` · protocols: `smb`, `wmi` · category: Enumeration

Uses WMI to dump DNS from an AD DNS Server

- **Phase:** `enumeration`
- **Requires:** admin-cred
- **Produces:** host-info

## Opsec

WMI query against the DNS server role.

## Notes

Dumps DNS records via WMI on an AD-integrated DNS server; needs admin.

## Module options

```text
DOMAIN  Domain to enumerate DNS for. Defaults to all zones.
```

## Example

```bash
nxc smb <target> -u user -p pass -M enum_dns
```

Source: `nxc/modules/enum_dns.py` (69 lines)
# enum_interfaces

`Admin-tier` · protocols: `smb` · category: Enumeration

Retrieve the list of network interfaces info (Name, IP Address, Subnet Mask, Default Gateway) from remote Windows registry (formerly --interfaces)

- **Phase:** `enumeration`
- **Requires:** admin-cred
- **Produces:** host-info

## Opsec

Remote registry reads.

## Notes

Lists network interfaces/IP configuration, useful for pivot planning.

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M enum_interfaces
```

Source: `nxc/modules/enum_interfaces.py` (95 lines)
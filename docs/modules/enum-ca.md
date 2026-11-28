# enum_ca

`Low-priv` · protocols: `smb` · category: Enumeration

Anonymously uses RPC endpoints to hunt for ADCS CAs

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** host-info

## Opsec

Anonymous RPC endpoint probing.

## Notes

Finds ADCS Certificate Authorities over SMB/RPC rather than LDAP; complements adcs.

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M enum_ca
```

Source: `nxc/modules/enum_ca.py` (125 lines)
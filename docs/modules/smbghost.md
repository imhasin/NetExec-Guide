# smbghost

`Low-priv` · protocols: `smb` · category: Enumeration

Module to check for the SMB dialect 3.1.1 and compression capability of the host, which is an indicator for the SMBGhost vulnerability (CVE-2020-0796).

- **Phase:** `vulnerability-check`
- **Requires:** none
- **Produces:** vuln-status

## Opsec

SMB3 dialect/compression negotiation probe only.

## Notes

Checks SMBGhost (CVE-2020-0796) exposure via SMB 3.1.1 compression support.

## Example

```bash
nxc smb <target> -u user -p pass -M smbghost
```

Source: `nxc/modules/smbghost.py` (59 lines)
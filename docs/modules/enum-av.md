# enum_av

`Low-priv` · protocols: `smb` · category: Enumeration

Gathers information on all endpoint protection solutions installed on the the remote host(s) via LsarLookupNames (no privilege needed)

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** host-info

## Opsec

RPC LsarLookupNames call, no admin needed, low footprint.

## Notes

Identifies installed AV/EDR products — run this before choosing a credential-dumping module to pick an opsec-safe path.

## Example

```bash
nxc smb <target> -u user -p pass -M enum_av
```

Source: `nxc/modules/enum_av.py` (467 lines)
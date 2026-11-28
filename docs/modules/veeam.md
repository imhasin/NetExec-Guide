# veeam

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Extracts credentials from local Veeam SQL Database

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** cleartext-creds

## Opsec

Queries the local Veeam SQL database via exec method.

## Notes

Veeam backup server credentials are frequently domain admin — high-value target when present.

## Module options

```text
No options available
```

## Example

```bash
nxc smb <target> -u user -p pass -M veeam
```

Source: `nxc/modules/veeam.py` (190 lines)
# dpapi_hash

`Admin-tier` · protocols: `smb`, `wmi`, `winrm`, `mssql` · category: Credential Dumping

Remotely dump Dpapi hash based on masterkeys

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** hashes

## Opsec

Reads masterkey files remotely; admin share access required.

## Notes

Extracts DPAPI masterkey hashes for offline cracking (feeds secretsdump-style DPAPI decryption).

## Module options

```text
OUTPUTFILE       Output file to write hashes
```

## Example

```bash
nxc smb <target> -u user -p pass -M dpapi_hash
```

Source: `nxc/modules/dpapi_hash.py` (38 lines)
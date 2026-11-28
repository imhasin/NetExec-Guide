# hash_spider

`Admin-tier` · protocols: `smb` · category: Privilege Escalation

Dump lsass recursively from a given hash using BH to find local admins

- **Phase:** `privilege-escalation`
- **Requires:** admin-cred, bloodhound-data
- **Produces:** hashes

## Opsec

Recursively re-dumps lsass across hosts; very noisy, many admin logons.

## Notes

Chains lsass dumping across a BloodHound-derived local-admin graph to spread laterally from one hash.

## Module options

```text
METHOD              Method to use to dump lsass.exe with lsassy
RESET_DUMPED        Allows re-dumping of hosts. (Default: False)
RESET               Reset DB. (Default: False)
```

## Example

```bash
nxc smb <target> -u user -p pass -M hash_spider
```

Source: `nxc/modules/hash_spider.py` (319 lines)
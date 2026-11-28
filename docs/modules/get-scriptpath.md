# get-scriptpath

`Low-priv` · protocols: `ldap` · category: Enumeration

Get the scriptPath attribute of all users.

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** domain-info

## Opsec

LDAP reads.

## Notes

Lists users' scriptPath logon script attribute; scripts on writable shares are a modification target.

## Module options

```text
FILTER        Apply the FILTER (grep-like) (default: '')
OUTPUTFILE    Path to a file to save the results (default: None)
```

## Example

```bash
nxc ldap <target> -u user -p pass -M get-scriptpath
```

Source: `nxc/modules/get-scriptpath.py` (66 lines)
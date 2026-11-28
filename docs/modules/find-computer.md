# find-computer

`Low-priv` · protocols: `ldap` · category: Enumeration

Finds computers in the domain via the provided text

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** host-info

## Opsec

LDAP reads.

## Notes

Searches computer objects by text.

## Module options

```text
TEXT    Search TEXT in the operating system or name of the computer.

Examples:
nxc ldap $DC-IP -u Username -p Password -M find-computer -o TEXT="server"
nxc ldap $DC-IP -u Username -p Password -M find-computer -o TEXT="SQL"
```

## Example

```bash
nxc ldap <target> -u user -p pass -M find-computer
```

Source: `nxc/modules/find-computer.py` (80 lines)
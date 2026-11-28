# dump-computers

`Low-priv` · protocols: `ldap` · category: Enumeration

Dumps FQDN and OS of all computers in the domain

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** host-info

## Opsec

LDAP reads.

## Notes

Lists FQDN and operating system of all computer objects; good for building target lists.

## Module options

```text
TYPE        Only dump NETBIOS or FQDN instead of 'FQDN (OS Version)'
OUTPUT      Output to file in addition to printing to console

Examples
--------
netexec ldap $DC-IP -u $username -p $password -M dump-computers
netexec ldap $DC-IP -u $username -p $password -M dump-computers -o TYPE=netbios
netexec ldap $DC-IP -u $username -p $password -M dump-computers -o TYPE=fqdn
netexec ldap $DC-IP -u $username -p $password -M dump-computers -o TYPE=netbios OUTPUT=<location>
```

## Example

```bash
nxc ldap <target> -u user -p pass -M dump-computers
```

Source: `nxc/modules/dump-computers.py` (71 lines)
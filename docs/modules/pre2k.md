# pre2k

`Low-priv` · protocols: `ldap` · category: Privilege Escalation

Identify pre-created computer accounts, save the results to a file, and obtain TGTs for each

- **Phase:** `privilege-escalation`
- **Requires:** valid-cred
- **Produces:** tickets, cleartext-creds

## Opsec

Requests TGTs for each candidate account; generates failed/successful Kerberos auth events (4768).

## Notes

Finds pre-created computer accounts whose password is predictable (lowercase hostname) and requests TGTs for them.

## Module options

```text
ALL     Attempt to authenticate for every computer object in the domain (default: False)

Examples:
nxc ldap $IP -u $USER -p $PASSWORD -M pre2k
nxc ldap $IP -u $USER -p $PASSWORD -M pre2k -o ALL=True
```

## Example

```bash
nxc ldap <target> -u user -p pass -M pre2k
```

Source: `nxc/modules/pre2k.py` (149 lines)
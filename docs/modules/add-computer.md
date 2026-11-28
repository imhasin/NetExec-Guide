# add-computer

`Low-priv` · protocols: `smb`, `ldap` · category: Privilege Escalation

Adds or deletes a domain computer via SAMR (SMB) or LDAP

- **Phase:** `privilege-escalation`
- **Requires:** valid-cred, machine-account-quota
- **Produces:** config-change, cleartext-creds

## Opsec

Creates a computer object (audit event 4741). Deleting it afterwards is possible with DELETE=True.

## Notes

Creates a machine account you control, a building block for RBCD and relay-based chains. Check MAQ first with the maq module.

## Module options

```text
add-computer: Adds, deletes, or changes the password of a domain computer account.
Uses SAMR when invoked with nxc smb.

NAME        Computer name (required). Trailing '$' is added automatically.
PASSWORD    Computer password (required for add/changepw).
DELETE      Set to delete the computer account.
CHANGEPW    Set to change an existing computer's password.

Usage (same syntax for ldap):
    nxc smb  $DC-IP -u Username -p Password -M add-computer -o NAME="BADPC" PASSWORD="Password1"
    nxc smb  $DC-IP -u Username -p Password -M add-computer -o NAME="BADPC" DELETE=True
    nxc smb  $DC-IP -u Username -p Password -M add-computer -o NAME="BADPC" PASSWORD="Password2" CHANGEPW=True
```

## Example

```bash
nxc smb <target> -u user -p pass -M add-computer
```

Source: `nxc/modules/add-computer.py` (275 lines)
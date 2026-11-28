# daclread

`Low-priv` · protocols: `ldap` · category: Enumeration

Read and backup the Discretionary Access Control List of objects. Be careful, this module cannot read the DACLS recursively, see more explanation in the options.

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** domain-info, files

## Opsec

LDAP reads of nTSecurityDescriptor.

## Notes

Reads and can back up the DACL of an AD object. Useful for spotting ACL-based paths (GenericAll, WriteDacl, etc.) on a specific target or principal.

## Module options

```text
Be careful, this module cannot read the DACLS recursively.
For example, if an object has particular rights because it belongs to a group, the module will not be able to see it directly, you have to check the group rights manually.

TARGET          The objects that we want to read or backup the DACLs, specified by its SamAccountName
TARGET_DN       The object that we want to read or backup the DACL, specified by its DN (useful to target the domain itself)
PRINCIPAL       The trustee that we want to filter on
ACTION          The action to realise on the DACL (read, backup)
ACE_TYPE        The type of ACE to read (Allowed or Denied)
RIGHTS          An interesting right to filter on ('FullControl', 'ResetPassword', 'WriteMembers', 'DCSync')
RIGHTS_GUID     A right GUID that specify a particular rights to filter on

Based on the work of @_nwodtuhs and @BlWasp_.
```

## Example

```bash
nxc ldap <target> -u user -p pass -M daclread
```

Source: `nxc/modules/daclread.py` (520 lines)
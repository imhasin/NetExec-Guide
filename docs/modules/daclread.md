# `daclread`

> Read and backup the Discretionary Access Control List of objects. Be careful, this module cannot read the DACLS recursively, see more explanation in the options.

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">domain info</span> <span class="nxc-badge nb-prod">files</span> |

!!! tip "When to use it"

    Reads and can back up the DACL of an AD object. Useful for spotting ACL-based paths (GenericAll, WriteDacl, etc.) on a specific target or principal.

!!! success "Opsec — quiet"

    LDAP reads of nTSecurityDescriptor.

??? note "Module options (`-o KEY=value`)"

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

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M daclread
```

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/daclread.py` (520 lines)</small>

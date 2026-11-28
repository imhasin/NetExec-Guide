# maq

`Low-priv` · protocols: `ldap` · category: Enumeration

Retrieves the MachineAccountQuota domain-level attribute, check SeMachineAccountPrivilege (GPO/SYSVOL) and containers where computers can be created

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** domain-info

## Opsec

LDAP reads; also checks SYSVOL/GPO for SeMachineAccountPrivilege.

## Notes

Reads ms-DS-MachineAccountQuota and related privilege settings that decide whether add-computer will work.

## Module options

```text
No options available
```

## Example

```bash
nxc ldap <target> -u user -p pass -M maq
```

Source: `nxc/modules/maq.py` (181 lines)
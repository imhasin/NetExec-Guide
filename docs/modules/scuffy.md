# scuffy

`Low-priv` · protocols: `smb` · category: Privilege Escalation

Creates and dumps an arbitrary .scf file with the icon property containing a UNC path to the declared SMB server against all writeable shares

- **Phase:** `privilege-escalation`
- **Requires:** share-write
- **Produces:** ntlm-auth-capture

## Opsec

Writes a .scf file to each writable share; triggers on folder browsing in old Explorer versions.

## Notes

Legacy .scf icon-coercion module, same family as slinky/drop-sc.

## Module options

```text
SERVER      IP of the SMB server
NAME        SCF file name
CLEANUP     Cleanup (choices: True or False)
```

## Example

```bash
nxc smb <target> -u user -p pass -M scuffy
```

Source: `nxc/modules/scuffy.py` (76 lines)
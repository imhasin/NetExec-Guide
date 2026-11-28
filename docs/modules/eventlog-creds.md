# eventlog_creds

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Extracting Credentials From Windows Logs (Event ID: 4688 and SYSMON)

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** cleartext-creds

## Opsec

Reads the Security/Sysmon event logs remotely; heavy on large logs.

## Notes

Scans event IDs 4688/Sysmon process-creation for passwords passed on the command line.

## Module options

```text
METHOD         EventLog method (Execute or RPCCALL), default: execute
M              Alias for METHOD
LIMIT          Limit of the number of records to be fetched, default: unlimited
L              Alias for LIMIT
```

## Example

```bash
nxc smb <target> -u user -p pass -M eventlog_creds
```

Source: `nxc/modules/eventlog_creds.py` (198 lines)
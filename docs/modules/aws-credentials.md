# aws-credentials

`Low-priv` · protocols: `ssh`, `smb`, `winrm` · category: Credential Dumping

Search for aws credentials files.

- **Phase:** `credential-access`
- **Requires:** valid-cred
- **Produces:** cleartext-creds, files

## Opsec

Reads files via SMB/SSH/WinRM; no admin needed.

## Notes

Searches default AWS CLI/SDK credential file locations on Linux and Windows.

## Module options

```text
SEARCH_PATH_LINUX       Linux location where to search for aws credentials related files
                        Default: "'/home/' '/tmp/'"

SEARCH_PATH_WIN         Windows locations where to search for aws credentials related files
                        Default: "'C:\\Users\\', 'C:\\ProgramData\\AWSCLI\\', 'C:\\Temp\\'"
```

## Example

```bash
nxc ssh <target> -u user -p pass -M aws-credentials
```

Source: `nxc/modules/aws-credentials.py` (50 lines)
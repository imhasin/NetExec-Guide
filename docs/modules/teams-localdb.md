# teams_localdb

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Retrieves the cleartext ssoauthcookie from the local Microsoft Teams database

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** cleartext-creds

## Opsec

Reads the local Teams/IndexedDB SQLite database.

## Notes

Pulls the Teams SSO auth cookie, which can be reused to access Teams/Graph as the user.

## Module options

```text
KILL         Kill all Teams processes before retrieving the Cookies database. Default: False
```

## Example

```bash
nxc smb <target> -u user -p pass -M teams_localdb
```

Source: `nxc/modules/teams_localdb.py` (57 lines)
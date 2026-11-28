# keepass_trigger

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Set up a malicious KeePass trigger to export the database in cleartext.

- **Phase:** `credential-access`
- **Requires:** admin-cred, keepass-running
- **Produces:** cleartext-creds

## Opsec

Writes a malicious trigger into KeePass config and waits for it to fire or forces a restart; intrusive and detectable.

## Notes

Exports the KeePass DB in cleartext by planting an export trigger.

## Module options

```text
ACTION (mandatory)      Performs one of the following actions, specified by the user:
                          ADD           insert a new malicious trigger into KEEPASS_CONFIG_PATH's specified file
                          CHECK         check if a malicious trigger is currently set in KEEPASS_CONFIG_PATH's
                                        specified file
                          RESTART       restart KeePass using a Windows service (used to force trigger reload),
                                        if multiple KeePass process are running, rely on USER option
                          POLL          search for EXPORT_NAME file in EXPORT_PATH folder
                                        (until found, or manually exited by the user)
                          CLEAN         remove malicious trigger from KEEPASS_CONFIG_PATH as well as database
                                        export files from EXPORT_PATH
                          ALL           performs ADD, CHECK, RESTART, POLL, CLEAN actions one after the other

KEEPASS_CONFIG_PATH     Path of the remote KeePass configuration file where to add a malicious trigger
                        (used by ADD, CHECK and CLEAN actions)
USER                    Targeted user running KeePass, used to restart the appropriate process
                        (used by RESTART action)

EXPORT_NAME             Name of the database export file, default: export.xml
EXPORT_PATH             Path where to export the KeePass database in cleartext
                        default: C:\\Users\\Public, %APPDATA% works well too for user permissions

PSH_EXEC_METHOD         Powershell execution method, may avoid detections depending on the AV/EDR in use
                        (while no 'malicious' command is executed):
                          ENCODE        run scripts through encoded oneliners
                          PS1           run scripts through a file dropped in C:\\Windows\\Temp (default)

Not all variables used by the module are available as options (ex: trigger name, temp folder path, etc.),
but they can still be easily edited in the module __init__ code if needed
```

## Example

```bash
nxc smb <target> -u user -p pass -M keepass_trigger
```

Source: `nxc/modules/keepass_trigger.py` (409 lines)
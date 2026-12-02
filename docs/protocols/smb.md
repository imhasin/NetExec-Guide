# SMB protocol

!!! abstract "Role in an engagement"

    Primary pivot/exec/loot protocol once you have any credential or hash.

<div class="grid cards" markdown>

-   __[`enum_av`](../modules/enum-av.md)__

    Gathers information on all endpoint protection solutions installed on the the remote…

-   __[`gpp_password`](../modules/gpp-password.md)__

    Retrieves the plaintext password and other information for accounts pushed through Group…

-   __[`spider_plus`](../modules/spider-plus.md)__

    List files recursively and save a JSON share-file metadata to the 'OUTPUT_FOLDER'. See…

</div>

!!! tip "Notes"

    Supports -x/-X command exec, --sam/--lsa/--ntds dumping, file ops, and the largest module set (88 modules). If NTLM auth fails with STATUS_ACCOUNT_RESTRICTED against creds you're sure are correct, retry with -k (Kerberos) over the FQDN; if -k itself then fails with KRB_AP_ERR_SKEW, sync your clock to the DC first (sudo ntpdate -u <DC_IP>).

## Modules on this protocol

88 module(s). Click a column header to sort.

| Module | Tier | Phase | Produces | Description |
|---|---|---|---|---|
| [`test_connection`](../modules/test-connection.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-discovery">Discovery</span> | <span class="nxc-badge nb-prod">host info</span> | Pings a host |
| [`coerce_plus`](../modules/coerce-plus.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> | <span class="nxc-badge nb-prod">vuln status</span> <span class="nxc-badge nb-prod-hot">NTLM capture</span> | Module to check if the Target is vulnerable to any coerce vulns. Set LISTENER… |
| [`ms17-010`](../modules/ms17-010.md) | <span class="nxc-badge nb-none">No cred</span> | <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> | <span class="nxc-badge nb-prod">vuln status</span> | MS17-010 - EternalBlue - NOT TESTED OUTSIDE LAB ENVIRONMENT |
| [`nopac`](../modules/nopac.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> | <span class="nxc-badge nb-prod">vuln status</span> | Check if the DC is vulnerable to CVE-2021-42278 and CVE-2021-42287 to… |
| [`ntlmsign`](../modules/ntlmsign.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> | <span class="nxc-badge nb-prod">vuln status</span> | Actively probes NTLM signing enforcement (KB5135557 / ServerRequireNtlmSign) |
| [`ntlmv1`](../modules/ntlmv1.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> | <span class="nxc-badge nb-prod">vuln status</span> | Detect if lmcompatibilitylevel on the target is set to lower than 3 (which… |
| [`printnightmare`](../modules/printnightmare.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> | <span class="nxc-badge nb-prod">vuln status</span> | Check if host vulnerable to printnightmare |
| [`reauth_swap`](../modules/reauth-swap.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> | <span class="nxc-badge nb-prod">vuln status</span> | Check if the server allows a cross-user re-auth swap on an SMB session (used to… |
| [`remove-mic`](../modules/remove-mic.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> | <span class="nxc-badge nb-prod">vuln status</span> | Check if host vulnerable to CVE-2019-1040 |
| [`smbghost`](../modules/smbghost.md) | <span class="nxc-badge nb-none">No cred</span> | <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> | <span class="nxc-badge nb-prod">vuln status</span> | Module to check for the SMB dialect 3.1.1 and compression capability of the… |
| [`webdav`](../modules/webdav.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> | <span class="nxc-badge nb-prod">vuln status</span> | Checks whether the WebClient service is running on the target |
| [`zerologon`](../modules/zerologon.md) | <span class="nxc-badge nb-none">No cred</span> | <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> | <span class="nxc-badge nb-prod">vuln status</span> | Module to check if the DC is vulnerable to Zerologon aka CVE-2020-1472 |
| [`bitlocker`](../modules/bitlocker.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Enumerating BitLocker Status on target(s) If it is enabled or disabled. |
| [`enum_av`](../modules/enum-av.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Gathers information on all endpoint protection solutions installed on the the… |
| [`enum_ca`](../modules/enum-ca.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Anonymously uses RPC endpoints to hunt for ADCS CAs |
| [`enum_cve`](../modules/enum-cve.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Enumerate common (useful) CVEs by querying the registry for the OS version and… |
| [`enum_dns`](../modules/enum-dns.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Uses WMI to dump DNS from an AD DNS Server |
| [`enum_interfaces`](../modules/enum-interfaces.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Retrieve the list of network interfaces info (Name, IP Address, Subnet Mask,… |
| [`get_netconnections`](../modules/get-netconnections.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Uses WMI to query network connections. |
| [`gpp_privileges`](../modules/gpp-privileges.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">domain info</span> | Extracts privileges assigned via GPOs and resolves SIDs via LDAP. |
| [`hyperv-host`](../modules/hyperv-host.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Performs a registry query on the VM to lookup its HyperV Host |
| [`install_elevated`](../modules/install-elevated.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Checks for AlwaysInstallElevated |
| [`ioxidresolver`](../modules/ioxidresolver.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | This module helps you to identify hosts that have additional active interfaces |
| [`keepass_discover`](../modules/keepass-discover.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> <span class="nxc-badge nb-prod">files</span> | Search for KeePass-related files and process. |
| [`lockscreendoors`](../modules/lockscreendoors.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Detect Windows lock screen backdoors by checking FileDescriptions of… |
| [`onelogon`](../modules/onelogon.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Scan GPOs and registry for machine accounts vulnerable to Onelogon |
| [`presence`](../modules/presence.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Traces Domain and Enterprise Admin presence in the target over SMB |
| [`reg-query`](../modules/reg-query.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Performs a registry query on the machine |
| [`runasppl`](../modules/runasppl.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Check if the registry value RunAsPPL is set or not |
| [`sccm-recon6`](../modules/sccm-recon6.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Check if target is a Distribution point or Primary Site Server through winreg… |
| [`spider_plus`](../modules/spider-plus.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">files</span> | List files recursively and save a JSON share-file metadata to the… |
| [`spooler`](../modules/spooler.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Detect if print spooler is enabled or not |
| [`uac`](../modules/uac.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Checks UAC status |
| [`wcc`](../modules/wcc.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> <span class="nxc-badge nb-prod">files</span> | Check various security configuration items on Windows machines |
| [`aws-credentials`](../modules/aws-credentials.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod">files</span> | Search for aws credentials files. |
| [`dpapi_hash`](../modules/dpapi-hash.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">hashes</span> | Remotely dump Dpapi hash based on masterkeys |
| [`eventlog_creds`](../modules/eventlog-creds.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Extracting Credentials From Windows Logs (Event ID: 4688 and SYSMON) |
| [`gpp_autologin`](../modules/gpp-autologin.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Searches the domain controller for registry.xml to find autologon information… |
| [`gpp_password`](../modules/gpp-password.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Retrieves the plaintext password and other information for accounts pushed… |
| [`handlekatz`](../modules/handlekatz.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">hashes</span> <span class="nxc-badge nb-prod">files</span> | Get lsass dump using handlekatz64 and parse the result with pypykatz |
| [`iis`](../modules/iis.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Checks for credentials in IIS Application Pool configuration files using… |
| [`keepass_trigger`](../modules/keepass-trigger.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Set up a malicious KeePass trigger to export the database in cleartext. |
| [`lsassy`](../modules/lsassy.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">hashes</span> | Dump lsass and parse the result remotely with lsassy |
| [`masky`](../modules/masky.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Remotely dump domain user credentials via an ADCS and a KDC |
| [`mobaxterm`](../modules/mobaxterm.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Remotely dump MobaXterm credentials via RemoteRegistry or NTUSER.dat export |
| [`mremoteng`](../modules/mremoteng.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Dump mRemoteNG Passwords in AppData and in Desktop / Documents folders (digging… |
| [`msol`](../modules/msol.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Dump MSOL cleartext password and Entra ID credentials from the localDB on the… |
| [`nanodump`](../modules/nanodump.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">hashes</span> | Get lsass dump using nanodump and parse the result with pypykatz |
| [`notepad`](../modules/notepad.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod">files</span> | Extracts content from Windows Notepad tab state binary files. |
| [`notepad++`](../modules/notepad-plus-plus.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod">files</span> | Extracts notepad++ unsaved files. |
| [`ntds-dump-raw`](../modules/ntds-dump-raw.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">ntds</span> | Extracting the ntds.dit, SAM, and SYSTEM files from DC by accessing the raw… |
| [`ntdsutil`](../modules/ntdsutil.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">ntds</span> | Dump NTDS with ntdsutil |
| [`powershell_history`](../modules/powershell-history.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod">files</span> | Extracts PowerShell history for all users and looks for sensitive commands. |
| [`procdump`](../modules/procdump.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">hashes</span> | Get lsass dump using procdump64 and parse the result with pypykatz |
| [`putty`](../modules/putty.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod">files</span> | Query the registry for users who saved ssh private keys in PuTTY. Download the… |
| [`rclone`](../modules/rclone.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Searches for rclone.conf and deobscures credentials |
| [`rdcman`](../modules/rdcman.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Remotely dump Remote Desktop Connection Manager (sysinternals) credentials |
| [`recent_files`](../modules/recent-files.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod">files</span> | Extracts recently modified files |
| [`recyclebin`](../modules/recyclebin.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod">files</span> | Lists and exports users' recycle bins |
| [`reg-winlogon`](../modules/reg-winlogon.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Collect autologon credential stored in the registry |
| [`security-questions`](../modules/security-questions.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Gets security questions and answers for users on computer |
| [`slinky`](../modules/slinky.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">NTLM capture</span> | Creates windows shortcuts with the icon attribute containing a URI to the… |
| [`snipped`](../modules/snipped.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod">files</span> | Downloads screenshots taken by the (new) Snipping Tool. |
| [`teams_localdb`](../modules/teams-localdb.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Retrieves the cleartext ssoauthcookie from the local Microsoft Teams database |
| [`timeroast`](../modules/timeroast.md) | <span class="nxc-badge nb-none">No cred</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">hashes</span> | Timeroasting exploits Windows NTP authentication to request password hashes of… |
| [`veeam`](../modules/veeam.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Extracts credentials from local Veeam SQL Database |
| [`vnc`](../modules/vnc.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Loot Passwords from VNC server and client configurations |
| [`wam`](../modules/wam.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod-hot">tickets</span> | Dump access token from Token Broker Cache. More info here… |
| [`wifi`](../modules/wifi.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Get key of all wireless interfaces |
| [`winscp`](../modules/winscp.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Looks for WinSCP.ini files in the registry and default locations and tries to… |
| [`add-computer`](../modules/add-computer.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod">config change</span> <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Adds or deletes a domain computer via SAMR (SMB) or LDAP |
| [`backup_operator`](../modules/backup-operator.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod-hot">ntds</span> <span class="nxc-badge nb-prod-hot">hashes</span> | Exploit user in backup operator group to dump NTDS @mpgn_x64 |
| [`change-password`](../modules/change-password.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod">config change</span> | Change or reset user passwords via various protocols |
| [`drop-library-ms`](../modules/drop-library-ms.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod-hot">NTLM capture</span> | Creates and uploads an arbitrary .library-ms on writable shares, leveraging… |
| [`drop-sc`](../modules/drop-sc.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod-hot">NTLM capture</span> | Drop a searchConnector-ms file on each writable share |
| [`hash_spider`](../modules/hash-spider.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod-hot">hashes</span> | Dump lsass recursively from a given hash using BH to find local admins |
| [`impersonate`](../modules/impersonate.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod-hot">shell</span> | List and impersonate tokens to run command as locally logged on users |
| [`modify-group`](../modules/modify-group.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod">config change</span> | Modify the group membership of users and computers |
| [`rdp`](../modules/rdp.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod">config change</span> | Enables/Disables RDP |
| [`remote-uac`](../modules/remote-uac.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod">config change</span> | Enable or disable remote UAC |
| [`scuffy`](../modules/scuffy.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod-hot">NTLM capture</span> | Creates and dumps an arbitrary .scf file with the icon property containing a… |
| [`shadowrdp`](../modules/shadowrdp.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod">config change</span> | Enables or disables shadow RDP |
| [`wdigest`](../modules/wdigest.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod">config change</span> | Creates/Deletes the 'UseLogonCredential' registry key enabling WDigest cred… |
| [`empire_exec`](../modules/empire-exec.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-execution">Execution</span> | <span class="nxc-badge nb-prod-hot">shell</span> | Uses Empire's RESTful API to generate a launcher for the specified listener and… |
| [`met_inject`](../modules/met-inject.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-execution">Execution</span> | <span class="nxc-badge nb-prod-hot">shell</span> | Downloads the Meterpreter stager and injects it into memory |
| [`pi`](../modules/pi.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-execution">Execution</span> | <span class="nxc-badge nb-prod-hot">shell</span> | Run command as logged on users via Process Injection |
| [`schtask_as`](../modules/schtask-as.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-execution">Execution</span> | <span class="nxc-badge nb-prod-hot">shell</span> | Remotely execute a scheduled task as a logged on user |
| [`web_delivery`](../modules/web-delivery.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-execution">Execution</span> | <span class="nxc-badge nb-prod-hot">shell</span> | Kicks off a Metasploit Payload using the exploit/multi/script/web_delivery… |

## Command-line options

Common groups are shown inline; the rest are collapsed — expand as needed.

### Authentication

| Flag | Help | Default / choices |
|---|---|---|
| `-u`, `--username` | username(s) or file(s) containing usernames |  |
| `-p`, `--password` | password(s) or file(s) containing passwords |  |
| `-id` | database credential ID(s) to use for authentication |  |
| `--ignore-pw-decoding` | Ignore non UTF-8 characters when decoding the password file |  |
| `--no-bruteforce` | No spray when using file for username and password (user1 =&gt; password1, user2 =&gt; password2) |  |
| `--continue-on-success` | continues authentication attempts even after successes |  |
| `--gfail-limit` | max number of global failed login attempts |  |
| `--ufail-limit` | max number of failed login attempts per username |  |
| `--fail-limit` | max number of failed login attempts per host |  |

??? info "Certificate Authentication"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--pfx-cert` | Use certificate authentication from pfx file .pfx |  |
    | `--pfx-base64` | Use certificate authentication from pfx file encoded in base64 |  |
    | `--pfx-pass` | Password of the pfx certificate |  |
    | `--pem-cert` | Use certificate authentication from PEM file |  |
    | `--pem-key` | Private key for the PEM format |  |

### Command Execution

| Flag | Help | Default / choices |
|---|---|---|
| `--exec-method` | method to execute the command. Ignored if in MSSQL mode | choices: atexec, mmcexec, smbexec, wmiexec; default: `wmiexec` |
| `--dcom-timeout` | DCOM connection timeout | default: `5` |
| `--get-output-tries` | Number of times atexec/smbexec/mmcexec tries to get results | default: `10` |
| `--codec` | Set encoding used (codec) from the target's output. If errors are detected, run chcp.com at the target &amp; map the result with https://docs.python.org/3/library/codecs.html#standard-encodings and then execute again with --codec and the corresponding codec | default: `utf-8` |
| `--no-output` | do not retrieve command output |  |
| `-x` | execute the specified CMD command |  |
| `-X` | execute the specified PowerShell command |  |

??? info "Credential Gathering"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--sam` | dump SAM hashes from target systems | choices: regdump, secdump |
    | `--lsa` | dump LSA secrets from target systems | choices: regdump, secdump |
    | `--ntds` | dump the NTDS.dit from target DCs using the specifed method | choices: drsuapi, vss |
    | `--history` | Also retrieve password history (NTDS.dit or SAM) |  |
    | `--kerberos-keys` | Also dump Kerberos AES and DES keys from target DC (NTDS.dit) |  |
    | `--enabled` | Only dump enabled targets from DC (NTDS.dit) |  |
    | `--user` | Dump selected user from DC (NTDS.dit) |  |
    | `--trust-keys` | Dump Trusted Domain Object (TDO) secrets and derive inter-realm Kerberos/RC4 keys (NTDS.dit) | default: `True` |
    | `--just-trust-keys` | Like --trust-keys but dump ONLY the trust keys, skipping every account secret (NTDS.dit) |  |
    | `--dpapi` | dump DPAPI secrets from target systems, can dump cookies if you add 'cookies', will not dump SYSTEM dpapi if you add nosystem | choices: cookies, nosystem |
    | `--sccm` | dump SCCM secrets from target systems |  |
    | `--mkfile` | DPAPI option. File with masterkeys in form of {GUID}:SHA1 |  |
    | `--pvk` | DPAPI option. File with domain backupkey |  |
    | `--list-snapshots` | Lists the VSS snapshots (default: %(const)s) |  |
    | `--klist` | Enumerate Kerberos sessions on the target |  |
    | `--klist-dump` | Dump TGTs as ccache files: no value dumps all, or give session number(s) from --klist, e.g. --klist-dump 1 3 |  |

??? info "DNS"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `-6` | Enable force IPv6 |  |
    | `--dns-server` | Specify DNS server (default: Use hosts file &amp; System DNS) |  |
    | `--dns-tcp` | Use TCP instead of UDP for DNS queries |  |
    | `--dns-timeout` | DNS query timeout in seconds | default: `3` |

??? info "File Operations"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--put-file` | Put a local file into remote target, ex: whoami.txt \\Windows\\Temp\\whoami.txt |  |
    | `--get-file` | Get a remote file, ex: \\Windows\\Temp\\whoami.txt whoami.txt |  |
    | `--get-folder` | Get a remote directory, ex: \\Windows\\Temp\\testing testing |  |
    | `--recursive`, `--no-recursive` | Recursively get a folder | default: `True` |
    | `--ignore-empty-folders` | Ignore empty folders when downloading |  |
    | `--append-host` | append the host to the get-file filename |  |

??? info "Generic Options"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--version` | Display nxc version |  |
    | `-t`, `--threads` | set how many concurrent threads to use | default: `256` |
    | `--timeout` | \[DEPRECATED\] no longer used, replaced by per-protocol timeouts (--smb-timeout, --ldap-timeout, --dcom-timeout) |  |
    | `--jitter` | sets a random delay between each authentication |  |
    | `--exclude-hosts` | Exclude one or more hosts, IPs, CIDRs or hostnames from the scan |  |
    | `--skip-self` | Exclude the local machine from the scan |  |

??? info "Kerberos Authentication"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `-k`, `--kerberos` | Use Kerberos authentication |  |
    | `--use-kcache` | Use Kerberos authentication from ccache file (KRB5CCNAME) |  |
    | `--aesKey` | AES key to use for Kerberos Authentication (128 or 256 bits) |  |
    | `--kdcHost` | FQDN of the domain controller. If omitted it will use the domain part (FQDN) specified in the target parameter |  |

??? info "Mapping/Enumeration"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--shares` | Enumerate shares and access, filter on specified argument (read ; write ; read,write) |  |
    | `--exclude-shares` | List of shares to exclude from enumeration (e.g., C$ Admin$ IPC$) |  |
    | `--dir` | List the content of a path (default path: '%(const)s') |  |
    | `--interfaces` | Enumerate network interfaces |  |
    | `--file-write-check` | Use file creation to check WRITE access on shares (default: ACL-based check, no disk writes) |  |
    | `--filter-shares` | Filter share by access, option 'READ' 'WRITE' or 'READ,WRITE' |  |
    | `--disks` | Enumerate disks |  |
    | `--users` | Enumerate domain users, if a user is specified than only its information is queried. |  |
    | `--users-export` | Enumerate domain users and export them to the specified file |  |
    | `--groups` | Enumerate domain groups, if a group is specified than its members are Enumerated |  |
    | `--local-groups` | Enumerate local groups, if a group is specified then its members are Enumerated |  |
    | `--computers` | Enumerate computer users |  |
    | `--pass-pol` | dump password policy |  |
    | `--rid-brute` | Enumerate users by bruteforcing RIDs |  |
    | `--smb-sessions` | Enumerate active smb sessions |  |
    | `--reg-sessions` | Enumerate users sessions using the Remote Registry. If a username is given, filter for it. If a file is given, filter for listed usernames. If no value is given, list all. |  |
    | `--loggedon-users` | Enumerate logged on users, if a user is specified than a regex filter is applied. |  |
    | `--loggedon-users-filter` | only search for specific user, works with regex |  |
    | `--qwinsta` | Enumerate user sessions. If a username is given, filter for it; if a file is given, filter for listed usernames. If no value is given, list all. |  |
    | `--tasklist` | Enumerate running processes and filter for the specified one if specified |  |
    | `--taskkill` | Kills a specific PID or a proces name's PID's |  |

### Modules

| Flag | Help | Default / choices |
|---|---|---|
| `-M`, `--module` | module to use | 137 choices, see the [module index](../modules/index.md) |
| `-o` | module options |  |
| `-L`, `--list-modules` | list available modules |  |
| `--options` | display module options |  |

??? info "Output Options"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--no-progress` | do not displaying progress bar during scan |  |
    | `--log` | export result into a custom file |  |
    | `--verbose` | enable verbose output |  |
    | `--debug` | enable debug level information |  |

??? info "Powershell Script Obfuscation"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--obfs` | Obfuscate PowerShell scripts |  |
    | `--amsi-bypass` | File with a custom AMSI bypass |  |
    | `--clear-obfscripts` | Clear all cached obfuscated PowerShell scripts |  |
    | `--force-ps32` | force PowerShell commands to run in a 32-bit process (may not apply to modules) |  |
    | `--no-encode` | Do not encode the PowerShell command ran on target |  |

??? info "Spidering Shares"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--spider` | share to spider |  |
    | `--spider-folder` | folder to spider | default: `.` |
    | `--content` | enable file content searching |  |
    | `--exclude-dirs` | directories to exclude from spidering | default: `` |
    | `--depth` | max spider recursion depth |  |
    | `--only-files` | only spider files |  |
    | `--silent` | Do not print found files/directories |  |
    | `--pattern` | pattern(s) to search for in folders, filenames and file content |  |
    | `--regex` | regex(s) to search for in folders, filenames and file content |  |

??? info "WMI Queries"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--wmi-query` | Issues the specified WMI query |  |
    | `--wmi-namespace` | WMI Namespace (default: %(default)s) | default: `root\cimv2` |

??? info "options"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `-h`, `--help` | show this help message and exit |  |
    | `-H`, `--hash` | NTLM hash(es) or file(s) containing NTLM hashes |  |
    | `--delegate` | Impersonate user with S4U2Self + S4U2Proxy |  |
    | `--spn` | SPN to use for the Service Ticket. With --delegate it's the SPN used for S4U2Proxy (defaults to cifs/&lt;target&gt;). |  |
    | `--generate-st` | Store a Service Ticket in the specified file. Use with --delegate to save the S4U ST, or without --delegate (together with --spn) to request a regular ST for the given SPN |  |
    | `--self` | Only do S4U2Self, no S4U2Proxy (use with delegate) |  |
    | `--u2u` | Use User-to-User (U2U) authentication with S4U2Self |  |
    | `--unpac` | UnPAC the hash: recover the NT hash from the PAC of the PKINIT TGT (requires a certificate) |  |
    | `-d`, `--domain` | domain to authenticate to |  |
    | `--local-auth` | authenticate locally to each target |  |
    | `--port` | SMB port | default: `445` |
    | `--share` | specify a share | default: `C$` |
    | `--smb-server-port` | specify a server port for SMB | default: `445` |
    | `--no-smbv1` | Force to disable SMBv1 in connection |  |
    | `--no-admin-check` | Avoid checking admin which queries the Service Control Manager |  |
    | `--gen-relay-list` | outputs all hosts that don't require SMB signing to the specified file |  |
    | `--smb-timeout` | SMB connection timeout | default: `2` |
    | `--laps` | LAPS authentication |  |
    | `--generate-hosts-file` | Generate a hosts file like from a range of IP |  |
    | `--generate-krb5-file` | Generate a krb5 file like from a range of IP |  |
    | `--generate-tgt` | Generate a tgt ticket |  |

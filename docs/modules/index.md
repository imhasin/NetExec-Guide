# All modules

126 active modules, grouped by kill-chain phase. Jump to the [full sortable table](#full-index) to look one up by name.

??? abstract "Badge legend"

    **Access tier** — what you must already hold:

    - <span class="nxc-badge nb-none">No cred</span> no credential needed (pre-auth)
    - <span class="nxc-badge nb-cred">Any cred</span> any valid account, non-admin
    - <span class="nxc-badge nb-admin">Admin</span> admin-level access (local admin / DC admin / SQL sysadmin / Backup Operator)

    **Phase** — where it sits in the kill chain: <span class="nxc-badge nb-ph-discovery">Discovery</span> <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-ph-execution">Execution</span>

    **Produces** — red pills are high-value loot (<span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod-hot">hashes</span> <span class="nxc-badge nb-prod-hot">shell</span>) vs informational (<span class="nxc-badge nb-prod">host info</span> <span class="nxc-badge nb-prod">domain info</span>).

## By phase

### :material-radar: Discovery (no credential yet)

| Module | Tier | Protocols | Produces | Description |
|---|---|---|---|---|
| [`test_connection`](test-connection.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `mssql` | <span class="nxc-badge nb-prod">host info</span> | Pings a host |

### :material-bug-check: Vulnerability checks

| Module | Tier | Protocols | Produces | Description |
|---|---|---|---|---|
| [`badsuccessor`](badsuccessor.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">vuln status</span> | Check if vulnerable to bad successor attack (DMSA) |
| [`coerce_plus`](coerce-plus.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod">vuln status</span> <span class="nxc-badge nb-prod-hot">NTLM capture</span> | Module to check if the Target is vulnerable to any coerce vulns. Set… |
| [`ms17-010`](ms17-010.md) | <span class="nxc-badge nb-none">No cred</span> | `smb` | <span class="nxc-badge nb-prod">vuln status</span> | MS17-010 - EternalBlue - NOT TESTED OUTSIDE LAB ENVIRONMENT |
| [`mssql_cbt`](mssql-cbt.md) | <span class="nxc-badge nb-none">No cred</span> | `mssql` | <span class="nxc-badge nb-prod">vuln status</span> | Checks whether Channel Binding is enabled on the MSSQL database |
| [`nopac`](nopac.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod">vuln status</span> | Check if the DC is vulnerable to CVE-2021-42278 and CVE-2021-42287 to… |
| [`ntlmsign`](ntlmsign.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb`, `ldap` | <span class="nxc-badge nb-prod">vuln status</span> | Actively probes NTLM signing enforcement (KB5135557 /… |
| [`ntlmv1`](ntlmv1.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">vuln status</span> | Detect if lmcompatibilitylevel on the target is set to lower than 3… |
| [`printnightmare`](printnightmare.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod">vuln status</span> | Check if host vulnerable to printnightmare |
| [`reauth_swap`](reauth-swap.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod">vuln status</span> | Check if the server allows a cross-user re-auth swap on an SMB… |
| [`remove-mic`](remove-mic.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod">vuln status</span> | Check if host vulnerable to CVE-2019-1040 |
| [`smbghost`](smbghost.md) | <span class="nxc-badge nb-none">No cred</span> | `smb` | <span class="nxc-badge nb-prod">vuln status</span> | Module to check for the SMB dialect 3.1.1 and compression capability… |
| [`webdav`](webdav.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod">vuln status</span> | Checks whether the WebClient service is running on the target |
| [`zerologon`](zerologon.md) | <span class="nxc-badge nb-none">No cred</span> | `smb`, `wmi` | <span class="nxc-badge nb-prod">vuln status</span> | Module to check if the DC is vulnerable to Zerologon aka CVE-2020-1472 |

### :material-format-list-bulleted: Enumeration (have a valid credential)

| Module | Tier | Protocols | Produces | Description |
|---|---|---|---|---|
| [`adcs`](adcs.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">domain info</span> | Find PKI Enrollment Services in Active Directory and Certificate… |
| [`bitlocker`](bitlocker.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `wmi` | <span class="nxc-badge nb-prod">host info</span> | Enumerating BitLocker Status on target(s) If it is enabled or… |
| [`certipy-find`](certipy-find.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">domain info</span> <span class="nxc-badge nb-prod">files</span> | certipy find command with options to export the result to… |
| [`daclread`](daclread.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">domain info</span> <span class="nxc-badge nb-prod">files</span> | Read and backup the Discretionary Access Control List of objects. Be… |
| [`dns-nonsecure`](dns-nonsecure.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">domain info</span> | Detects DNS zones that allow nonsecure dynamic updates |
| [`dump-computers`](dump-computers.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">host info</span> | Dumps FQDN and OS of all computers in the domain |
| [`entra-id`](entra-id.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">host info</span> | Find the Entra ID sync server |
| [`enum_av`](enum-av.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod">host info</span> | Gathers information on all endpoint protection solutions installed on… |
| [`enum_ca`](enum-ca.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod">host info</span> | Anonymously uses RPC endpoints to hunt for ADCS CAs |
| [`enum_cve`](enum-cve.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod">host info</span> | Enumerate common (useful) CVEs by querying the registry for the OS… |
| [`enum_dns`](enum-dns.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `wmi` | <span class="nxc-badge nb-prod">host info</span> | Uses WMI to dump DNS from an AD DNS Server |
| [`enum_impersonate`](enum-impersonate.md) | <span class="nxc-badge nb-cred">Any cred</span> | `mssql` | <span class="nxc-badge nb-prod">domain info</span> | Enumerate users with impersonation privileges |
| [`enum_interfaces`](enum-interfaces.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">host info</span> | Retrieve the list of network interfaces info (Name, IP Address,… |
| [`enum_links`](enum-links.md) | <span class="nxc-badge nb-cred">Any cred</span> | `mssql` | <span class="nxc-badge nb-prod">domain info</span> | Enumerate linked SQL Servers and their login configurations. |
| [`enum_logins`](enum-logins.md) | <span class="nxc-badge nb-cred">Any cred</span> | `mssql` | <span class="nxc-badge nb-prod">domain info</span> | Enumerate SQL Server logins (SQL, Domain, Local users) |
| [`find-computer`](find-computer.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">host info</span> | Finds computers in the domain via the provided text |
| [`get-network`](get-network.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">host info</span> | Query all DNS records with the corresponding IP from the domain. |
| [`get-scriptpath`](get-scriptpath.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">domain info</span> | Get the scriptPath attribute of all users. |
| [`get_netconnections`](get-netconnections.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `wmi` | <span class="nxc-badge nb-prod">host info</span> | Uses WMI to query network connections. |
| [`gpp_privileges`](gpp-privileges.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod">domain info</span> | Extracts privileges assigned via GPOs and resolves SIDs via LDAP. |
| [`groupmembership`](groupmembership.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">domain info</span> | Query the groups to which a user belongs. |
| [`hyperv-host`](hyperv-host.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">host info</span> | Performs a registry query on the VM to lookup its HyperV Host |
| [`install_elevated`](install-elevated.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">host info</span> | Checks for AlwaysInstallElevated |
| [`ioxidresolver`](ioxidresolver.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb`, `wmi` | <span class="nxc-badge nb-prod">host info</span> | This module helps you to identify hosts that have additional active… |
| [`keepass_discover`](keepass-discover.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">host info</span> <span class="nxc-badge nb-prod">files</span> | Search for KeePass-related files and process. |
| [`lockscreendoors`](lockscreendoors.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">host info</span> | Detect Windows lock screen backdoors by checking FileDescriptions of… |
| [`maq`](maq.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">domain info</span> | Retrieves the MachineAccountQuota domain-level attribute, check… |
| [`obsolete`](obsolete.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">host info</span> | Extract all obsolete operating systems from LDAP |
| [`onelogon`](onelogon.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">host info</span> | Scan GPOs and registry for machine accounts vulnerable to Onelogon |
| [`presence`](presence.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">host info</span> | Traces Domain and Enterprise Admin presence in the target over SMB |
| [`reg-query`](reg-query.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">host info</span> | Performs a registry query on the machine |
| [`runasppl`](runasppl.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">host info</span> | Check if the registry value RunAsPPL is set or not |
| [`sccm`](sccm.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">host info</span> | Find a SCCM infrastructure in the Active Directory |
| [`sccm-recon6`](sccm-recon6.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">host info</span> | Check if target is a Distribution point or Primary Site Server… |
| [`spider_plus`](spider-plus.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod">files</span> | List files recursively and save a JSON share-file metadata to the… |
| [`spooler`](spooler.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb`, `wmi` | <span class="nxc-badge nb-prod">host info</span> | Detect if print spooler is enabled or not |
| [`subnets`](subnets.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">domain info</span> | Retrieves the different Sites and Subnets of an Active Directory |
| [`tombstone`](tombstone.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">domain info</span> | Query, restore and delete AD objects |
| [`uac`](uac.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">host info</span> | Checks UAC status |
| [`wcc`](wcc.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">host info</span> <span class="nxc-badge nb-prod">files</span> | Check various security configuration items on Windows machines |
| [`whoami`](whoami.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">domain info</span> | Get details of provided user |

### :material-key-variant: Credential access / looting

| Module | Tier | Protocols | Produces | Description |
|---|---|---|---|---|
| [`aws-credentials`](aws-credentials.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ssh`, `smb`, `winrm` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod">files</span> | Search for aws credentials files. |
| [`dpapi_hash`](dpapi-hash.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `wmi`, `winrm`, `mssql` | <span class="nxc-badge nb-prod-hot">hashes</span> | Remotely dump Dpapi hash based on masterkeys |
| [`eventlog_creds`](eventlog-creds.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Extracting Credentials From Windows Logs (Event ID: 4688 and SYSMON) |
| [`get-desc-users`](get-desc-users.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Get description of the users. May contain password |
| [`get-info-users`](get-info-users.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Get the info field of all users. May contain password |
| [`get-unixUserPassword`](get-unixuserpassword.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod-hot">hashes</span> | Get unixUserPassword attribute from all users in ldap |
| [`get-userPassword`](get-userpassword.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod-hot">hashes</span> | Get userPassword attribute from all users in ldap |
| [`gpp_autologin`](gpp-autologin.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Searches the domain controller for registry.xml to find autologon… |
| [`gpp_password`](gpp-password.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Retrieves the plaintext password and other information for accounts… |
| [`handlekatz`](handlekatz.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">hashes</span> <span class="nxc-badge nb-prod">files</span> | Get lsass dump using handlekatz64 and parse the result with pypykatz |
| [`iis`](iis.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Checks for credentials in IIS Application Pool configuration files… |
| [`keepass_trigger`](keepass-trigger.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Set up a malicious KeePass trigger to export the database in… |
| [`laps`](laps.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Retrieves all LAPS passwords which the account has read permissions… |
| [`lsassy`](lsassy.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">hashes</span> | Dump lsass and parse the result remotely with lsassy |
| [`masky`](masky.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Remotely dump domain user credentials via an ADCS and a KDC |
| [`mobaxterm`](mobaxterm.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `wmi`, `winrm`, `mssql` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Remotely dump MobaXterm credentials via RemoteRegistry or NTUSER.dat… |
| [`mremoteng`](mremoteng.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `wmi`, `winrm`, `mssql` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Dump mRemoteNG Passwords in AppData and in Desktop / Documents… |
| [`msol`](msol.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Dump MSOL cleartext password and Entra ID credentials from the… |
| [`mssql_dumper`](mssql-dumper.md) | <span class="nxc-badge nb-cred">Any cred</span> | `mssql` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod">files</span> | Search for Sensitive Data across all databases |
| [`nanodump`](nanodump.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `mssql` | <span class="nxc-badge nb-prod-hot">hashes</span> | Get lsass dump using nanodump and parse the result with pypykatz |
| [`notepad`](notepad.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">files</span> | Extracts content from Windows Notepad tab state binary files. |
| [`notepad++`](notepad-plus-plus.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">files</span> | Extracts notepad++ unsaved files. |
| [`ntds-dump-raw`](ntds-dump-raw.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `wmi`, `winrm` | <span class="nxc-badge nb-prod-hot">ntds</span> | Extracting the ntds.dit, SAM, and SYSTEM files from DC by accessing… |
| [`ntdsutil`](ntdsutil.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">ntds</span> | Dump NTDS with ntdsutil |
| [`powershell_history`](powershell-history.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod">files</span> | Extracts PowerShell history for all users and looks for sensitive… |
| [`procdump`](procdump.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">hashes</span> | Get lsass dump using procdump64 and parse the result with pypykatz |
| [`putty`](putty.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">files</span> | Query the registry for users who saved ssh private keys in PuTTY.… |
| [`rclone`](rclone.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Searches for rclone.conf and deobscures credentials |
| [`rdcman`](rdcman.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `wmi`, `winrm`, `mssql` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Remotely dump Remote Desktop Connection Manager (sysinternals)… |
| [`recent_files`](recent-files.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">files</span> | Extracts recently modified files |
| [`recyclebin`](recyclebin.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">files</span> | Lists and exports users' recycle bins |
| [`reg-winlogon`](reg-winlogon.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Collect autologon credential stored in the registry |
| [`security-questions`](security-questions.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Gets security questions and answers for users on computer |
| [`slinky`](slinky.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod-hot">NTLM capture</span> | Creates windows shortcuts with the icon attribute containing a URI to… |
| [`snipped`](snipped.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">files</span> | Downloads screenshots taken by the (new) Snipping Tool. |
| [`teams_localdb`](teams-localdb.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Retrieves the cleartext ssoauthcookie from the local Microsoft Teams… |
| [`timeroast`](timeroast.md) | <span class="nxc-badge nb-none">No cred</span> | `smb` | <span class="nxc-badge nb-prod-hot">hashes</span> | Timeroasting exploits Windows NTP authentication to request password… |
| [`user-desc`](user-desc.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Get user descriptions stored in Active Directory |
| [`veeam`](veeam.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Extracts credentials from local Veeam SQL Database |
| [`vnc`](vnc.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `wmi`, `winrm` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Loot Passwords from VNC server and client configurations |
| [`wam`](wam.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `wmi`, `winrm`, `mssql` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod-hot">tickets</span> | Dump access token from Token Broker Cache. More info here… |
| [`wifi`](wifi.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `wmi`, `winrm`, `mssql` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Get key of all wireless interfaces |
| [`winscp`](winscp.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Looks for WinSCP.ini files in the registry and default locations and… |

### :material-arrow-up-bold-box: Privilege escalation / abuse

| Module | Tier | Protocols | Produces | Description |
|---|---|---|---|---|
| [`add-computer`](add-computer.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb`, `ldap` | <span class="nxc-badge nb-prod">config change</span> <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Adds or deletes a domain computer via SAMR (SMB) or LDAP |
| [`backup_operator`](backup-operator.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">ntds</span> <span class="nxc-badge nb-prod-hot">hashes</span> | Exploit user in backup operator group to dump NTDS @mpgn_x64 |
| [`change-password`](change-password.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod">config change</span> | Change or reset user passwords via various protocols |
| [`drop-library-ms`](drop-library-ms.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod-hot">NTLM capture</span> | Creates and uploads an arbitrary .library-ms on writable shares,… |
| [`drop-sc`](drop-sc.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod-hot">NTLM capture</span> | Drop a searchConnector-ms file on each writable share |
| [`enable_cmdshell`](enable-cmdshell.md) | <span class="nxc-badge nb-admin">Admin</span> | `mssql` | <span class="nxc-badge nb-prod">config change</span> | Enable or disable xp_cmdshell in MSSQL Server |
| [`hash_spider`](hash-spider.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">hashes</span> | Dump lsass recursively from a given hash using BH to find local admins |
| [`impersonate`](impersonate.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">shell</span> | List and impersonate tokens to run command as locally logged on users |
| [`link_enable_cmdshell`](link-enable-cmdshell.md) | <span class="nxc-badge nb-cred">Any cred</span> | `mssql` | <span class="nxc-badge nb-prod">config change</span> | Enable or disable xp_cmdshell on a linked MSSQL server |
| [`modify-group`](modify-group.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb`, `ldap` | <span class="nxc-badge nb-prod">config change</span> | Modify the group membership of users and computers |
| [`mssql_coerce`](mssql-coerce.md) | <span class="nxc-badge nb-cred">Any cred</span> | `mssql` | <span class="nxc-badge nb-prod-hot">NTLM capture</span> | Execute SQL commands To interact with a specified LISTENER for… |
| [`mssql_priv`](mssql-priv.md) | <span class="nxc-badge nb-cred">Any cred</span> | `mssql` | <span class="nxc-badge nb-prod">config change</span> | Enumerate and exploit MSSQL privileges |
| [`pre2k`](pre2k.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod-hot">tickets</span> <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Identify pre-created computer accounts, save the results to a file,… |
| [`raisechild`](raisechild.md) | <span class="nxc-badge nb-admin">Admin</span> | `ldap` | <span class="nxc-badge nb-prod-hot">tickets</span> <span class="nxc-badge nb-prod-hot">hashes</span> | Compromise parent domain from child domain via trust abuse |
| [`rdp`](rdp.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `wmi` | <span class="nxc-badge nb-prod">config change</span> | Enables/Disables RDP |
| [`remote-uac`](remote-uac.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">config change</span> | Enable or disable remote UAC |
| [`resetnightmare`](resetnightmare.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">config change</span> | Exploit ResetNightmare (CVE-2026-27912) to reset any account's… |
| [`scuffy`](scuffy.md) | <span class="nxc-badge nb-cred">Any cred</span> | `smb` | <span class="nxc-badge nb-prod-hot">NTLM capture</span> | Creates and dumps an arbitrary .scf file with the icon property… |
| [`shadow-creds`](shadow-creds.md) | <span class="nxc-badge nb-cred">Any cred</span> | `ldap` | <span class="nxc-badge nb-prod">config change</span> <span class="nxc-badge nb-prod-hot">tickets</span> | List, add, inspect, remove, clear, backup, or revert Shadow… |
| [`shadowrdp`](shadowrdp.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">config change</span> | Enables or disables shadow RDP |
| [`wdigest`](wdigest.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod">config change</span> | Creates/Deletes the 'UseLogonCredential' registry key enabling… |

### :material-flash: Execution / shells

| Module | Tier | Protocols | Produces | Description |
|---|---|---|---|---|
| [`empire_exec`](empire-exec.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `mssql` | <span class="nxc-badge nb-prod-hot">shell</span> | Uses Empire's RESTful API to generate a launcher for the specified… |
| [`exec_on_link`](exec-on-link.md) | <span class="nxc-badge nb-cred">Any cred</span> | `mssql` | <span class="nxc-badge nb-prod-hot">shell</span> | Execute commands on a SQL Server linked server |
| [`link_xpcmd`](link-xpcmd.md) | <span class="nxc-badge nb-cred">Any cred</span> | `mssql` | <span class="nxc-badge nb-prod-hot">shell</span> | Run xp_cmdshell commands on a linked SQL server |
| [`met_inject`](met-inject.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `mssql` | <span class="nxc-badge nb-prod-hot">shell</span> | Downloads the Meterpreter stager and injects it into memory |
| [`pi`](pi.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">shell</span> | Run command as logged on users via Process Injection |
| [`schtask_as`](schtask-as.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb` | <span class="nxc-badge nb-prod-hot">shell</span> | Remotely execute a scheduled task as a logged on user |
| [`web_delivery`](web-delivery.md) | <span class="nxc-badge nb-admin">Admin</span> | `smb`, `mssql` | <span class="nxc-badge nb-prod-hot">shell</span> | Kicks off a Metasploit Payload using the… |

## Full index

Every module A–Z (click a header to sort).

| Module | Tier | Phase | Protocols | Category |
|---|---|---|---|---|
| [`adcs`](adcs.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | ldap | Enumeration |
| [`add-computer`](add-computer.md) | <span class="nxc-badge nb-cred">Any cred</span> | Privesc | smb, ldap | Privilege Escalation |
| [`aws-credentials`](aws-credentials.md) | <span class="nxc-badge nb-cred">Any cred</span> | Cred access | ssh, smb, winrm | Credential Dumping |
| [`backup_operator`](backup-operator.md) | <span class="nxc-badge nb-admin">Admin</span> | Privesc | smb | Privilege Escalation |
| [`badsuccessor`](badsuccessor.md) | <span class="nxc-badge nb-cred">Any cred</span> | Vuln check | ldap | Enumeration |
| [`bitlocker`](bitlocker.md) | <span class="nxc-badge nb-admin">Admin</span> | Enumeration | smb, wmi | Enumeration |
| [`certipy-find`](certipy-find.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | ldap | Enumeration |
| [`change-password`](change-password.md) | <span class="nxc-badge nb-cred">Any cred</span> | Privesc | smb | Privilege Escalation |
| [`coerce_plus`](coerce-plus.md) | <span class="nxc-badge nb-cred">Any cred</span> | Vuln check | smb | Privilege Escalation |
| [`daclread`](daclread.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | ldap | Enumeration |
| [`dns-nonsecure`](dns-nonsecure.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | ldap | Enumeration |
| [`dpapi_hash`](dpapi-hash.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb, wmi, winrm, mssql | Credential Dumping |
| [`drop-library-ms`](drop-library-ms.md) | <span class="nxc-badge nb-cred">Any cred</span> | Privesc | smb | Privilege Escalation |
| [`drop-sc`](drop-sc.md) | <span class="nxc-badge nb-cred">Any cred</span> | Privesc | smb | Privilege Escalation |
| [`dump-computers`](dump-computers.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | ldap | Enumeration |
| [`empire_exec`](empire-exec.md) | <span class="nxc-badge nb-admin">Admin</span> | Execution | smb, mssql | Privilege Escalation |
| [`enable_cmdshell`](enable-cmdshell.md) | <span class="nxc-badge nb-admin">Admin</span> | Privesc | mssql | Privilege Escalation |
| [`entra-id`](entra-id.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | ldap | Enumeration |
| [`enum_av`](enum-av.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | smb | Enumeration |
| [`enum_ca`](enum-ca.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | smb | Enumeration |
| [`enum_cve`](enum-cve.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | smb | Enumeration |
| [`enum_dns`](enum-dns.md) | <span class="nxc-badge nb-admin">Admin</span> | Enumeration | smb, wmi | Enumeration |
| [`enum_impersonate`](enum-impersonate.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | mssql | Enumeration |
| [`enum_interfaces`](enum-interfaces.md) | <span class="nxc-badge nb-admin">Admin</span> | Enumeration | smb | Enumeration |
| [`enum_links`](enum-links.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | mssql | Enumeration |
| [`enum_logins`](enum-logins.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | mssql | Enumeration |
| [`eventlog_creds`](eventlog-creds.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`exec_on_link`](exec-on-link.md) | <span class="nxc-badge nb-cred">Any cred</span> | Execution | mssql | Privilege Escalation |
| [`find-computer`](find-computer.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | ldap | Enumeration |
| [`get-desc-users`](get-desc-users.md) | <span class="nxc-badge nb-cred">Any cred</span> | Cred access | ldap | Credential Dumping |
| [`get-info-users`](get-info-users.md) | <span class="nxc-badge nb-cred">Any cred</span> | Cred access | ldap | Credential Dumping |
| [`get-network`](get-network.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | ldap | Enumeration |
| [`get-scriptpath`](get-scriptpath.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | ldap | Enumeration |
| [`get-unixUserPassword`](get-unixuserpassword.md) | <span class="nxc-badge nb-cred">Any cred</span> | Cred access | ldap | Credential Dumping |
| [`get-userPassword`](get-userpassword.md) | <span class="nxc-badge nb-cred">Any cred</span> | Cred access | ldap | Credential Dumping |
| [`get_netconnections`](get-netconnections.md) | <span class="nxc-badge nb-admin">Admin</span> | Enumeration | smb, wmi | Enumeration |
| [`gpp_autologin`](gpp-autologin.md) | <span class="nxc-badge nb-cred">Any cred</span> | Cred access | smb | Credential Dumping |
| [`gpp_password`](gpp-password.md) | <span class="nxc-badge nb-cred">Any cred</span> | Cred access | smb | Credential Dumping |
| [`gpp_privileges`](gpp-privileges.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | smb | Enumeration |
| [`groupmembership`](groupmembership.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | ldap | Enumeration |
| [`handlekatz`](handlekatz.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`hash_spider`](hash-spider.md) | <span class="nxc-badge nb-admin">Admin</span> | Privesc | smb | Privilege Escalation |
| [`hyperv-host`](hyperv-host.md) | <span class="nxc-badge nb-admin">Admin</span> | Enumeration | smb | Enumeration |
| [`iis`](iis.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`impersonate`](impersonate.md) | <span class="nxc-badge nb-admin">Admin</span> | Privesc | smb | Privilege Escalation |
| [`install_elevated`](install-elevated.md) | <span class="nxc-badge nb-admin">Admin</span> | Enumeration | smb | Enumeration |
| [`ioxidresolver`](ioxidresolver.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | smb, wmi | Enumeration |
| [`keepass_discover`](keepass-discover.md) | <span class="nxc-badge nb-admin">Admin</span> | Enumeration | smb | Enumeration |
| [`keepass_trigger`](keepass-trigger.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`laps`](laps.md) | <span class="nxc-badge nb-cred">Any cred</span> | Cred access | ldap | Credential Dumping |
| [`link_enable_cmdshell`](link-enable-cmdshell.md) | <span class="nxc-badge nb-cred">Any cred</span> | Privesc | mssql | Privilege Escalation |
| [`link_xpcmd`](link-xpcmd.md) | <span class="nxc-badge nb-cred">Any cred</span> | Execution | mssql | Privilege Escalation |
| [`lockscreendoors`](lockscreendoors.md) | <span class="nxc-badge nb-admin">Admin</span> | Enumeration | smb | Enumeration |
| [`lsassy`](lsassy.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`maq`](maq.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | ldap | Enumeration |
| [`masky`](masky.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`met_inject`](met-inject.md) | <span class="nxc-badge nb-admin">Admin</span> | Execution | smb, mssql | Privilege Escalation |
| [`mobaxterm`](mobaxterm.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb, wmi, winrm, mssql | Credential Dumping |
| [`modify-group`](modify-group.md) | <span class="nxc-badge nb-cred">Any cred</span> | Privesc | smb, ldap | Privilege Escalation |
| [`mremoteng`](mremoteng.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb, wmi, winrm, mssql | Credential Dumping |
| [`ms17-010`](ms17-010.md) | <span class="nxc-badge nb-none">No cred</span> | Vuln check | smb | Enumeration |
| [`msol`](msol.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`mssql_cbt`](mssql-cbt.md) | <span class="nxc-badge nb-none">No cred</span> | Vuln check | mssql | Enumeration |
| [`mssql_coerce`](mssql-coerce.md) | <span class="nxc-badge nb-cred">Any cred</span> | Privesc | mssql | Privilege Escalation |
| [`mssql_dumper`](mssql-dumper.md) | <span class="nxc-badge nb-cred">Any cred</span> | Cred access | mssql | Credential Dumping |
| [`mssql_priv`](mssql-priv.md) | <span class="nxc-badge nb-cred">Any cred</span> | Privesc | mssql | Privilege Escalation |
| [`nanodump`](nanodump.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb, mssql | Credential Dumping |
| [`nopac`](nopac.md) | <span class="nxc-badge nb-cred">Any cred</span> | Vuln check | smb | Enumeration |
| [`notepad`](notepad.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`notepad++`](notepad-plus-plus.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`ntds-dump-raw`](ntds-dump-raw.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb, wmi, winrm | Credential Dumping |
| [`ntdsutil`](ntdsutil.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`ntlmsign`](ntlmsign.md) | <span class="nxc-badge nb-cred">Any cred</span> | Vuln check | smb, ldap | Enumeration |
| [`ntlmv1`](ntlmv1.md) | <span class="nxc-badge nb-admin">Admin</span> | Vuln check | smb | Enumeration |
| [`obsolete`](obsolete.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | ldap | Enumeration |
| [`onelogon`](onelogon.md) | <span class="nxc-badge nb-admin">Admin</span> | Enumeration | smb | Enumeration |
| [`pi`](pi.md) | <span class="nxc-badge nb-admin">Admin</span> | Execution | smb | Privilege Escalation |
| [`powershell_history`](powershell-history.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`pre2k`](pre2k.md) | <span class="nxc-badge nb-cred">Any cred</span> | Privesc | ldap | Privilege Escalation |
| [`presence`](presence.md) | <span class="nxc-badge nb-admin">Admin</span> | Enumeration | smb | Enumeration |
| [`printnightmare`](printnightmare.md) | <span class="nxc-badge nb-cred">Any cred</span> | Vuln check | smb | Enumeration |
| [`procdump`](procdump.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`putty`](putty.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`raisechild`](raisechild.md) | <span class="nxc-badge nb-admin">Admin</span> | Privesc | ldap | Privilege Escalation |
| [`rclone`](rclone.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`rdcman`](rdcman.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb, wmi, winrm, mssql | Credential Dumping |
| [`rdp`](rdp.md) | <span class="nxc-badge nb-admin">Admin</span> | Privesc | smb, wmi | Privilege Escalation |
| [`reauth_swap`](reauth-swap.md) | <span class="nxc-badge nb-cred">Any cred</span> | Vuln check | smb | Enumeration |
| [`recent_files`](recent-files.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`recyclebin`](recyclebin.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`reg-query`](reg-query.md) | <span class="nxc-badge nb-admin">Admin</span> | Enumeration | smb | Enumeration |
| [`reg-winlogon`](reg-winlogon.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`remote-uac`](remote-uac.md) | <span class="nxc-badge nb-admin">Admin</span> | Privesc | smb | Privilege Escalation |
| [`remove-mic`](remove-mic.md) | <span class="nxc-badge nb-cred">Any cred</span> | Vuln check | smb | Enumeration |
| [`resetnightmare`](resetnightmare.md) | <span class="nxc-badge nb-cred">Any cred</span> | Privesc | ldap | Privilege Escalation |
| [`runasppl`](runasppl.md) | <span class="nxc-badge nb-admin">Admin</span> | Enumeration | smb | Enumeration |
| [`sccm`](sccm.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | ldap | Enumeration |
| [`sccm-recon6`](sccm-recon6.md) | <span class="nxc-badge nb-admin">Admin</span> | Enumeration | smb | Enumeration |
| [`schtask_as`](schtask-as.md) | <span class="nxc-badge nb-admin">Admin</span> | Execution | smb | Privilege Escalation |
| [`scuffy`](scuffy.md) | <span class="nxc-badge nb-cred">Any cred</span> | Privesc | smb | Privilege Escalation |
| [`security-questions`](security-questions.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`shadow-creds`](shadow-creds.md) | <span class="nxc-badge nb-cred">Any cred</span> | Privesc | ldap | Privilege Escalation |
| [`shadowrdp`](shadowrdp.md) | <span class="nxc-badge nb-admin">Admin</span> | Privesc | smb | Privilege Escalation |
| [`slinky`](slinky.md) | <span class="nxc-badge nb-cred">Any cred</span> | Cred access | smb | Privilege Escalation |
| [`smbghost`](smbghost.md) | <span class="nxc-badge nb-none">No cred</span> | Vuln check | smb | Enumeration |
| [`snipped`](snipped.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`spider_plus`](spider-plus.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | smb | Credential Dumping |
| [`spooler`](spooler.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | smb, wmi | Enumeration |
| [`subnets`](subnets.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | ldap | Enumeration |
| [`teams_localdb`](teams-localdb.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`test_connection`](test-connection.md) | <span class="nxc-badge nb-admin">Admin</span> | Discovery | smb, mssql | Enumeration |
| [`timeroast`](timeroast.md) | <span class="nxc-badge nb-none">No cred</span> | Cred access | smb | Privilege Escalation |
| [`tombstone`](tombstone.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | ldap | Enumeration |
| [`uac`](uac.md) | <span class="nxc-badge nb-admin">Admin</span> | Enumeration | smb | Enumeration |
| [`user-desc`](user-desc.md) | <span class="nxc-badge nb-cred">Any cred</span> | Cred access | ldap | Credential Dumping |
| [`veeam`](veeam.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`vnc`](vnc.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb, wmi, winrm | Credential Dumping |
| [`wam`](wam.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb, wmi, winrm, mssql | Credential Dumping |
| [`wcc`](wcc.md) | <span class="nxc-badge nb-admin">Admin</span> | Enumeration | smb | Enumeration |
| [`wdigest`](wdigest.md) | <span class="nxc-badge nb-admin">Admin</span> | Privesc | smb | Credential Dumping |
| [`web_delivery`](web-delivery.md) | <span class="nxc-badge nb-admin">Admin</span> | Execution | smb, mssql | Privilege Escalation |
| [`webdav`](webdav.md) | <span class="nxc-badge nb-cred">Any cred</span> | Vuln check | smb | Enumeration |
| [`whoami`](whoami.md) | <span class="nxc-badge nb-cred">Any cred</span> | Enumeration | ldap | Enumeration |
| [`wifi`](wifi.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb, wmi, winrm, mssql | Credential Dumping |
| [`winscp`](winscp.md) | <span class="nxc-badge nb-admin">Admin</span> | Cred access | smb | Credential Dumping |
| [`zerologon`](zerologon.md) | <span class="nxc-badge nb-none">No cred</span> | Vuln check | smb, wmi | Enumeration |

## Removed / historical

Tracked for reference; not in the current NetExec build.

| Module | Protocols | Category |
|---|---|---|
| [`dfscoerce`](dfscoerce.md) | smb | Privilege Escalation |
| [`efsr_spray`](efsr-spray.md) | smb | Privilege Escalation |
| [`enum_trusts`](enum-trusts.md) | ldap | Enumeration |
| [`firefox`](firefox.md) | smb | Credential Dumping |
| [`group-mem`](group-mem.md) | ldap | Enumeration |
| [`ldap-checker`](ldap-checker.md) | ldap | Enumeration |
| [`ntlm_reflection`](ntlm-reflection.md) | smb | Enumeration |
| [`petitpotam`](petitpotam.md) | smb | Enumeration |
| [`printerbug`](printerbug.md) | smb | Enumeration |
| [`pso`](pso.md) | ldap | Enumeration |
| [`shadowcoerce`](shadowcoerce.md) | smb | Enumeration |

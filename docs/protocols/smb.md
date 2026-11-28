# SMB protocol

**Role in a methodology:** Primary pivot/exec/loot protocol once you have any credential or hash.

**Good first modules:** [`enum_av`](../modules/enum-av.md), [`gpp_password`](../modules/gpp-password.md), [`spider_plus`](../modules/spider-plus.md)

Supports -x/-X command exec, --sam/--lsa/--ntds dumping, file ops, and the largest module set (95).

_own stuff using SMB_

## Command-line options

### Authentication

| Flag | Help | Default/Choices |
|---|---|---|
| `-u`, `--username` | username(s) or file(s) containing usernames |  |
| `-p`, `--password` | password(s) or file(s) containing passwords |  |
| `-id` | database credential ID(s) to use for authentication |  |
| `--ignore-pw-decoding` | Ignore non UTF-8 characters when decoding the password file |  |
| `--no-bruteforce` | No spray when using file for username and password (user1 => password1, user2 => password2) |  |
| `--continue-on-success` | continues authentication attempts even after successes |  |
| `--gfail-limit` | max number of global failed login attempts |  |
| `--ufail-limit` | max number of failed login attempts per username |  |
| `--fail-limit` | max number of failed login attempts per host |  |

### Certificate Authentication

| Flag | Help | Default/Choices |
|---|---|---|
| `--pfx-cert` | Use certificate authentication from pfx file .pfx |  |
| `--pfx-base64` | Use certificate authentication from pfx file encoded in base64 |  |
| `--pfx-pass` | Password of the pfx certificate |  |
| `--pem-cert` | Use certificate authentication from PEM file |  |
| `--pem-key` | Private key for the PEM format |  |

### Command Execution

| Flag | Help | Default/Choices |
|---|---|---|
| `--exec-method` | method to execute the command. Ignored if in MSSQL mode | choices: atexec, mmcexec, smbexec, wmiexec; default: `wmiexec` |
| `--dcom-timeout` | DCOM connection timeout | default: `5` |
| `--get-output-tries` | Number of times atexec/smbexec/mmcexec tries to get results | default: `10` |
| `--codec` | Set encoding used (codec) from the target's output. If errors are detected, run chcp.com at the target & map the result with https://docs.python.org/3/library/codecs.html#standard-encodings and then execute again with --codec and the corresponding codec | default: `utf-8` |
| `--no-output` | do not retrieve command output |  |
| `-x` | execute the specified CMD command |  |
| `-X` | execute the specified PowerShell command |  |

### Credential Gathering

| Flag | Help | Default/Choices |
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

### DNS

| Flag | Help | Default/Choices |
|---|---|---|
| `-6` | Enable force IPv6 |  |
| `--dns-server` | Specify DNS server (default: Use hosts file & System DNS) |  |
| `--dns-tcp` | Use TCP instead of UDP for DNS queries |  |
| `--dns-timeout` | DNS query timeout in seconds | default: `3` |

### File Operations

| Flag | Help | Default/Choices |
|---|---|---|
| `--put-file` | Put a local file into remote target, ex: whoami.txt \\Windows\\Temp\\whoami.txt |  |
| `--get-file` | Get a remote file, ex: \\Windows\\Temp\\whoami.txt whoami.txt |  |
| `--get-folder` | Get a remote directory, ex: \\Windows\\Temp\\testing testing |  |
| `--recursive`, `--no-recursive` | Recursively get a folder | default: `True` |
| `--ignore-empty-folders` | Ignore empty folders when downloading |  |
| `--append-host` | append the host to the get-file filename |  |

### Generic Options

| Flag | Help | Default/Choices |
|---|---|---|
| `--version` | Display nxc version |  |
| `-t`, `--threads` | set how many concurrent threads to use | default: `256` |
| `--timeout` | [DEPRECATED] no longer used, replaced by per-protocol timeouts (--smb-timeout, --ldap-timeout, --dcom-timeout) |  |
| `--jitter` | sets a random delay between each authentication |  |
| `--exclude-hosts` | Exclude one or more hosts, IPs, CIDRs or hostnames from the scan |  |
| `--skip-self` | Exclude the local machine from the scan |  |

### Kerberos Authentication

| Flag | Help | Default/Choices |
|---|---|---|
| `-k`, `--kerberos` | Use Kerberos authentication |  |
| `--use-kcache` | Use Kerberos authentication from ccache file (KRB5CCNAME) |  |
| `--aesKey` | AES key to use for Kerberos Authentication (128 or 256 bits) |  |
| `--kdcHost` | FQDN of the domain controller. If omitted it will use the domain part (FQDN) specified in the target parameter |  |

### Mapping/Enumeration

| Flag | Help | Default/Choices |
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

### Output Options

| Flag | Help | Default/Choices |
|---|---|---|
| `--no-progress` | do not displaying progress bar during scan |  |
| `--log` | export result into a custom file |  |
| `--verbose` | enable verbose output |  |
| `--debug` | enable debug level information |  |

### Powershell Script Obfuscation

| Flag | Help | Default/Choices |
|---|---|---|
| `--obfs` | Obfuscate PowerShell scripts |  |
| `--amsi-bypass` | File with a custom AMSI bypass |  |
| `--clear-obfscripts` | Clear all cached obfuscated PowerShell scripts |  |
| `--force-ps32` | force PowerShell commands to run in a 32-bit process (may not apply to modules) |  |
| `--no-encode` | Do not encode the PowerShell command ran on target |  |

### Spidering Shares

| Flag | Help | Default/Choices |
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

### WMI Queries

| Flag | Help | Default/Choices |
|---|---|---|
| `--wmi-query` | Issues the specified WMI query |  |
| `--wmi-namespace` | WMI Namespace (default: %(default)s) | default: `root\cimv2` |

### options

| Flag | Help | Default/Choices |
|---|---|---|
| `-h`, `--help` | show this help message and exit |  |
| `-H`, `--hash` | NTLM hash(es) or file(s) containing NTLM hashes |  |
| `--delegate` | Impersonate user with S4U2Self + S4U2Proxy |  |
| `--spn` | SPN to use for the Service Ticket. With --delegate it's the SPN used for S4U2Proxy (defaults to cifs/<target>). |  |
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

## Modules for this protocol

| Module | Tier | Category | Description |
|---|---|---|---|
| [`add-computer`](../modules/add-computer.md) | Low-priv | Privilege_Escalation | Adds or deletes a domain computer via SAMR (SMB) or LDAP |
| [`aws-credentials`](../modules/aws-credentials.md) | Low-priv | Credential_Dumping | Search for aws credentials files. |
| [`backup_operator`](../modules/backup-operator.md) | Low-priv | Privilege_Escalation | Exploit user in backup operator group to dump NTDS @mpgn_x64 |
| [`bitlocker`](../modules/bitlocker.md) | Admin-tier | Enumeration | Enumerating BitLocker Status on target(s) If it is enabled or disabled. |
| [`change-password`](../modules/change-password.md) | Low-priv | Privilege_Escalation | Change or reset user passwords via various protocols |
| [`coerce_plus`](../modules/coerce-plus.md) | Low-priv | Privilege_Escalation | Module to check if the Target is vulnerable to any coerce vulns. Set LISTENER IP for coerc |
| [`dpapi_hash`](../modules/dpapi-hash.md) | Admin-tier | Credential_Dumping | Remotely dump Dpapi hash based on masterkeys |
| [`drop-library-ms`](../modules/drop-library-ms.md) | Low-priv | Privilege_Escalation | Creates and uploads an arbitrary .library-ms on writable shares, leveraging CVE-2025-24054 |
| [`drop-sc`](../modules/drop-sc.md) | Low-priv | Privilege_Escalation | Drop a searchConnector-ms file on each writable share |
| [`empire_exec`](../modules/empire-exec.md) | Admin-tier | Privilege_Escalation | Uses Empire's RESTful API to generate a launcher for the specified listener and executes i |
| [`enum_av`](../modules/enum-av.md) | Low-priv | Enumeration | Gathers information on all endpoint protection solutions installed on the the remote host( |
| [`enum_ca`](../modules/enum-ca.md) | Low-priv | Enumeration | Anonymously uses RPC endpoints to hunt for ADCS CAs |
| [`enum_cve`](../modules/enum-cve.md) | Low-priv | Enumeration | Enumerate common (useful) CVEs by querying the registry for the OS version and UBR. |
| [`enum_dns`](../modules/enum-dns.md) | Admin-tier | Enumeration | Uses WMI to dump DNS from an AD DNS Server |
| [`enum_interfaces`](../modules/enum-interfaces.md) | Admin-tier | Enumeration | Retrieve the list of network interfaces info (Name, IP Address, Subnet Mask, Default Gatew |
| [`eventlog_creds`](../modules/eventlog-creds.md) | Admin-tier | Credential_Dumping | Extracting Credentials From Windows Logs (Event ID: 4688 and SYSMON) |
| [`get_netconnections`](../modules/get-netconnections.md) | Admin-tier | Enumeration | Uses WMI to query network connections. |
| [`gpp_autologin`](../modules/gpp-autologin.md) | Low-priv | Credential_Dumping | Searches the domain controller for registry.xml to find autologon information and returns  |
| [`gpp_password`](../modules/gpp-password.md) | Low-priv | Credential_Dumping | Retrieves the plaintext password and other information for accounts pushed through Group P |
| [`gpp_privileges`](../modules/gpp-privileges.md) | Low-priv | Enumeration | Extracts privileges assigned via GPOs and resolves SIDs via LDAP. |
| [`handlekatz`](../modules/handlekatz.md) | Admin-tier | Credential_Dumping | Get lsass dump using handlekatz64 and parse the result with pypykatz |
| [`hash_spider`](../modules/hash-spider.md) | Admin-tier | Privilege_Escalation | Dump lsass recursively from a given hash using BH to find local admins |
| [`hyperv-host`](../modules/hyperv-host.md) | Admin-tier | Enumeration | Performs a registry query on the VM to lookup its HyperV Host |
| [`iis`](../modules/iis.md) | Admin-tier | Credential_Dumping | Checks for credentials in IIS Application Pool configuration files using appcmd.exe |
| [`impersonate`](../modules/impersonate.md) | Admin-tier | Privilege_Escalation | List and impersonate tokens to run command as locally logged on users |
| [`install_elevated`](../modules/install-elevated.md) | Admin-tier | Enumeration | Checks for AlwaysInstallElevated |
| [`ioxidresolver`](../modules/ioxidresolver.md) | Low-priv | Enumeration | This module helps you to identify hosts that have additional active interfaces |
| [`keepass_discover`](../modules/keepass-discover.md) | Admin-tier | Enumeration | Search for KeePass-related files and process. |
| [`keepass_trigger`](../modules/keepass-trigger.md) | Admin-tier | Credential_Dumping | Set up a malicious KeePass trigger to export the database in cleartext. |
| [`lockscreendoors`](../modules/lockscreendoors.md) | Admin-tier | Enumeration | Detect Windows lock screen backdoors by checking FileDescriptions of accessibility binarie |
| [`lsassy`](../modules/lsassy.md) | Admin-tier | Credential_Dumping | Dump lsass and parse the result remotely with lsassy |
| [`masky`](../modules/masky.md) | Admin-tier | Credential_Dumping | Remotely dump domain user credentials via an ADCS and a KDC |
| [`met_inject`](../modules/met-inject.md) | Admin-tier | Privilege_Escalation | Downloads the Meterpreter stager and injects it into memory |
| [`mobaxterm`](../modules/mobaxterm.md) | Admin-tier | Credential_Dumping | Remotely dump MobaXterm credentials via RemoteRegistry or NTUSER.dat export |
| [`modify-group`](../modules/modify-group.md) | Low-priv | Privilege_Escalation | Modify the group membership of users and computers |
| [`mremoteng`](../modules/mremoteng.md) | Admin-tier | Credential_Dumping | Dump mRemoteNG Passwords in AppData and in Desktop / Documents folders (digging recursivel |
| [`ms17-010`](../modules/ms17-010.md) | Low-priv | Enumeration | MS17-010 - EternalBlue - NOT TESTED OUTSIDE LAB ENVIRONMENT |
| [`msol`](../modules/msol.md) | Admin-tier | Credential_Dumping | Dump MSOL cleartext password and Entra ID credentials from the localDB on the Entra ID Con |
| [`nanodump`](../modules/nanodump.md) | Admin-tier | Credential_Dumping | Get lsass dump using nanodump and parse the result with pypykatz |
| [`nopac`](../modules/nopac.md) | Low-priv | Enumeration | Check if the DC is vulnerable to CVE-2021-42278 and CVE-2021-42287 to impersonate DA from  |
| [`notepad`](../modules/notepad.md) | Admin-tier | Credential_Dumping | Extracts content from Windows Notepad tab state binary files. |
| [`notepad++`](../modules/notepad.md) | Admin-tier | Credential_Dumping | Extracts notepad++ unsaved files. |
| [`ntds-dump-raw`](../modules/ntds-dump-raw.md) | Admin-tier | Credential_Dumping | Extracting the ntds.dit, SAM, and SYSTEM files from DC by accessing the raw hard drive. |
| [`ntdsutil`](../modules/ntdsutil.md) | Admin-tier | Credential_Dumping | Dump NTDS with ntdsutil |
| [`ntlmsign`](../modules/ntlmsign.md) | Low-priv | Enumeration | Actively probes NTLM signing enforcement (KB5135557 / ServerRequireNtlmSign) |
| [`ntlmv1`](../modules/ntlmv1.md) | Admin-tier | Enumeration | Detect if lmcompatibilitylevel on the target is set to lower than 3 (which means ntlmv1 is |
| [`onelogon`](../modules/onelogon.md) | Admin-tier | Enumeration | Scan GPOs and registry for machine accounts vulnerable to Onelogon |
| [`pi`](../modules/pi.md) | Admin-tier | Privilege_Escalation | Run command as logged on users via Process Injection |
| [`powershell_history`](../modules/powershell-history.md) | Admin-tier | Credential_Dumping | Extracts PowerShell history for all users and looks for sensitive commands. |
| [`presence`](../modules/presence.md) | Admin-tier | Enumeration | Traces Domain and Enterprise Admin presence in the target over SMB |
| [`printnightmare`](../modules/printnightmare.md) | Low-priv | Enumeration | Check if host vulnerable to printnightmare |
| [`procdump`](../modules/procdump.md) | Admin-tier | Credential_Dumping | Get lsass dump using procdump64 and parse the result with pypykatz |
| [`putty`](../modules/putty.md) | Admin-tier | Credential_Dumping | Query the registry for users who saved ssh private keys in PuTTY. Download the private key |
| [`rclone`](../modules/rclone.md) | Admin-tier | Credential_Dumping | Searches for rclone.conf and deobscures credentials |
| [`rdcman`](../modules/rdcman.md) | Admin-tier | Credential_Dumping | Remotely dump Remote Desktop Connection Manager (sysinternals) credentials |
| [`rdp`](../modules/rdp.md) | Admin-tier | Privilege_Escalation | Enables/Disables RDP |
| [`reauth_swap`](../modules/reauth-swap.md) | Low-priv | Enumeration | Check if the server allows a cross-user re-auth swap on an SMB session (used to defeat enf |
| [`recent_files`](../modules/recent-files.md) | Admin-tier | Credential_Dumping | Extracts recently modified files |
| [`recyclebin`](../modules/recyclebin.md) | Admin-tier | Credential_Dumping | Lists and exports users' recycle bins |
| [`reg-query`](../modules/reg-query.md) | Admin-tier | Enumeration | Performs a registry query on the machine |
| [`reg-winlogon`](../modules/reg-winlogon.md) | Admin-tier | Credential_Dumping | Collect autologon credential stored in the registry |
| [`remote-uac`](../modules/remote-uac.md) | Admin-tier | Privilege_Escalation | Enable or disable remote UAC |
| [`remove-mic`](../modules/remove-mic.md) | Low-priv | Enumeration | Check if host vulnerable to CVE-2019-1040 |
| [`runasppl`](../modules/runasppl.md) | Admin-tier | Enumeration | Check if the registry value RunAsPPL is set or not |
| [`sccm-recon6`](../modules/sccm-recon6.md) | Low-priv | Enumeration | Check if target is a Distribution point or Primary Site Server through winreg (RECON-6) |
| [`schtask_as`](../modules/schtask-as.md) | Admin-tier | Privilege_Escalation | Remotely execute a scheduled task as a logged on user |
| [`scuffy`](../modules/scuffy.md) | Low-priv | Privilege_Escalation | Creates and dumps an arbitrary .scf file with the icon property containing a UNC path to t |
| [`security-questions`](../modules/security-questions.md) | Admin-tier | Credential_Dumping | Gets security questions and answers for users on computer |
| [`shadowrdp`](../modules/shadowrdp.md) | Admin-tier | Privilege_Escalation | Enables or disables shadow RDP |
| [`slinky`](../modules/slinky.md) | Low-priv | Privilege_Escalation | Creates windows shortcuts with the icon attribute containing a URI to the specified  serve |
| [`smbghost`](../modules/smbghost.md) | Low-priv | Enumeration | Module to check for the SMB dialect 3.1.1 and compression capability of the host, which is |
| [`snipped`](../modules/snipped.md) | Admin-tier | Credential_Dumping | Downloads screenshots taken by the (new) Snipping Tool. |
| [`spider_plus`](../modules/spider-plus.md) | Low-priv | Credential_Dumping | List files recursively and save a JSON share-file metadata to the 'OUTPUT_FOLDER'. See mod |
| [`spooler`](../modules/spooler.md) | Low-priv | Enumeration | Detect if print spooler is enabled or not |
| [`teams_localdb`](../modules/teams-localdb.md) | Admin-tier | Credential_Dumping | Retrieves the cleartext ssoauthcookie from the local Microsoft Teams database |
| [`test_connection`](../modules/test-connection.md) | Admin-tier | Enumeration | Pings a host |
| [`timeroast`](../modules/timeroast.md) | Low-priv | Privilege_Escalation | Timeroasting exploits Windows NTP authentication to request password hashes of any compute |
| [`uac`](../modules/uac.md) | Admin-tier | Enumeration | Checks UAC status |
| [`veeam`](../modules/veeam.md) | Admin-tier | Credential_Dumping | Extracts credentials from local Veeam SQL Database |
| [`vnc`](../modules/vnc.md) | Admin-tier | Credential_Dumping | Loot Passwords from VNC server and client configurations |
| [`wam`](../modules/wam.md) | Admin-tier | Credential_Dumping | Dump access token from Token Broker Cache. More info here https://blog.xpnsec.com/wam-bam/ |
| [`wcc`](../modules/wcc.md) | Admin-tier | Enumeration | Check various security configuration items on Windows machines |
| [`wdigest`](../modules/wdigest.md) | Admin-tier | Credential_Dumping | Creates/Deletes the 'UseLogonCredential' registry key enabling WDigest cred dumping on Win |
| [`web_delivery`](../modules/web-delivery.md) | Admin-tier | Privilege_Escalation | Kicks off a Metasploit Payload using the exploit/multi/script/web_delivery module |
| [`webdav`](../modules/webdav.md) | Low-priv | Enumeration | Checks whether the WebClient service is running on the target |
| [`wifi`](../modules/wifi.md) | Admin-tier | Credential_Dumping | Get key of all wireless interfaces |
| [`winscp`](../modules/winscp.md) | Admin-tier | Credential_Dumping | Looks for WinSCP.ini files in the registry and default locations and tries to extract cred |
| [`zerologon`](../modules/zerologon.md) | Low-priv | Enumeration | Module to check if the DC is vulnerable to Zerologon aka CVE-2020-1472 |

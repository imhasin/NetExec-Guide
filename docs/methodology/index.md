# Methodology / kill-chain view

The same module set as the [protocol reference](../protocols/index.md), reorganized around the question you actually have in the field: **what do I already have, and what does that let me run next?** First split by situation (what you have), then by phase (what the module is for). Every entry explains why you'd reach for it, not just what it's called.

- [You have no credential yet](#you-have-no-credential-yet)
- [You have a valid credential (domain or local, non-admin)](#you-have-a-valid-credential-domain-or-local-non-admin)
- [You have admin-level access](#you-have-admin-level-access)

## You have no credential yet

Nothing authenticated yet. These either need no credential at all, or only check for a vulnerability/misconfiguration pre-auth. Run these first on any new target — some of them (`gpp_password`, `timeroast`, `zerologon`) can hand you a credential outright.

### Discovery (no credential yet)

**[`test_connection`](../modules/test-connection.md)** (`smb`, `mssql`)

> Quick reachability check before running heavier modules against a host. *(produces: host-info)*

### Vulnerability checks

**[`ms17-010`](../modules/ms17-010.md)** (`smb`)

> Checks EternalBlue (MS17-010) exposure; combine with a dedicated exploit, not included here. *(produces: vuln-status)*

**[`mssql_cbt`](../modules/mssql-cbt.md)** (`mssql`)

> Checks whether Channel Binding (EPA) is enabled, relevant for NTLM relay to MSSQL. *(produces: vuln-status)*

**[`smbghost`](../modules/smbghost.md)** (`smb`)

> Checks SMBGhost (CVE-2020-0796) exposure via SMB 3.1.1 compression support. *(produces: vuln-status)*

**[`zerologon`](../modules/zerologon.md)** (`smb`, `wmi`)

> Checks CVE-2020-1472 exposure. Treat exploitation as a one-way, high-impact action. *(produces: vuln-status)*

### Credential access / looting

**[`timeroast`](../modules/timeroast.md)** (`smb`)

> Harvests crackable hashes for computer/trust accounts via NTP authentication, without any AD credential. *(produces: hashes)*


## You have a valid credential (domain or local, non-admin)

Any domain or local account, no admin rights. Most of what you can do here is read-only recon and looting of secrets that were left somewhere a regular user can reach. A few modules need something more specific on top of a credential (a writable share, a SQL login, a coercion listener) — that extra requirement is called out on each one.

### Vulnerability checks

**[`badsuccessor`](../modules/badsuccessor.md)** (`ldap`)

> Checks for the dMSA (delegated Managed Service Account) condition behind the BadSuccessor issue by reviewing permissions on OUs. *(produces: vuln-status)*

**[`coerce_plus`](../modules/coerce-plus.md)** (`smb`) — needs **a listener you control (for coercion)** on top of this

> Without LISTENER it only checks whether coercion RPC interfaces are reachable; with ALWAYS and a LISTENER it actually triggers them. *(produces: vuln-status, ntlm-auth-capture)*

**[`nopac`](../modules/nopac.md)** (`smb`)

> Checks for the sAMAccountName spoofing issue (CVE-2021-42278/42287, noPac). *(produces: vuln-status)*

**[`ntlmsign`](../modules/ntlmsign.md)** (`smb`, `ldap`)

> Tests whether NTLM signing is actually enforced on the target (KB5135557 / ServerRequireNtlmSign), beyond what SMB negotiation reports. *(produces: vuln-status)*

**[`printnightmare`](../modules/printnightmare.md)** (`smb`)

> Checks PrintNightmare (CVE-2021-1675/34527) exposure. *(produces: vuln-status)*

**[`reauth_swap`](../modules/reauth-swap.md)** (`smb`) — needs **a second account to test with** on top of this

> Checks whether SMB signing enforcement can be bypassed by swapping the authenticated user mid-session. *(produces: vuln-status)*

**[`remove-mic`](../modules/remove-mic.md)** (`smb`)

> Checks CVE-2019-1040 (NTLM MIC removal relay) exposure. *(produces: vuln-status)*

**[`webdav`](../modules/webdav.md)** (`smb`)

> WebClient running is a prerequisite for several WebDAV-based coercion/relay tricks. *(produces: vuln-status)*

### Enumeration (have a valid credential)

**[`adcs`](../modules/adcs.md)** (`ldap`)

> First step of the AD CS workflow. Lists enrollment services (CAs) and template names, which feed later template review. *(produces: domain-info)*

**[`certipy-find`](../modules/certipy-find.md)** (`ldap`)

> Wraps Certipy's find logic inside nxc. By default only vulnerable templates are shown; options export text/csv/json. *(produces: domain-info, files)*

**[`daclread`](../modules/daclread.md)** (`ldap`)

> Reads and can back up the DACL of an AD object. Useful for spotting ACL-based paths (GenericAll, WriteDacl, etc.) on a specific target or principal. *(produces: domain-info, files)*

**[`dns-nonsecure`](../modules/dns-nonsecure.md)** (`ldap`)

> Finds AD-integrated DNS zones allowing nonsecure dynamic updates. *(produces: domain-info)*

**[`dump-computers`](../modules/dump-computers.md)** (`ldap`)

> Lists FQDN and operating system of all computer objects; good for building target lists. *(produces: host-info)*

**[`entra-id`](../modules/entra-id.md)** (`ldap`)

> Finds the Entra ID (Azure AD Connect) sync server so it can be targeted with the msol module. *(produces: host-info)*

**[`enum_av`](../modules/enum-av.md)** (`smb`)

> Identifies installed AV/EDR products — run this before choosing a credential-dumping module to pick an opsec-safe path. *(produces: host-info)*

**[`enum_ca`](../modules/enum-ca.md)** (`smb`)

> Finds ADCS Certificate Authorities over SMB/RPC rather than LDAP; complements adcs. *(produces: host-info)*

**[`enum_cve`](../modules/enum-cve.md)** (`smb`)

> Flags common exploitable CVEs from OS version/UBR; good first-touch triage module. *(produces: host-info)*

**[`enum_impersonate`](../modules/enum-impersonate.md)** (`mssql`) — needs **a SQL login** on top of this

> Lists logins that can be impersonated (IMPERSONATE permission). *(produces: domain-info)*

**[`enum_links`](../modules/enum-links.md)** (`mssql`) — needs **a SQL login** on top of this

> Lists linked servers and how their logins are mapped. *(produces: domain-info)*

**[`enum_logins`](../modules/enum-logins.md)** (`mssql`) — needs **a SQL login** on top of this

> Lists SQL, domain and local logins on the instance. *(produces: domain-info)*

**[`find-computer`](../modules/find-computer.md)** (`ldap`)

> Searches computer objects by text. *(produces: host-info)*

**[`get-network`](../modules/get-network.md)** (`ldap`)

> Dumps DNS records and IPs from AD-integrated DNS. *(produces: host-info)*

**[`get-scriptpath`](../modules/get-scriptpath.md)** (`ldap`)

> Lists users' scriptPath logon script attribute; scripts on writable shares are a modification target. *(produces: domain-info)*

**[`gpp_privileges`](../modules/gpp-privileges.md)** (`smb`)

> Extracts restricted-group/privilege GPO settings, useful for finding who was granted local admin via GPO. *(produces: domain-info)*

**[`groupmembership`](../modules/groupmembership.md)** (`ldap`)

> Shows the groups a user belongs to. *(produces: domain-info)*

**[`ioxidresolver`](../modules/ioxidresolver.md)** (`smb`, `wmi`)

> Finds additional network interfaces of a host via the DCOM OXID resolver, useful for multi-homed pivot discovery. *(produces: host-info)*

**[`maq`](../modules/maq.md)** (`ldap`)

> Reads ms-DS-MachineAccountQuota and related privilege settings that decide whether add-computer will work. *(produces: domain-info)*

**[`obsolete`](../modules/obsolete.md)** (`ldap`)

> Lists computer objects running obsolete operating systems. *(produces: host-info)*

**[`sccm`](../modules/sccm.md)** (`ldap`)

> Locates SCCM/MECM infrastructure (site servers, management points) through the System Management container. *(produces: host-info)*

**[`spider_plus`](../modules/spider-plus.md)** (`smb`)

> Best first pass for share-content recon; produces a JSON manifest of files you can later target with --get-file. *(produces: files)*

**[`spooler`](../modules/spooler.md)** (`smb`, `wmi`)

> Flags whether the Print Spooler is running, a prerequisite for several coercion attacks (PrinterBug). *(produces: host-info)*

**[`subnets`](../modules/subnets.md)** (`ldap`)

> Lists AD Sites and Subnets, useful for scoping internal ranges. *(produces: domain-info)*

**[`tombstone`](../modules/tombstone.md)** (`ldap`)

> Query, restore or delete objects in the Deleted Objects container. *(produces: domain-info)*

**[`whoami`](../modules/whoami.md)** (`ldap`)

> Shows details of a given user (groups, flags, attributes). *(produces: domain-info)*

### Credential access / looting

**[`aws-credentials`](../modules/aws-credentials.md)** (`ssh`, `smb`, `winrm`)

> Searches default AWS CLI/SDK credential file locations on Linux and Windows. *(produces: cleartext-creds, files)*

**[`get-desc-users`](../modules/get-desc-users.md)** (`ldap`)

> Dumps user description attributes, which sometimes contain passwords. See also user-desc for a more configurable version. *(produces: cleartext-creds)*

**[`get-info-users`](../modules/get-info-users.md)** (`ldap`)

> Dumps the info attribute of users, which sometimes holds passwords. *(produces: cleartext-creds)*

**[`get-unixUserPassword`](../modules/get-unixuserpassword.md)** (`ldap`)

> Reads unixUserPassword for all users. *(produces: cleartext-creds, hashes)*

**[`get-userPassword`](../modules/get-userpassword.md)** (`ldap`)

> Reads userPassword for all users. *(produces: cleartext-creds, hashes)*

**[`gpp_autologin`](../modules/gpp-autologin.md)** (`smb`)

> Classic GPP autologon credential extraction from SYSVOL. *(produces: cleartext-creds)*

**[`gpp_password`](../modules/gpp-password.md)** (`smb`)

> The classic cPassword GPP extraction (MS14-025). Always run this against a DC early. *(produces: cleartext-creds)*

**[`laps`](../modules/laps.md)** (`ldap`) — needs **read rights on LAPS attributes** on top of this

> Reads every LAPS password the current account is allowed to read. Plain LAPS and Windows LAPS are both handled. *(produces: cleartext-creds)*

**[`mssql_dumper`](../modules/mssql-dumper.md)** (`mssql`) — needs **a SQL login** on top of this

> Searches all databases for sensitive data using presets, regex or LIKE patterns. *(produces: cleartext-creds, files)*

**[`slinky`](../modules/slinky.md)** (`smb`) — needs **write access to a share** on top of this

> Lighter-weight sibling of drop-sc/drop-library-ms/scuffy for coercing NTLM auth via share icon rendering. Not in the official wiki — found by reading nxc/modules/slinky.py directly. *(produces: ntlm-auth-capture)*

**[`user-desc`](../modules/user-desc.md)** (`ldap`)

> Configurable description search (filters, keyword lists) for secrets left in user descriptions. *(produces: cleartext-creds)*

### Privilege escalation / abuse

**[`add-computer`](../modules/add-computer.md)** (`smb`, `ldap`) — needs **available Machine Account Quota** on top of this

> Creates a machine account you control, a building block for RBCD and relay-based chains. Check MAQ first with the maq module. *(produces: config-change, cleartext-creds)*

**[`change-password`](../modules/change-password.md)** (`smb`)

> Change or reset a user's password through SAMR/Kerberos. *(produces: config-change)*

**[`drop-library-ms`](../modules/drop-library-ms.md)** (`smb`) — needs **write access to a share** on top of this

> Leaves a .library-ms file whose icon points to your listener, capturing NTLMv2 when a victim interacts with the share. *(produces: ntlm-auth-capture)*

**[`drop-sc`](../modules/drop-sc.md)** (`smb`) — needs **write access to a share** on top of this

> Same coercion idea as drop-library-ms but with searchConnector-ms. *(produces: ntlm-auth-capture)*

**[`link_enable_cmdshell`](../modules/link-enable-cmdshell.md)** (`mssql`) — needs **a SQL login, a linked SQL server** on top of this

> Remote equivalent of enable_cmdshell. *(produces: config-change)*

**[`modify-group`](../modules/modify-group.md)** (`smb`, `ldap`) — needs **write rights on a group** on top of this

> Adds or removes a user or computer from a group via SAMR (SMB) or LDAP. Needs write rights on the group. *(produces: config-change)*

**[`mssql_coerce`](../modules/mssql-coerce.md)** (`mssql`) — needs **a SQL login, a listener you control (for coercion)** on top of this

> SQL-based coercion of the service account's NTLM authentication. *(produces: ntlm-auth-capture)*

**[`mssql_priv`](../modules/mssql-priv.md)** (`mssql`) — needs **a SQL login** on top of this

> Enumerate (ACTION=enum_priv) and exploit (privesc/rollback) MSSQL privilege paths such as impersonation and ownership chains. *(produces: config-change)*

**[`pre2k`](../modules/pre2k.md)** (`ldap`)

> Finds pre-created computer accounts whose password is predictable (lowercase hostname) and requests TGTs for them. *(produces: tickets, cleartext-creds)*

**[`raisechild`](../modules/raisechild.md)** (`ldap`) — needs **admin on a child domain** on top of this

> Child-to-parent domain compromise through trust abuse (equivalent to Impacket raiseChild). Requires admin on the child domain. *(produces: tickets, hashes)*

**[`resetnightmare`](../modules/resetnightmare.md)** (`ldap`)

> Exploits the issue tracked as CVE-2026-27912 (Kerberos change-password handling) to reset a target account's password. Lab-test before use; only run against systems you are authorized to test. *(produces: config-change)*

**[`scuffy`](../modules/scuffy.md)** (`smb`) — needs **write access to a share** on top of this

> Legacy .scf icon-coercion module, same family as slinky/drop-sc. *(produces: ntlm-auth-capture)*

**[`shadow-creds`](../modules/shadow-creds.md)** (`ldap`) — needs **write rights on msDS-KeyCredentialLink** on top of this

> Manage Shadow Credentials on a user or computer. Backup/revert exist so the original attribute value can be restored. *(produces: config-change, tickets)*

### Execution / shells

**[`exec_on_link`](../modules/exec-on-link.md)** (`mssql`) — needs **a SQL login, a linked SQL server** on top of this

> Pivot through linked servers. *(produces: shell)*

**[`link_xpcmd`](../modules/link-xpcmd.md)** (`mssql`) — needs **a SQL login, a linked SQL server** on top of this

> Run OS commands on a linked SQL server. *(produces: shell)*


## You have admin-level access

Local admin on the target, admin on a DC, SQL sysadmin, or Backup Operator membership. This is where lsass/NTDS dumping, service exec and most privilege-abuse modules live. Prefer the quieter options (`masky`, `dpapi_hash`) over the loud ones (`procdump`, `nanodump`) when opsec matters — `enum_av` tells you what's watching before you choose.

### Vulnerability checks

**[`ntlmv1`](../modules/ntlmv1.md)** (`smb`)

> Flags hosts with LmCompatibilityLevel < 3 (NTLMv1 enabled), a relay/crack target. *(produces: vuln-status)*

### Enumeration (have a valid credential)

**[`bitlocker`](../modules/bitlocker.md)** (`smb`, `wmi`)

> Reports BitLocker protection status per volume. *(produces: host-info)*

**[`enum_dns`](../modules/enum-dns.md)** (`smb`, `wmi`)

> Dumps DNS records via WMI on an AD-integrated DNS server; needs admin. *(produces: host-info)*

**[`enum_interfaces`](../modules/enum-interfaces.md)** (`smb`)

> Lists network interfaces/IP configuration, useful for pivot planning. *(produces: host-info)*

**[`get_netconnections`](../modules/get-netconnections.md)** (`smb`, `wmi`)

> Lists active network connections, an alternative to netstat without a shell. *(produces: host-info)*

**[`hyperv-host`](../modules/hyperv-host.md)** (`smb`)

> Identifies the Hyper-V host of a VM, useful for finding hypervisor targets. *(produces: host-info)*

**[`install_elevated`](../modules/install-elevated.md)** (`smb`)

> Checks AlwaysInstallElevated, a classic local-privesc misconfiguration, remotely across many hosts at once. *(produces: host-info)*

**[`keepass_discover`](../modules/keepass-discover.md)** (`smb`)

> Finds KeePass installs/config/db files as a precursor to keepass_trigger. *(produces: host-info, files)*

**[`lockscreendoors`](../modules/lockscreendoors.md)** (`smb`)

> Detects lock-screen backdoors (sticky-keys style persistence) by checking replaced accessibility binaries. *(produces: host-info)*

**[`onelogon`](../modules/onelogon.md)** (`smb`)

> Finds machine accounts vulnerable to the OneLogon GPO misconfiguration. *(produces: host-info)*

**[`presence`](../modules/presence.md)** (`smb`)

> Finds where Domain/Enterprise Admins have sessions, useful for hunting a path to a DA session to dump. *(produces: host-info)*

**[`reg-query`](../modules/reg-query.md)** (`smb`)

> General-purpose remote registry query/delete tool. *(produces: host-info)*

**[`runasppl`](../modules/runasppl.md)** (`smb`)

> Checks whether RunAsPPL (LSA protection) is enabled, which affects whether lsass-dump modules will work. *(produces: host-info)*

**[`sccm-recon6`](../modules/sccm-recon6.md)** (`smb`)

> Identifies SCCM Distribution Points / Primary Site Servers via registry (SCCM RECON-6 technique). *(produces: host-info)*

**[`uac`](../modules/uac.md)** (`smb`)

> Reports the UAC configuration of a host. *(produces: host-info)*

**[`wcc`](../modules/wcc.md)** (`smb`)

> Batches a set of common Windows hardening checks (similar to a mini security baseline) in one pass. *(produces: host-info, files)*

### Credential access / looting

**[`dpapi_hash`](../modules/dpapi-hash.md)** (`smb`, `wmi`, `winrm`, `mssql`)

> Extracts DPAPI masterkey hashes for offline cracking (feeds secretsdump-style DPAPI decryption). *(produces: hashes)*

**[`eventlog_creds`](../modules/eventlog-creds.md)** (`smb`)

> Scans event IDs 4688/Sysmon process-creation for passwords passed on the command line. *(produces: cleartext-creds)*

**[`handlekatz`](../modules/handlekatz.md)** (`smb`)

> lsass-dump via handle duplication, avoiding a direct process-open on lsass. *(produces: hashes, files)*

**[`iis`](../modules/iis.md)** (`smb`)

> Reads IIS application pool identity passwords from configuration. *(produces: cleartext-creds)*

**[`keepass_trigger`](../modules/keepass-trigger.md)** (`smb`) — needs **KeePass running on the target** on top of this

> Exports the KeePass DB in cleartext by planting an export trigger. *(produces: cleartext-creds)*

**[`lsassy`](../modules/lsassy.md)** (`smb`)

> The most common lsass-dump-and-parse module; pick METHOD to dodge specific EDR signatures. *(produces: hashes)*

**[`masky`](../modules/masky.md)** (`smb`) — needs **a usable ADCS enrollment template** on top of this

> Gets a user's NT hash via an ADCS certificate instead of touching lsass — much quieter than lsassy/procdump. *(produces: cleartext-creds)*

**[`mobaxterm`](../modules/mobaxterm.md)** (`smb`, `wmi`, `winrm`, `mssql`)

> Extracts saved MobaXterm session passwords. *(produces: cleartext-creds)*

**[`mremoteng`](../modules/mremoteng.md)** (`smb`, `wmi`, `winrm`, `mssql`)

> Extracts and decrypts mRemoteNG saved connection passwords. *(produces: cleartext-creds)*

**[`msol`](../modules/msol.md)** (`smb`)

> Recovers the MSOL/Entra Connect sync account's cleartext password, which usually has DCSync rights. *(produces: cleartext-creds)*

**[`nanodump`](../modules/nanodump.md)** (`smb`, `mssql`)

> Alternative lsass-dump method to lsassy/procdump when those are signatured. *(produces: hashes)*

**[`notepad`](../modules/notepad.md)** (`smb`)

> Recovers unsaved Notepad content left in tab-state binary files. *(produces: files)*

**[`notepad++`](../modules/notepad.md)** (`smb`)

> Same idea as notepad, for Notepad++'s unsaved-file cache. *(produces: files)*

**[`ntds-dump-raw`](../modules/ntds-dump-raw.md)** (`smb`, `wmi`, `winrm`) — needs **admin specifically on a DC** on top of this

> Use when vss/drsuapi NTDS dumping is blocked or monitored. *(produces: ntds)*

**[`ntdsutil`](../modules/ntdsutil.md)** (`smb`) — needs **admin specifically on a DC** on top of this

> NTDS dump using the built-in ntdsutil IFM method as an alternative to --ntds. *(produces: ntds)*

**[`powershell_history`](../modules/powershell-history.md)** (`smb`)

> Looks for secrets typed into PowerShell by past interactive sessions. *(produces: cleartext-creds, files)*

**[`procdump`](../modules/procdump.md)** (`smb`)

> Classic lsass dump via Sysinternals procdump + pypykatz parsing. *(produces: hashes)*

**[`putty`](../modules/putty.md)** (`smb`)

> Finds PuTTY-saved SSH private keys. *(produces: files)*

**[`rclone`](../modules/rclone.md)** (`smb`)

> Common exfil-tool config credential recovery. *(produces: cleartext-creds)*

**[`rdcman`](../modules/rdcman.md)** (`smb`, `wmi`, `winrm`, `mssql`)

> Extracts Sysinternals RDCMan saved RDP credentials. *(produces: cleartext-creds)*

**[`recent_files`](../modules/recent-files.md)** (`smb`)

> Quick loot pass for interesting recently-touched files. *(produces: files)*

**[`recyclebin`](../modules/recyclebin.md)** (`smb`)

> Looks for sensitive deleted-but-recoverable files. *(produces: files)*

**[`reg-winlogon`](../modules/reg-winlogon.md)** (`smb`)

> Reads DefaultUserName/DefaultPassword autologon credentials from the registry. *(produces: cleartext-creds)*

**[`security-questions`](../modules/security-questions.md)** (`smb`)

> Retrieves Windows security question answers, sometimes reused as passwords. *(produces: cleartext-creds)*

**[`snipped`](../modules/snipped.md)** (`smb`)

> Recovers recent screenshots that may contain sensitive on-screen data. *(produces: files)*

**[`teams_localdb`](../modules/teams-localdb.md)** (`smb`)

> Pulls the Teams SSO auth cookie, which can be reused to access Teams/Graph as the user. *(produces: cleartext-creds)*

**[`veeam`](../modules/veeam.md)** (`smb`)

> Veeam backup server credentials are frequently domain admin — high-value target when present. *(produces: cleartext-creds)*

**[`vnc`](../modules/vnc.md)** (`smb`, `wmi`, `winrm`)

> Recovers VNC passwords (weakly obfuscated DES) from common VNC implementations. *(produces: cleartext-creds)*

**[`wam`](../modules/wam.md)** (`smb`, `wmi`, `winrm`, `mssql`)

> Extracts cached Azure AD / Entra ID tokens left by Windows Account Manager. *(produces: cleartext-creds, tickets)*

**[`wifi`](../modules/wifi.md)** (`smb`, `wmi`, `winrm`, `mssql`)

> Pulls saved Wi-Fi PSKs from a host, useful when pivoting toward physical/network access. *(produces: cleartext-creds)*

**[`winscp`](../modules/winscp.md)** (`smb`)

> Decodes WinSCP saved site passwords. *(produces: cleartext-creds)*

### Privilege escalation / abuse

**[`backup_operator`](../modules/backup-operator.md)** (`smb`)

> Abuses Backup Operators group membership to dump the SAM/NTDS without full local admin. *(produces: ntds, hashes)*

**[`enable_cmdshell`](../modules/enable-cmdshell.md)** (`mssql`)

> Enables or disables xp_cmdshell so that -x works. *(produces: config-change)*

**[`hash_spider`](../modules/hash-spider.md)** (`smb`) — needs **a BloodHound dataset already collected** on top of this

> Chains lsass dumping across a BloodHound-derived local-admin graph to spread laterally from one hash. *(produces: hashes)*

**[`impersonate`](../modules/impersonate.md)** (`smb`)

> Lists logged-on users' tokens and lets you run a command as one of them. *(produces: shell)*

**[`rdp`](../modules/rdp.md)** (`smb`, `wmi`)

> Enables/disables RDP remotely so you can RDP into a host that normally has it off. *(produces: config-change)*

**[`remote-uac`](../modules/remote-uac.md)** (`smb`)

> Enable/disable remote UAC restrictions, which affects whether local admin accounts can be used remotely. *(produces: config-change)*

**[`shadowrdp`](../modules/shadowrdp.md)** (`smb`)

> Toggle RDP Shadow so another logged-on user's session can be viewed/controlled. *(produces: config-change)*

**[`wdigest`](../modules/wdigest.md)** (`smb`)

> Flip WDigest on to make future logons leave a crackable cleartext password in lsass. *(produces: config-change)*

### Execution / shells

**[`empire_exec`](../modules/empire-exec.md)** (`smb`, `mssql`) — needs **an Empire listener** on top of this

> Executes an Empire C2 launcher via WMI/service exec. *(produces: shell)*

**[`met_inject`](../modules/met-inject.md)** (`smb`, `mssql`) — needs **a Metasploit handler** on top of this

> Gets a Meterpreter session without dropping a file to disk. *(produces: shell)*

**[`pi`](../modules/pi.md)** (`smb`)

> Runs a command as a specific logged-on user via process injection — alternative to impersonate for targeting one PID. *(produces: shell)*

**[`schtask_as`](../modules/schtask-as.md)** (`smb`)

> Runs a command as another logged-on user via a scheduled task, an alternative to impersonate/pi. *(produces: shell)*

**[`web_delivery`](../modules/web-delivery.md)** (`smb`, `mssql`) — needs **a Metasploit handler** on top of this

> One-liner style Metasploit shell delivery through nxc's exec mechanism. *(produces: shell)*


# Methodology / kill-chain view

Modules grouped by what you need before you can run them, and what stage of an engagement they fit. Within each phase, start from the top.

## Discovery (no credential yet)

| Module | Protocols | Requires | Produces |
|---|---|---|---|
| [`test_connection`](../modules/test-connection.md) | smb, mssql | none | host-info |

## Vulnerability checks

| Module | Protocols | Requires | Produces |
|---|---|---|---|
| [`badsuccessor`](../modules/badsuccessor.md) | ldap | valid-cred | vuln-status |
| [`coerce_plus`](../modules/coerce-plus.md) | smb | valid-cred, listener | vuln-status, ntlm-auth-capture |
| [`ms17-010`](../modules/ms17-010.md) | smb | none | vuln-status |
| [`mssql_cbt`](../modules/mssql-cbt.md) | mssql | none | vuln-status |
| [`nopac`](../modules/nopac.md) | smb | valid-cred | vuln-status |
| [`ntlmsign`](../modules/ntlmsign.md) | smb, ldap | valid-cred | vuln-status |
| [`ntlmv1`](../modules/ntlmv1.md) | smb | admin-cred | vuln-status |
| [`printnightmare`](../modules/printnightmare.md) | smb | valid-cred | vuln-status |
| [`reauth_swap`](../modules/reauth-swap.md) | smb | valid-cred, second-account | vuln-status |
| [`remove-mic`](../modules/remove-mic.md) | smb | valid-cred | vuln-status |
| [`smbghost`](../modules/smbghost.md) | smb | none | vuln-status |
| [`webdav`](../modules/webdav.md) | smb | valid-cred | vuln-status |
| [`zerologon`](../modules/zerologon.md) | smb, wmi | none | vuln-status |

## Enumeration (have a valid credential)

| Module | Protocols | Requires | Produces |
|---|---|---|---|
| [`adcs`](../modules/adcs.md) | ldap | valid-cred | domain-info |
| [`bitlocker`](../modules/bitlocker.md) | smb, wmi | admin-cred | host-info |
| [`certipy-find`](../modules/certipy-find.md) | ldap | valid-cred | domain-info, files |
| [`daclread`](../modules/daclread.md) | ldap | valid-cred | domain-info, files |
| [`dns-nonsecure`](../modules/dns-nonsecure.md) | ldap | valid-cred | domain-info |
| [`dump-computers`](../modules/dump-computers.md) | ldap | valid-cred | host-info |
| [`entra-id`](../modules/entra-id.md) | ldap | valid-cred | host-info |
| [`enum_av`](../modules/enum-av.md) | smb | valid-cred | host-info |
| [`enum_ca`](../modules/enum-ca.md) | smb | valid-cred | host-info |
| [`enum_cve`](../modules/enum-cve.md) | smb | valid-cred | host-info |
| [`enum_dns`](../modules/enum-dns.md) | smb, wmi | admin-cred | host-info |
| [`enum_impersonate`](../modules/enum-impersonate.md) | mssql | sql-login | domain-info |
| [`enum_interfaces`](../modules/enum-interfaces.md) | smb | admin-cred | host-info |
| [`enum_links`](../modules/enum-links.md) | mssql | sql-login | domain-info |
| [`enum_logins`](../modules/enum-logins.md) | mssql | sql-login | domain-info |
| [`find-computer`](../modules/find-computer.md) | ldap | valid-cred | host-info |
| [`get-network`](../modules/get-network.md) | ldap | valid-cred | host-info |
| [`get-scriptpath`](../modules/get-scriptpath.md) | ldap | valid-cred | domain-info |
| [`get_netconnections`](../modules/get-netconnections.md) | smb, wmi | admin-cred | host-info |
| [`gpp_privileges`](../modules/gpp-privileges.md) | smb | valid-cred | domain-info |
| [`groupmembership`](../modules/groupmembership.md) | ldap | valid-cred | domain-info |
| [`hyperv-host`](../modules/hyperv-host.md) | smb | admin-cred | host-info |
| [`install_elevated`](../modules/install-elevated.md) | smb | admin-cred | host-info |
| [`ioxidresolver`](../modules/ioxidresolver.md) | smb, wmi | valid-cred | host-info |
| [`keepass_discover`](../modules/keepass-discover.md) | smb | admin-cred | host-info, files |
| [`lockscreendoors`](../modules/lockscreendoors.md) | smb | admin-cred | host-info |
| [`maq`](../modules/maq.md) | ldap | valid-cred | domain-info |
| [`obsolete`](../modules/obsolete.md) | ldap | valid-cred | host-info |
| [`onelogon`](../modules/onelogon.md) | smb | admin-cred | host-info |
| [`presence`](../modules/presence.md) | smb | admin-cred | host-info |
| [`reg-query`](../modules/reg-query.md) | smb | admin-cred | host-info |
| [`runasppl`](../modules/runasppl.md) | smb | admin-cred | host-info |
| [`sccm`](../modules/sccm.md) | ldap | valid-cred | host-info |
| [`sccm-recon6`](../modules/sccm-recon6.md) | smb | admin-cred | host-info |
| [`spider_plus`](../modules/spider-plus.md) | smb | valid-cred | files |
| [`spooler`](../modules/spooler.md) | smb, wmi | valid-cred | host-info |
| [`subnets`](../modules/subnets.md) | ldap | valid-cred | domain-info |
| [`tombstone`](../modules/tombstone.md) | ldap | valid-cred | domain-info |
| [`uac`](../modules/uac.md) | smb | admin-cred | host-info |
| [`wcc`](../modules/wcc.md) | smb | admin-cred | host-info, files |
| [`whoami`](../modules/whoami.md) | ldap | valid-cred | domain-info |

## Credential access / looting

| Module | Protocols | Requires | Produces |
|---|---|---|---|
| [`aws-credentials`](../modules/aws-credentials.md) | ssh, smb, winrm | valid-cred | cleartext-creds, files |
| [`dpapi_hash`](../modules/dpapi-hash.md) | smb, wmi, winrm, mssql | admin-cred | hashes |
| [`eventlog_creds`](../modules/eventlog-creds.md) | smb | admin-cred | cleartext-creds |
| [`get-desc-users`](../modules/get-desc-users.md) | ldap | valid-cred | cleartext-creds |
| [`get-info-users`](../modules/get-info-users.md) | ldap | valid-cred | cleartext-creds |
| [`get-unixUserPassword`](../modules/get-unixuserpassword.md) | ldap | valid-cred | cleartext-creds, hashes |
| [`get-userPassword`](../modules/get-userpassword.md) | ldap | valid-cred | cleartext-creds, hashes |
| [`gpp_autologin`](../modules/gpp-autologin.md) | smb | valid-cred | cleartext-creds |
| [`gpp_password`](../modules/gpp-password.md) | smb | valid-cred | cleartext-creds |
| [`handlekatz`](../modules/handlekatz.md) | smb | admin-cred | hashes, files |
| [`iis`](../modules/iis.md) | smb | admin-cred | cleartext-creds |
| [`keepass_trigger`](../modules/keepass-trigger.md) | smb | admin-cred, keepass-running | cleartext-creds |
| [`laps`](../modules/laps.md) | ldap | valid-cred, laps-read-rights | cleartext-creds |
| [`lsassy`](../modules/lsassy.md) | smb | admin-cred | hashes |
| [`masky`](../modules/masky.md) | smb | admin-cred, adcs-template | cleartext-creds |
| [`mobaxterm`](../modules/mobaxterm.md) | smb, wmi, winrm, mssql | admin-cred | cleartext-creds |
| [`mremoteng`](../modules/mremoteng.md) | smb, wmi, winrm, mssql | admin-cred | cleartext-creds |
| [`msol`](../modules/msol.md) | smb | admin-cred | cleartext-creds |
| [`mssql_dumper`](../modules/mssql-dumper.md) | mssql | sql-login | cleartext-creds, files |
| [`nanodump`](../modules/nanodump.md) | smb, mssql | admin-cred | hashes |
| [`notepad`](../modules/notepad.md) | smb | admin-cred | files |
| [`notepad++`](../modules/notepad.md) | smb | admin-cred | files |
| [`ntds-dump-raw`](../modules/ntds-dump-raw.md) | smb, wmi, winrm | admin-cred-dc | ntds |
| [`ntdsutil`](../modules/ntdsutil.md) | smb | admin-cred-dc | ntds |
| [`powershell_history`](../modules/powershell-history.md) | smb | admin-cred | cleartext-creds, files |
| [`procdump`](../modules/procdump.md) | smb | admin-cred | hashes |
| [`putty`](../modules/putty.md) | smb | admin-cred | files |
| [`rclone`](../modules/rclone.md) | smb | admin-cred | cleartext-creds |
| [`rdcman`](../modules/rdcman.md) | smb, wmi, winrm, mssql | admin-cred | cleartext-creds |
| [`recent_files`](../modules/recent-files.md) | smb | admin-cred | files |
| [`recyclebin`](../modules/recyclebin.md) | smb | admin-cred | files |
| [`reg-winlogon`](../modules/reg-winlogon.md) | smb | admin-cred | cleartext-creds |
| [`security-questions`](../modules/security-questions.md) | smb | admin-cred | cleartext-creds |
| [`slinky`](../modules/slinky.md) | smb | share-write | ntlm-auth-capture |
| [`snipped`](../modules/snipped.md) | smb | admin-cred | files |
| [`teams_localdb`](../modules/teams-localdb.md) | smb | admin-cred | cleartext-creds |
| [`timeroast`](../modules/timeroast.md) | smb | none | hashes |
| [`user-desc`](../modules/user-desc.md) | ldap | valid-cred | cleartext-creds |
| [`veeam`](../modules/veeam.md) | smb | admin-cred | cleartext-creds |
| [`vnc`](../modules/vnc.md) | smb, wmi, winrm | admin-cred | cleartext-creds |
| [`wam`](../modules/wam.md) | smb, wmi, winrm, mssql | admin-cred | cleartext-creds, tickets |
| [`wifi`](../modules/wifi.md) | smb, wmi, winrm, mssql | admin-cred | cleartext-creds |
| [`winscp`](../modules/winscp.md) | smb | admin-cred | cleartext-creds |

## Privilege escalation / abuse

| Module | Protocols | Requires | Produces |
|---|---|---|---|
| [`add-computer`](../modules/add-computer.md) | smb, ldap | valid-cred, machine-account-quota | config-change, cleartext-creds |
| [`backup_operator`](../modules/backup-operator.md) | smb | valid-cred, backup-operator-member | ntds, hashes |
| [`change-password`](../modules/change-password.md) | smb | valid-cred | config-change |
| [`drop-library-ms`](../modules/drop-library-ms.md) | smb | share-write | ntlm-auth-capture |
| [`drop-sc`](../modules/drop-sc.md) | smb | share-write | ntlm-auth-capture |
| [`enable_cmdshell`](../modules/enable-cmdshell.md) | mssql | sql-sysadmin | config-change |
| [`hash_spider`](../modules/hash-spider.md) | smb | admin-cred, bloodhound-data | hashes |
| [`impersonate`](../modules/impersonate.md) | smb | admin-cred | shell |
| [`link_enable_cmdshell`](../modules/link-enable-cmdshell.md) | mssql | sql-login, linked-server | config-change |
| [`modify-group`](../modules/modify-group.md) | smb, ldap | valid-cred, group-write-rights | config-change |
| [`mssql_coerce`](../modules/mssql-coerce.md) | mssql | sql-login, listener | ntlm-auth-capture |
| [`mssql_priv`](../modules/mssql-priv.md) | mssql | sql-login | config-change |
| [`pre2k`](../modules/pre2k.md) | ldap | valid-cred | tickets, cleartext-creds |
| [`raisechild`](../modules/raisechild.md) | ldap | domain-admin-child | tickets, hashes |
| [`rdp`](../modules/rdp.md) | smb, wmi | admin-cred | config-change |
| [`remote-uac`](../modules/remote-uac.md) | smb | admin-cred | config-change |
| [`resetnightmare`](../modules/resetnightmare.md) | ldap | valid-cred | config-change |
| [`scuffy`](../modules/scuffy.md) | smb | share-write | ntlm-auth-capture |
| [`shadow-creds`](../modules/shadow-creds.md) | ldap | valid-cred, write-msds-keycredentiallink | config-change, tickets |
| [`shadowrdp`](../modules/shadowrdp.md) | smb | admin-cred | config-change |
| [`wdigest`](../modules/wdigest.md) | smb | admin-cred | config-change |

## Execution / shells

| Module | Protocols | Requires | Produces |
|---|---|---|---|
| [`empire_exec`](../modules/empire-exec.md) | smb, mssql | admin-cred, empire-listener | shell |
| [`exec_on_link`](../modules/exec-on-link.md) | mssql | sql-login, linked-server | shell |
| [`link_xpcmd`](../modules/link-xpcmd.md) | mssql | sql-login, linked-server | shell |
| [`met_inject`](../modules/met-inject.md) | smb, mssql | admin-cred, metasploit-listener | shell |
| [`pi`](../modules/pi.md) | smb | admin-cred | shell |
| [`schtask_as`](../modules/schtask-as.md) | smb | admin-cred | shell |
| [`web_delivery`](../modules/web-delivery.md) | smb, mssql | admin-cred, metasploit-handler | shell |

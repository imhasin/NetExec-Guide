# MSSQL protocol

!!! abstract "Role in an engagement"

    Credential spraying and lateral movement through SQL Server instances, including linked-server pivoting.

<div class="grid cards" markdown>

-   __[`test_connection`](../modules/test-connection.md)__

    Pings a host

-   __[`enum_logins`](../modules/enum-logins.md)__

    Enumerate SQL Server logins (SQL, Domain, Local users)

</div>

!!! tip "Notes"

    xp_cmdshell-based exec (-x), linked-server hopping (exec_on_link/link_xpcmd), 22 modules. SQL Server often carries a local sysadmin login distinct from AD (classically sa) — spray local accounts separately with --local-auth; -x auto-toggles xp_cmdshell around the command, so the enable_cmdshell module is only needed for deliberate manual on/off control.

## Modules on this protocol

22 module(s). Click a column header to sort.

| Module | Tier | Phase | Produces | Description |
|---|---|---|---|---|
| [`test_connection`](../modules/test-connection.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-discovery">Discovery</span> | <span class="nxc-badge nb-prod">host info</span> | Pings a host |
| [`mssql_cbt`](../modules/mssql-cbt.md) | <span class="nxc-badge nb-none">No cred</span> | <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> | <span class="nxc-badge nb-prod">vuln status</span> | Checks whether Channel Binding is enabled on the MSSQL database |
| [`enum_impersonate`](../modules/enum-impersonate.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">domain info</span> | Enumerate users with impersonation privileges |
| [`enum_links`](../modules/enum-links.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">domain info</span> | Enumerate linked SQL Servers and their login configurations. |
| [`enum_logins`](../modules/enum-logins.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">domain info</span> | Enumerate SQL Server logins (SQL, Domain, Local users) |
| [`dpapi_hash`](../modules/dpapi-hash.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">hashes</span> | Remotely dump Dpapi hash based on masterkeys |
| [`mobaxterm`](../modules/mobaxterm.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Remotely dump MobaXterm credentials via RemoteRegistry or NTUSER.dat export |
| [`mremoteng`](../modules/mremoteng.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Dump mRemoteNG Passwords in AppData and in Desktop / Documents folders (digging… |
| [`mssql_dumper`](../modules/mssql-dumper.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod">files</span> | Search for Sensitive Data across all databases |
| [`nanodump`](../modules/nanodump.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">hashes</span> | Get lsass dump using nanodump and parse the result with pypykatz |
| [`rdcman`](../modules/rdcman.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Remotely dump Remote Desktop Connection Manager (sysinternals) credentials |
| [`wam`](../modules/wam.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod-hot">tickets</span> | Dump access token from Token Broker Cache. More info here… |
| [`wifi`](../modules/wifi.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Get key of all wireless interfaces |
| [`enable_cmdshell`](../modules/enable-cmdshell.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod">config change</span> | Enable or disable xp_cmdshell in MSSQL Server |
| [`link_enable_cmdshell`](../modules/link-enable-cmdshell.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod">config change</span> | Enable or disable xp_cmdshell on a linked MSSQL server |
| [`mssql_coerce`](../modules/mssql-coerce.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod-hot">NTLM capture</span> | Execute SQL commands To interact with a specified LISTENER for… |
| [`mssql_priv`](../modules/mssql-priv.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod">config change</span> | Enumerate and exploit MSSQL privileges |
| [`empire_exec`](../modules/empire-exec.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-execution">Execution</span> | <span class="nxc-badge nb-prod-hot">shell</span> | Uses Empire's RESTful API to generate a launcher for the specified listener and… |
| [`exec_on_link`](../modules/exec-on-link.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-execution">Execution</span> | <span class="nxc-badge nb-prod-hot">shell</span> | Execute commands on a SQL Server linked server |
| [`link_xpcmd`](../modules/link-xpcmd.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-execution">Execution</span> | <span class="nxc-badge nb-prod-hot">shell</span> | Run xp_cmdshell commands on a linked SQL server |
| [`met_inject`](../modules/met-inject.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-execution">Execution</span> | <span class="nxc-badge nb-prod-hot">shell</span> | Downloads the Meterpreter stager and injects it into memory |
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
| `--no-output` | do not retrieve command output |  |
| `-x` | execute the specified command |  |
| `-X` | execute the specified PowerShell command |  |

??? info "Credential Gathering"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--sam` | dump SAM hashes from target systems |  |
    | `--lsa` | dump LSA secrets from target systems |  |
    | `--dpapi` | dump DPAPI secrets from target systems, can dump cookies if you add 'cookies', will not dump SYSTEM dpapi if you add nosystem | choices: cookies, nosystem |
    | `--mkfile` | DPAPI option. File with masterkeys in form of {GUID}:SHA1 |  |
    | `--pvk` | DPAPI option. File with domain backupkey |  |
    | `--db-hash` | dump local database hashes |  |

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
    | `--put-file` | Put a local file into remote target, ex: whoami.txt C:\\Windows\\Temp\\whoami.txt |  |
    | `--get-file` | Get a remote file, ex: C:\\Windows\\Temp\\whoami.txt whoami.txt |  |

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
    | `--rid-brute` | enumerate users by bruteforcing RIDs |  |
    | `--list-backups` | dump database backups path |  |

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

??? info "Powershell Options"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--force-ps32` | Force the PowerShell command to run in a 32-bit process via a job; WARNING: depends on the job completing quickly, so you may have to increase the timeout |  |
    | `--obfs` | Obfuscate PowerShell ran on target; WARNING: Defender will almost certainly trigger on this |  |
    | `--amsi-bypass` | File with a custom AMSI bypass |  |
    | `--clear-obfscripts` | Clear all cached obfuscated PowerShell scripts |  |
    | `--no-encode` | Do not encode the PowerShell command ran on target |  |

??? info "options"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `-h`, `--help` | show this help message and exit |  |
    | `-H`, `--hash` | NTLM hash(es) or file(s) containing NTLM hashes |  |
    | `--port` | MSSQL port | default: `1433` |
    | `--mssql-timeout` | SQL server connection timeout | default: `5` |
    | `-q`, `--query` | execute the specified query against the mssql db |  |
    | `--database` | list databases or list tables for NAME |  |
    | `-d` | domain name |  |
    | `--local-auth` | authenticate locally to each target |  |

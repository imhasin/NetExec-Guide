# MSSQL protocol

**Role in a methodology:** Credential spraying and lateral movement through SQL Server instances, including linked-server pivoting.

**Good first modules:** [`test_connection`](../modules/test-connection.md), [`enum_logins`](../modules/enum-logins.md)

xp_cmdshell-based exec (-x), linked-server hopping (exec_on_link/link_xpcmd), 22 modules.

_own stuff using MSSQL_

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
| `--no-output` | do not retrieve command output |  |
| `-x` | execute the specified command |  |
| `-X` | execute the specified PowerShell command |  |

### Credential Gathering

| Flag | Help | Default/Choices |
|---|---|---|
| `--sam` | dump SAM hashes from target systems |  |
| `--lsa` | dump LSA secrets from target systems |  |
| `--dpapi` | dump DPAPI secrets from target systems, can dump cookies if you add 'cookies', will not dump SYSTEM dpapi if you add nosystem | choices: cookies, nosystem |
| `--mkfile` | DPAPI option. File with masterkeys in form of {GUID}:SHA1 |  |
| `--pvk` | DPAPI option. File with domain backupkey |  |
| `--db-hash` | dump local database hashes |  |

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
| `--put-file` | Put a local file into remote target, ex: whoami.txt C:\\Windows\\Temp\\whoami.txt |  |
| `--get-file` | Get a remote file, ex: C:\\Windows\\Temp\\whoami.txt whoami.txt |  |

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
| `--rid-brute` | enumerate users by bruteforcing RIDs |  |
| `--list-backups` | dump database backups path |  |

### Output Options

| Flag | Help | Default/Choices |
|---|---|---|
| `--no-progress` | do not displaying progress bar during scan |  |
| `--log` | export result into a custom file |  |
| `--verbose` | enable verbose output |  |
| `--debug` | enable debug level information |  |

### Powershell Options

| Flag | Help | Default/Choices |
|---|---|---|
| `--force-ps32` | Force the PowerShell command to run in a 32-bit process via a job; WARNING: depends on the job completing quickly, so you may have to increase the timeout |  |
| `--obfs` | Obfuscate PowerShell ran on target; WARNING: Defender will almost certainly trigger on this |  |
| `--amsi-bypass` | File with a custom AMSI bypass |  |
| `--clear-obfscripts` | Clear all cached obfuscated PowerShell scripts |  |
| `--no-encode` | Do not encode the PowerShell command ran on target |  |

### options

| Flag | Help | Default/Choices |
|---|---|---|
| `-h`, `--help` | show this help message and exit |  |
| `-H`, `--hash` | NTLM hash(es) or file(s) containing NTLM hashes |  |
| `--port` | MSSQL port | default: `1433` |
| `--mssql-timeout` | SQL server connection timeout | default: `5` |
| `-q`, `--query` | execute the specified query against the mssql db |  |
| `--database` | list databases or list tables for NAME |  |
| `-d` | domain name |  |
| `--local-auth` | authenticate locally to each target |  |

## Modules for this protocol

| Module | Tier | Category | Description |
|---|---|---|---|
| [`dpapi_hash`](../modules/dpapi-hash.md) | Admin-tier | Credential_Dumping | Remotely dump Dpapi hash based on masterkeys |
| [`empire_exec`](../modules/empire-exec.md) | Admin-tier | Privilege_Escalation | Uses Empire's RESTful API to generate a launcher for the specified listener and executes i |
| [`enable_cmdshell`](../modules/enable-cmdshell.md) | Low-priv | Privilege_Escalation | Enable or disable xp_cmdshell in MSSQL Server |
| [`enum_impersonate`](../modules/enum-impersonate.md) | Low-priv | Enumeration | Enumerate users with impersonation privileges |
| [`enum_links`](../modules/enum-links.md) | Low-priv | Enumeration | Enumerate linked SQL Servers and their login configurations. |
| [`enum_logins`](../modules/enum-logins.md) | Low-priv | Enumeration | Enumerate SQL Server logins (SQL, Domain, Local users) |
| [`exec_on_link`](../modules/exec-on-link.md) | Low-priv | Privilege_Escalation | Execute commands on a SQL Server linked server |
| [`link_enable_cmdshell`](../modules/link-enable-cmdshell.md) | Low-priv | Privilege_Escalation | Enable or disable xp_cmdshell on a linked MSSQL server |
| [`link_xpcmd`](../modules/link-xpcmd.md) | Low-priv | Privilege_Escalation | Run xp_cmdshell commands on a linked SQL server |
| [`met_inject`](../modules/met-inject.md) | Admin-tier | Privilege_Escalation | Downloads the Meterpreter stager and injects it into memory |
| [`mobaxterm`](../modules/mobaxterm.md) | Admin-tier | Credential_Dumping | Remotely dump MobaXterm credentials via RemoteRegistry or NTUSER.dat export |
| [`mremoteng`](../modules/mremoteng.md) | Admin-tier | Credential_Dumping | Dump mRemoteNG Passwords in AppData and in Desktop / Documents folders (digging recursivel |
| [`mssql_cbt`](../modules/mssql-cbt.md) | Low-priv | Enumeration | Checks whether Channel Binding is enabled on the MSSQL database |
| [`mssql_coerce`](../modules/mssql-coerce.md) | Low-priv | Privilege_Escalation | Execute SQL commands To interact with a specified LISTENER for coercion/exfiltration |
| [`mssql_dumper`](../modules/mssql-dumper.md) | Low-priv | Credential_Dumping | Search for Sensitive Data across all databases |
| [`mssql_priv`](../modules/mssql-priv.md) | Low-priv | Privilege_Escalation | Enumerate and exploit MSSQL privileges |
| [`nanodump`](../modules/nanodump.md) | Admin-tier | Credential_Dumping | Get lsass dump using nanodump and parse the result with pypykatz |
| [`rdcman`](../modules/rdcman.md) | Admin-tier | Credential_Dumping | Remotely dump Remote Desktop Connection Manager (sysinternals) credentials |
| [`test_connection`](../modules/test-connection.md) | Admin-tier | Enumeration | Pings a host |
| [`wam`](../modules/wam.md) | Admin-tier | Credential_Dumping | Dump access token from Token Broker Cache. More info here https://blog.xpnsec.com/wam-bam/ |
| [`web_delivery`](../modules/web-delivery.md) | Admin-tier | Privilege_Escalation | Kicks off a Metasploit Payload using the exploit/multi/script/web_delivery module |
| [`wifi`](../modules/wifi.md) | Admin-tier | Credential_Dumping | Get key of all wireless interfaces |

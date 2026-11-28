# WMI protocol

**Role in a methodology:** Admin-level enumeration/exec over DCOM/WMI; largely overlaps with SMB module set for admin-tier modules.

**Good first modules:** [`test_connection`](../modules/test-connection.md)

15 shared modules (bitlocker, enum_dns, etc.); exec via wmiexec.

_own stuff using WMI_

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
| `-x` | Creates a new cmd process and executes the specified command with output |  |
| `-X` | Creates a new PowerShell process and executes the specified command with output |  |
| `--exec-method` | method to execute the command. (default: wmiexec). [wmiexec (win32_process + StdRegProv)]: get command results over registry instead of using smb connection. [wmiexec-event (T1546.003)]: this method is not very stable, highly recommend use this method in single host, using on multiple hosts may crash (just try again if it crashed). | choices: wmiexec, wmiexec-event; default: `wmiexec` |
| `--exec-timeout` | Set timeout (in seconds) when executing a command, minimum 5 seconds is recommended. Default: %(default)s | default: `2` |
| `--codec` | Set encoding used (codec) from the target's output (default: utf-8). If errors are detected, run chcp.com at the target & map the result with https://docs.python.org/3/library/codecs.html#standard-encodings and then execute again with --codec and the corresponding codec | default: `utf-8` |

### Credential Gathering

| Flag | Help | Default/Choices |
|---|---|---|
| `--dpapi` | dump DPAPI secrets from target systems, can dump cookies if you add 'cookies', will not dump SYSTEM dpapi if you add nosystem | choices: cookies |
| `--sccm` | dump SCCM secrets from target systems |  |
| `--mkfile` | DPAPI option. File with masterkeys in form of {GUID}:SHA1 |  |
| `--pvk` | DPAPI option. File with domain backupkey |  |
| `--list-snapshots` | Lists the VSS snapshots (default: %(const)s) |  |
| `--use-snapshot-id` | Use an existing VSS snapshot ID for SAM, LSA and/or NTDS dump |  |
| `--sam` | dump SAM hashes from target systems |  |
| `--lsa` | dump LSA secrets from target systems |  |
| `--ntds` | dump the NTDS.dit from target DCs |  |
| `--history` | Also retrieve password history (NTDS.dit or SAM) |  |
| `--kerberos-keys` | Also dump Kerberos AES and DES keys from target DC (NTDS.dit) |  |
| `--enabled` | Only dump enabled targets from DC (NTDS.dit) |  |
| `--user` | Dump selected user from DC (NTDS.dit) |  |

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
| `--get-file` | Get a remote file, ex: \\Windows\\Temp\\whoami.txt whoami.txt |  |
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
| `--wmi-query` | Issues the specified WMI query |  |
| `--wmi-namespace` | WMI Namespace (default: %(default)s) | default: `root\cimv2` |

### Output Options

| Flag | Help | Default/Choices |
|---|---|---|
| `--no-progress` | do not displaying progress bar during scan |  |
| `--log` | export result into a custom file |  |
| `--verbose` | enable verbose output |  |
| `--debug` | enable debug level information |  |

### options

| Flag | Help | Default/Choices |
|---|---|---|
| `-h`, `--help` | show this help message and exit |  |
| `-H`, `--hash` | NTLM hash(es) or file(s) containing NTLM hashes |  |
| `--port` | WMI port (default: 135) | choices: 135; default: `135` |
| `--rpc-timeout` | RPC/DCOM(WMI) connection timeout, default is %(default)s seconds | default: `2` |
| `-d` | Domain to authenticate to |  |
| `--local-auth` | Authenticate locally to each target |  |

## Modules for this protocol

| Module | Tier | Category | Description |
|---|---|---|---|
| [`bitlocker`](../modules/bitlocker.md) | Admin-tier | Enumeration | Enumerating BitLocker Status on target(s) If it is enabled or disabled. |
| [`dpapi_hash`](../modules/dpapi-hash.md) | Admin-tier | Credential_Dumping | Remotely dump Dpapi hash based on masterkeys |
| [`enum_dns`](../modules/enum-dns.md) | Admin-tier | Enumeration | Uses WMI to dump DNS from an AD DNS Server |
| [`get_netconnections`](../modules/get-netconnections.md) | Admin-tier | Enumeration | Uses WMI to query network connections. |
| [`ioxidresolver`](../modules/ioxidresolver.md) | Low-priv | Enumeration | This module helps you to identify hosts that have additional active interfaces |
| [`mobaxterm`](../modules/mobaxterm.md) | Admin-tier | Credential_Dumping | Remotely dump MobaXterm credentials via RemoteRegistry or NTUSER.dat export |
| [`mremoteng`](../modules/mremoteng.md) | Admin-tier | Credential_Dumping | Dump mRemoteNG Passwords in AppData and in Desktop / Documents folders (digging recursivel |
| [`ntds-dump-raw`](../modules/ntds-dump-raw.md) | Admin-tier | Credential_Dumping | Extracting the ntds.dit, SAM, and SYSTEM files from DC by accessing the raw hard drive. |
| [`rdcman`](../modules/rdcman.md) | Admin-tier | Credential_Dumping | Remotely dump Remote Desktop Connection Manager (sysinternals) credentials |
| [`rdp`](../modules/rdp.md) | Admin-tier | Privilege_Escalation | Enables/Disables RDP |
| [`spooler`](../modules/spooler.md) | Low-priv | Enumeration | Detect if print spooler is enabled or not |
| [`vnc`](../modules/vnc.md) | Admin-tier | Credential_Dumping | Loot Passwords from VNC server and client configurations |
| [`wam`](../modules/wam.md) | Admin-tier | Credential_Dumping | Dump access token from Token Broker Cache. More info here https://blog.xpnsec.com/wam-bam/ |
| [`wifi`](../modules/wifi.md) | Admin-tier | Credential_Dumping | Get key of all wireless interfaces |
| [`zerologon`](../modules/zerologon.md) | Low-priv | Enumeration | Module to check if the DC is vulnerable to Zerologon aka CVE-2020-1472 |

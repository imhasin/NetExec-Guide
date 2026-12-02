# WMI protocol

!!! abstract "Role in an engagement"

    Admin-level enumeration/exec over DCOM/WMI; largely overlaps with SMB module set for admin-tier modules.

<div class="grid cards" markdown>

-   __[`enum_dns`](../modules/enum-dns.md)__

    Uses WMI to dump DNS from an AD DNS Server

-   __[`bitlocker`](../modules/bitlocker.md)__

    Enumerating BitLocker Status on target(s) If it is enabled or disabled.

</div>

!!! tip "Notes"

    15 shared modules (bitlocker, enum_dns, etc.); exec via wmiexec.

## Modules on this protocol

15 module(s). Click a column header to sort.

| Module | Tier | Phase | Produces | Description |
|---|---|---|---|---|
| [`zerologon`](../modules/zerologon.md) | <span class="nxc-badge nb-none">No cred</span> | <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> | <span class="nxc-badge nb-prod">vuln status</span> | Module to check if the DC is vulnerable to Zerologon aka CVE-2020-1472 |
| [`bitlocker`](../modules/bitlocker.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Enumerating BitLocker Status on target(s) If it is enabled or disabled. |
| [`enum_dns`](../modules/enum-dns.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Uses WMI to dump DNS from an AD DNS Server |
| [`get_netconnections`](../modules/get-netconnections.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Uses WMI to query network connections. |
| [`ioxidresolver`](../modules/ioxidresolver.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | This module helps you to identify hosts that have additional active interfaces |
| [`spooler`](../modules/spooler.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Detect if print spooler is enabled or not |
| [`dpapi_hash`](../modules/dpapi-hash.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">hashes</span> | Remotely dump Dpapi hash based on masterkeys |
| [`mobaxterm`](../modules/mobaxterm.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Remotely dump MobaXterm credentials via RemoteRegistry or NTUSER.dat export |
| [`mremoteng`](../modules/mremoteng.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Dump mRemoteNG Passwords in AppData and in Desktop / Documents folders (digging… |
| [`ntds-dump-raw`](../modules/ntds-dump-raw.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">ntds</span> | Extracting the ntds.dit, SAM, and SYSTEM files from DC by accessing the raw… |
| [`rdcman`](../modules/rdcman.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Remotely dump Remote Desktop Connection Manager (sysinternals) credentials |
| [`vnc`](../modules/vnc.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Loot Passwords from VNC server and client configurations |
| [`wam`](../modules/wam.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod-hot">tickets</span> | Dump access token from Token Broker Cache. More info here… |
| [`wifi`](../modules/wifi.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Get key of all wireless interfaces |
| [`rdp`](../modules/rdp.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod">config change</span> | Enables/Disables RDP |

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
| `-x` | Creates a new cmd process and executes the specified command with output |  |
| `-X` | Creates a new PowerShell process and executes the specified command with output |  |
| `--exec-method` | method to execute the command. (default: wmiexec). \[wmiexec (win32_process + StdRegProv)\]: get command results over registry instead of using smb connection. \[wmiexec-event (T1546.003)\]: this method is not very stable, highly recommend use this method in single host, using on multiple hosts may crash (just try again if it crashed). | choices: wmiexec, wmiexec-event; default: `wmiexec` |
| `--exec-timeout` | Set timeout (in seconds) when executing a command, minimum 5 seconds is recommended. Default: %(default)s | default: `2` |
| `--codec` | Set encoding used (codec) from the target's output (default: utf-8). If errors are detected, run chcp.com at the target &amp; map the result with https://docs.python.org/3/library/codecs.html#standard-encodings and then execute again with --codec and the corresponding codec | default: `utf-8` |

??? info "Credential Gathering"

    | Flag | Help | Default / choices |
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
    | `--get-file` | Get a remote file, ex: \\Windows\\Temp\\whoami.txt whoami.txt |  |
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
    | `--wmi-query` | Issues the specified WMI query |  |
    | `--wmi-namespace` | WMI Namespace (default: %(default)s) | default: `root\cimv2` |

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

??? info "options"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `-h`, `--help` | show this help message and exit |  |
    | `-H`, `--hash` | NTLM hash(es) or file(s) containing NTLM hashes |  |
    | `--port` | WMI port (default: 135) | choices: 135; default: `135` |
    | `--rpc-timeout` | RPC/DCOM(WMI) connection timeout, default is %(default)s seconds | default: `2` |
    | `-d` | Domain to authenticate to |  |
    | `--local-auth` | Authenticate locally to each target |  |

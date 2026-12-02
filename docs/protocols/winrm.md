# WINRM protocol

!!! abstract "Role in an engagement"

    Exec and loot over WinRM/PowerShell remoting when 5985/5986 is open.

<div class="grid cards" markdown>

-   __[`dpapi_hash`](../modules/dpapi-hash.md)__

    Remotely dump Dpapi hash based on masterkeys

-   __[`wifi`](../modules/wifi.md)__

    Get key of all wireless interfaces

</div>

!!! tip "Notes"

    9 shared modules; good alternative exec path when SMB exec methods are blocked/logged.

## Modules on this protocol

9 module(s). Click a column header to sort.

| Module | Tier | Phase | Produces | Description |
|---|---|---|---|---|
| [`aws-credentials`](../modules/aws-credentials.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod">files</span> | Search for aws credentials files. |
| [`dpapi_hash`](../modules/dpapi-hash.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">hashes</span> | Remotely dump Dpapi hash based on masterkeys |
| [`mobaxterm`](../modules/mobaxterm.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Remotely dump MobaXterm credentials via RemoteRegistry or NTUSER.dat export |
| [`mremoteng`](../modules/mremoteng.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Dump mRemoteNG Passwords in AppData and in Desktop / Documents folders (digging… |
| [`ntds-dump-raw`](../modules/ntds-dump-raw.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">ntds</span> | Extracting the ntds.dit, SAM, and SYSTEM files from DC by accessing the raw… |
| [`rdcman`](../modules/rdcman.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Remotely dump Remote Desktop Connection Manager (sysinternals) credentials |
| [`vnc`](../modules/vnc.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Loot Passwords from VNC server and client configurations |
| [`wam`](../modules/wam.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod-hot">tickets</span> | Dump access token from Token Broker Cache. More info here… |
| [`wifi`](../modules/wifi.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Get key of all wireless interfaces |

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
| `--codec` | Set encoding used (codec) from the target's output. If errors are detected, run chcp.com at the target &amp; map the result with https://docs.python.org/3/library/codecs.html#standard-encodings and then execute again with --codec and the corresponding codec | default: `437` |
| `--no-output` | do not retrieve command output |  |
| `-x` | execute the specified command |  |
| `-X` | execute the specified PowerShell command |  |

??? info "Credential Gathering"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--dump-method` | Select shell type in hashes dump for sam or lsa | choices: cmd, powershell; default: `cmd` |
    | `--sam` | dump SAM hashes from target systems |  |
    | `--lsa` | dump LSA secrets from target systems |  |
    | `--dpapi` | dump DPAPI secrets from target systems, can dump cookies if you add 'cookies', will not dump SYSTEM dpapi if you add nosystem | choices: cookies, nosystem |
    | `--mkfile` | DPAPI option. File with masterkeys in form of {GUID}:SHA1 |  |
    | `--pvk` | DPAPI option. File with domain backupkey |  |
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
    | `--dir` | List the content of a path (default path: '%(const)s') |  |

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
    | `--port` | WinRM port - format: 'http-port https-port' (with space separated) or 'single-port' (http &amp; https will use same port when given single port) | default: `\['5985', '5986'\]` |
    | `--check-proto` | Choose what protocol you want to check - format: 'http https' (with space separated) or 'single-protocol' | default: `\['http', 'https'\]` |
    | `--laps` | LAPS authentication |  |
    | `--http-timeout` | HTTP timeout for WinRM connections | default: `10` |
    | `-d` | domain to authenticate to |  |
    | `--local-auth` | authenticate locally to each target |  |

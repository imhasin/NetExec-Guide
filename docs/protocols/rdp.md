# RDP protocol

**Role in a methodology:** Credential spraying, screenshotting and command exec against RDP where NLA is on or off.

Screenshot without needing NLA/creds is one of the few pre-auth recon options in nxc.

_own stuff using RDP_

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
| `-x` | execute the specified command |  |
| `-X` | execute the specified PowerShell command |  |
| `--cmd-delay` | Delay before executing the command and before disconnecting with --no-output | default: `5` |
| `--clipboard-delay` | Maximum time to wait for clipboard initialization and command output | default: `30` |
| `--no-output` | do not retrieve command output |  |

### DNS

| Flag | Help | Default/Choices |
|---|---|---|
| `-6` | Enable force IPv6 |  |
| `--dns-server` | Specify DNS server (default: Use hosts file & System DNS) |  |
| `--dns-tcp` | Use TCP instead of UDP for DNS queries |  |
| `--dns-timeout` | DNS query timeout in seconds | default: `3` |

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

### Output Options

| Flag | Help | Default/Choices |
|---|---|---|
| `--no-progress` | do not displaying progress bar during scan |  |
| `--log` | export result into a custom file |  |
| `--verbose` | enable verbose output |  |
| `--debug` | enable debug level information |  |

### Screenshot

| Flag | Help | Default/Choices |
|---|---|---|
| `--screenshot` | Screenshot RDP if connection success |  |
| `--screentime` | Time to wait for desktop image | default: `5` |
| `--res` | Resolution in WIDTHxHEIGHT format | default: `1024x768` |
| `--nla-screenshot` | Screenshot RDP login prompt if NLA is disabled |  |

### options

| Flag | Help | Default/Choices |
|---|---|---|
| `-h`, `--help` | show this help message and exit |  |
| `-H`, `--hash` | NTLM hash(es) or file(s) containing NTLM hashes |  |
| `--port` | RDP port | default: `3389` |
| `--rdp-timeout` | RDP timeout on socket connection | default: `5` |
| `--rdp-logon-timeout` | Time to wait for the logon confirmation of a server without NLA/CredSSP, raise it if a first logon is slow | default: `15` |
| `-d` | domain to authenticate to |  |
| `--local-auth` | authenticate locally to each target |  |

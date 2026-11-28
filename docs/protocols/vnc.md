# VNC protocol

**Role in a methodology:** Credential spraying and screenshot of VNC services.

**Good first modules:** [`vnc`](../modules/vnc.md)

Pairs with the vnc module (SMB side) which extracts saved VNC passwords for later spraying here.

_own stuff using VNC_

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
| `--screenshot` | Screenshot VNC if connection success |  |
| `--screentime` | Time to wait for desktop image | default: `5` |

### options

| Flag | Help | Default/Choices |
|---|---|---|
| `-h`, `--help` | show this help message and exit |  |
| `--port` | VNC port | default: `5900` |
| `--vnc-timeout` | VNC timeout on socket connection | default: `5` |
| `--vnc-sleep` | VNC Sleep on socket connection to avoid rate limit | default: `5` |

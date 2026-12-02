# NFS protocol

!!! abstract "Role in an engagement"

    Unauthenticated share enumeration via UID/GID spoofing; a classic way to read files with no credential at all.

!!! tip "Notes"

    Core options cover mount enumeration, file read/write and a root-escape technique (UID 0 export) — see --help.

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

??? info "DNS"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `-6` | Enable force IPv6 |  |
    | `--dns-server` | Specify DNS server (default: Use hosts file &amp; System DNS) |  |
    | `--dns-tcp` | Use TCP instead of UDP for DNS queries |  |
    | `--dns-timeout` | DNS query timeout in seconds | default: `3` |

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

### Modules

| Flag | Help | Default / choices |
|---|---|---|
| `-M`, `--module` | module to use | 137 choices, see the [module index](../modules/index.md) |
| `-o` | module options |  |
| `-L`, `--list-modules` | list available modules |  |
| `--options` | display module options |  |

??? info "NFS Mapping/Enumeration"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--share` | Specify a share, e.g. for --ls, --get-file, --put-file |  |
    | `--shares` | List NFS shares |  |
    | `--enum-shares` | Authenticate and enumerate exposed shares recursively (default depth: %(const)s) |  |
    | `--ls` | List files in the specified NFS share. Example: --ls / |  |
    | `--cat` | Display the contents of an NFS file. Example: --cat /path/to/file |  |
    | `--get-file` | Download remote NFS file. Example: --get-file remote_file local_file |  |
    | `--put-file` | Upload remote NFS file with chmod 777 permissions to the specified folder. Example: --put-file local_file remote_file |  |
    | `--chmod` | Change permissions of remote NFS file. Example: --chmod 777 /path/to/file |  |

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
    | `--port` | NFS portmapper port (default: %(default)s) | default: `111` |
    | `--nfs-timeout` | NFS connection timeout (default: %(default)ss) | default: `5` |

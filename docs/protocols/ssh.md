# SSH protocol

!!! abstract "Role in an engagement"

    Credential spraying and command exec against *nix hosts.

<div class="grid cards" markdown>

-   __[`aws-credentials`](../modules/aws-credentials.md)__

    Search for aws credentials files.

</div>

!!! tip "Notes"

    Supports key-based auth, --key-file, and command exec (-x); only 1 dedicated module (aws-credentials) since most *nix loot is manual.

## Modules on this protocol

1 module(s). Click a column header to sort.

| Module | Tier | Phase | Produces | Description |
|---|---|---|---|---|
| [`aws-credentials`](../modules/aws-credentials.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod">files</span> | Search for aws credentials files. |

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
| `--codec` | Set encoding used (codec) from the target's output. If errors are detected, run chcp.com at the target, map the result with https://docs.python.org/3/library/codecs.html#standard-encodings and then execute again with --codec and the corresponding codec | default: `utf-8` |
| `--no-output` | do not retrieve command output |  |
| `-x` | execute the specified command |  |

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
    | `--put-file` | Put a local file into remote target, ex: whoami.txt /tmp/whoami.txt |  |
    | `--get-file` | Get a remote file, ex: /tmp/whoami.txt whoami.txt |  |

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
    | `--key-file` | Authenticate using the specified private key. Treats the password parameter as the key's passphrase. |  |
    | `--port` | SSH port | default: `22` |
    | `--ssh-timeout` | SSH connection timeout | default: `15` |
    | `--sudo-check` | Check user privilege with sudo |  |
    | `--sudo-check-method` | method to do with sudo check (mkfifo is non-stable, probably you need to execute once again if it failed)' | choices: mkfifo, sudo-stdin; default: `sudo-stdin` |
    | `--get-output-tries` | Number of times with sudo command tries to get results | default: `5` |

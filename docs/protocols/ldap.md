# LDAP protocol

!!! abstract "Role in an engagement"

    AD enumeration and attack-path discovery; mostly works with any valid domain credential, often even unauthenticated with --bloodhound-anonymous style config.

<div class="grid cards" markdown>

-   __[`adcs`](../modules/adcs.md)__

    Find PKI Enrollment Services in Active Directory and Certificate Templates Names

-   __[`user-desc`](../modules/user-desc.md)__

    Get user descriptions stored in Active Directory

-   __[`daclread`](../modules/daclread.md)__

    Read and backup the Discretionary Access Control List of objects. Be careful, this module…

</div>

!!! tip "Notes"

    Hosts the BloodHound ingestor (--bloodhound), gMSA/LAPS dumping, Kerberoast/ASREPRoast flags, and 30 modules. --kerberoasting/--asreproast write hashcat-ready output (modes 13100/18200) — crack with hashcat -m 13100 <file> wordlist.txt (18200 for AS-REP) before expecting a cleartext password back.

## Modules on this protocol

30 module(s). Click a column header to sort.

| Module | Tier | Phase | Produces | Description |
|---|---|---|---|---|
| [`badsuccessor`](../modules/badsuccessor.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> | <span class="nxc-badge nb-prod">vuln status</span> | Check if vulnerable to bad successor attack (DMSA) |
| [`ntlmsign`](../modules/ntlmsign.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> | <span class="nxc-badge nb-prod">vuln status</span> | Actively probes NTLM signing enforcement (KB5135557 / ServerRequireNtlmSign) |
| [`adcs`](../modules/adcs.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">domain info</span> | Find PKI Enrollment Services in Active Directory and Certificate Templates Names |
| [`certipy-find`](../modules/certipy-find.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">domain info</span> <span class="nxc-badge nb-prod">files</span> | certipy find command with options to export the result to text/csv/json.… |
| [`daclread`](../modules/daclread.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">domain info</span> <span class="nxc-badge nb-prod">files</span> | Read and backup the Discretionary Access Control List of objects. Be careful,… |
| [`dns-nonsecure`](../modules/dns-nonsecure.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">domain info</span> | Detects DNS zones that allow nonsecure dynamic updates |
| [`dump-computers`](../modules/dump-computers.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Dumps FQDN and OS of all computers in the domain |
| [`entra-id`](../modules/entra-id.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Find the Entra ID sync server |
| [`find-computer`](../modules/find-computer.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Finds computers in the domain via the provided text |
| [`get-network`](../modules/get-network.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Query all DNS records with the corresponding IP from the domain. |
| [`get-scriptpath`](../modules/get-scriptpath.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">domain info</span> | Get the scriptPath attribute of all users. |
| [`groupmembership`](../modules/groupmembership.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">domain info</span> | Query the groups to which a user belongs. |
| [`maq`](../modules/maq.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">domain info</span> | Retrieves the MachineAccountQuota domain-level attribute, check… |
| [`obsolete`](../modules/obsolete.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Extract all obsolete operating systems from LDAP |
| [`sccm`](../modules/sccm.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">host info</span> | Find a SCCM infrastructure in the Active Directory |
| [`subnets`](../modules/subnets.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">domain info</span> | Retrieves the different Sites and Subnets of an Active Directory |
| [`tombstone`](../modules/tombstone.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">domain info</span> | Query, restore and delete AD objects |
| [`whoami`](../modules/whoami.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-enumeration">Enumeration</span> | <span class="nxc-badge nb-prod">domain info</span> | Get details of provided user |
| [`get-desc-users`](../modules/get-desc-users.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Get description of the users. May contain password |
| [`get-info-users`](../modules/get-info-users.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Get the info field of all users. May contain password |
| [`get-unixUserPassword`](../modules/get-unixuserpassword.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod-hot">hashes</span> | Get unixUserPassword attribute from all users in ldap |
| [`get-userPassword`](../modules/get-userpassword.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod-hot">hashes</span> | Get userPassword attribute from all users in ldap |
| [`laps`](../modules/laps.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Retrieves all LAPS passwords which the account has read permissions for. |
| [`user-desc`](../modules/user-desc.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-credential-access">Cred access</span> | <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Get user descriptions stored in Active Directory |
| [`add-computer`](../modules/add-computer.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod">config change</span> <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Adds or deletes a domain computer via SAMR (SMB) or LDAP |
| [`modify-group`](../modules/modify-group.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod">config change</span> | Modify the group membership of users and computers |
| [`pre2k`](../modules/pre2k.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod-hot">tickets</span> <span class="nxc-badge nb-prod-hot">cleartext creds</span> | Identify pre-created computer accounts, save the results to a file, and obtain… |
| [`raisechild`](../modules/raisechild.md) | <span class="nxc-badge nb-admin">Admin</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod-hot">tickets</span> <span class="nxc-badge nb-prod-hot">hashes</span> | Compromise parent domain from child domain via trust abuse |
| [`resetnightmare`](../modules/resetnightmare.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod">config change</span> | Exploit ResetNightmare (CVE-2026-27912) to reset any account's password via… |
| [`shadow-creds`](../modules/shadow-creds.md) | <span class="nxc-badge nb-cred">Any cred</span> | <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> | <span class="nxc-badge nb-prod">config change</span> <span class="nxc-badge nb-prod-hot">tickets</span> | List, add, inspect, remove, clear, backup, or revert Shadow Credentials on a… |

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

??? info "Bloodhound Scan"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--bloodhound` | Perform a Bloodhound scan. Default collector: Bloodhound CE, for legacy support see config file |  |
    | `-c`, `--collection` | Which information to collect. Supported: Group, LocalAdmin, Session, Trusts, Default, DCOnly, DCOM, RDP, PSRemote, LoggedOn, Container, ObjectProps, ACL, ADCS, All. You can specify more than one by separating them with a comma. | default: `Default` |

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

??? info "Output Options"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--no-progress` | do not displaying progress bar during scan |  |
    | `--log` | export result into a custom file |  |
    | `--verbose` | enable verbose output |  |
    | `--debug` | enable debug level information |  |

??? info "Retrieve gmsa on the remote DC"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--gmsa` | Enumerate GMSA passwords |  |
    | `--gmsa-convert-id` | Get the secret name of specific gmsa or all gmsa if no gmsa provided |  |
    | `--gmsa-decrypt-lsa` | Decrypt the gmsa encrypted value from LSA |  |

??? info "Retrieve hash on the remote DC"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--asreproast` | Output AS_REP response to crack with hashcat to file |  |
    | `--kerberoasting`, `--kerberoast` | Output TGS ticket to crack with hashcat to file |  |
    | `--kerberoast-account` | Target specific accounts for kerberoasting (sAMAccountNames or file containing sAMAccountNames) |  |
    | `--targeted-kerberoast` | Adds temporary SPN to specified users, requests ST, then remove added SPN. Specify sAMAccountNames or file containing sAMAccountNames |  |
    | `--no-preauth-targets` | Specify accounts that should be kerberoasted using an account without pre-authentication requirement. |  |

??? info "Retrieve useful information on the domain"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `--base-dn` | base DN for search queries |  |
    | `--query` | Query LDAP with a custom filter and attributes |  |
    | `--find-delegation` | Finds delegation relationships within an Active Directory domain. (Enabled Accounts only) |  |
    | `--trusted-for-delegation` | \[REMOVED\] Use --find-delegation instead. |  |
    | `--password-not-required` | Get the list of users with flag PASSWD_NOTREQD |  |
    | `--password-never-expires` | Get the list of users with flag DONT_EXPIRE_PASSWORD |  |
    | `--admin-count` | Get user that had the value adminCount=1 |  |
    | `--users` | Enumerate domain users |  |
    | `--users-export` | Enumerate domain users and export them to the specified file |  |
    | `--groups` | Enumerate domain groups, if a group is specified than its members are enumerated |  |
    | `--ous` | Specify OU name to query all users in that OU or list all OUs |  |
    | `--computers` | Enumerate domain computers |  |
    | `--dc-list` | Enumerate Domain Controllers |  |
    | `--get-sid` | Get domain sid |  |
    | `--active-users` | Get Active Domain Users Accounts |  |
    | `--pso` | Get Fine Grained Password Policy/PSOs |  |
    | `--pass-pol` | Dump password policy |  |

??? info "options"

    | Flag | Help | Default / choices |
    |---|---|---|
    | `-h`, `--help` | show this help message and exit |  |
    | `-H`, `--hash` | NTLM hash(es) or file(s) containing NTLM hashes |  |
    | `--simple-bind` | Use simple bind authentication (no signing/sealing) |  |
    | `--port` | LDAP port | default: `389` |
    | `--ldap-timeout` | LDAP connection timeout | default: `3` |
    | `-d` | domain to authenticate to |  |
    | `--schannel` | Authenticate with the certificate using Schannel instead of PKINIT |  |

# LDAP protocol

**Role in a methodology:** AD enumeration and attack-path discovery; mostly works with any valid domain credential, often even unauthenticated with --bloodhound-anonymous style config.

**Good first modules:** [`adcs`](../modules/adcs.md), [`gpp_password`](../modules/gpp-password.md), [`daclread`](../modules/daclread.md)

Hosts the BloodHound ingestor (--bloodhound), gMSA/LAPS dumping, Kerberoast/ASREPRoast flags, and 34 modules.

_own stuff using LDAP_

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

### Bloodhound Scan

| Flag | Help | Default/Choices |
|---|---|---|
| `--bloodhound` | Perform a Bloodhound scan. Default collector: Bloodhound CE, for legacy support see config file |  |
| `-c`, `--collection` | Which information to collect. Supported: Group, LocalAdmin, Session, Trusts, Default, DCOnly, DCOM, RDP, PSRemote, LoggedOn, Container, ObjectProps, ACL, ADCS, All. You can specify more than one by separating them with a comma. | default: `Default` |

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

### Retrieve gmsa on the remote DC

| Flag | Help | Default/Choices |
|---|---|---|
| `--gmsa` | Enumerate GMSA passwords |  |
| `--gmsa-convert-id` | Get the secret name of specific gmsa or all gmsa if no gmsa provided |  |
| `--gmsa-decrypt-lsa` | Decrypt the gmsa encrypted value from LSA |  |

### Retrieve hash on the remote DC

| Flag | Help | Default/Choices |
|---|---|---|
| `--asreproast` | Output AS_REP response to crack with hashcat to file |  |
| `--kerberoasting`, `--kerberoast` | Output TGS ticket to crack with hashcat to file |  |
| `--kerberoast-account` | Target specific accounts for kerberoasting (sAMAccountNames or file containing sAMAccountNames) |  |
| `--targeted-kerberoast` | Adds temporary SPN to specified users, requests ST, then remove added SPN. Specify sAMAccountNames or file containing sAMAccountNames |  |
| `--no-preauth-targets` | Specify accounts that should be kerberoasted using an account without pre-authentication requirement. |  |

### Retrieve useful information on the domain

| Flag | Help | Default/Choices |
|---|---|---|
| `--base-dn` | base DN for search queries |  |
| `--query` | Query LDAP with a custom filter and attributes |  |
| `--find-delegation` | Finds delegation relationships within an Active Directory domain. (Enabled Accounts only) |  |
| `--trusted-for-delegation` | [REMOVED] Use --find-delegation instead. |  |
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

### options

| Flag | Help | Default/Choices |
|---|---|---|
| `-h`, `--help` | show this help message and exit |  |
| `-H`, `--hash` | NTLM hash(es) or file(s) containing NTLM hashes |  |
| `--simple-bind` | Use simple bind authentication (no signing/sealing) |  |
| `--port` | LDAP port | default: `389` |
| `--ldap-timeout` | LDAP connection timeout | default: `3` |
| `-d` | domain to authenticate to |  |
| `--schannel` | Authenticate with the certificate using Schannel instead of PKINIT |  |

## Modules for this protocol

| Module | Tier | Category | Description |
|---|---|---|---|
| [`adcs`](../modules/adcs.md) | Low-priv | Enumeration | Find PKI Enrollment Services in Active Directory and Certificate Templates Names |
| [`add-computer`](../modules/add-computer.md) | Low-priv | Privilege_Escalation | Adds or deletes a domain computer via SAMR (SMB) or LDAP |
| [`badsuccessor`](../modules/badsuccessor.md) | Low-priv | Enumeration | Check if vulnerable to bad successor attack (DMSA) |
| [`certipy-find`](../modules/certipy-find.md) | Low-priv | Enumeration | certipy find command with options to export the result to text/csv/json. Default: Show onl |
| [`daclread`](../modules/daclread.md) | Low-priv | Enumeration | Read and backup the Discretionary Access Control List of objects. Be careful, this module  |
| [`dns-nonsecure`](../modules/dns-nonsecure.md) | Low-priv | Enumeration | Detects DNS zones that allow nonsecure dynamic updates |
| [`dump-computers`](../modules/dump-computers.md) | Low-priv | Enumeration | Dumps FQDN and OS of all computers in the domain |
| [`entra-id`](../modules/entra-id.md) | Low-priv | Enumeration | Find the Entra ID sync server |
| [`find-computer`](../modules/find-computer.md) | Low-priv | Enumeration | Finds computers in the domain via the provided text |
| [`get-desc-users`](../modules/get-desc-users.md) | Low-priv | Credential_Dumping | Get description of the users. May contain password |
| [`get-info-users`](../modules/get-info-users.md) | Low-priv | Credential_Dumping | Get the info field of all users. May contain password |
| [`get-network`](../modules/get-network.md) | Low-priv | Enumeration | Query all DNS records with the corresponding IP from the domain. |
| [`get-scriptpath`](../modules/get-scriptpath.md) | Low-priv | Enumeration | Get the scriptPath attribute of all users. |
| [`get-unixUserPassword`](../modules/get-unixuserpassword.md) | Low-priv | Credential_Dumping | Get unixUserPassword attribute from all users in ldap |
| [`get-userPassword`](../modules/get-userpassword.md) | Low-priv | Credential_Dumping | Get userPassword attribute from all users in ldap |
| [`groupmembership`](../modules/groupmembership.md) | Low-priv | Enumeration | Query the groups to which a user belongs. |
| [`laps`](../modules/laps.md) | Low-priv | Credential_Dumping | Retrieves all LAPS passwords which the account has read permissions for. |
| [`maq`](../modules/maq.md) | Low-priv | Enumeration | Retrieves the MachineAccountQuota domain-level attribute, check SeMachineAccountPrivilege  |
| [`modify-group`](../modules/modify-group.md) | Low-priv | Privilege_Escalation | Modify the group membership of users and computers |
| [`ntlmsign`](../modules/ntlmsign.md) | Low-priv | Enumeration | Actively probes NTLM signing enforcement (KB5135557 / ServerRequireNtlmSign) |
| [`obsolete`](../modules/obsolete.md) | Low-priv | Enumeration | Extract all obsolete operating systems from LDAP |
| [`pre2k`](../modules/pre2k.md) | Low-priv | Privilege_Escalation | Identify pre-created computer accounts, save the results to a file, and obtain TGTs for ea |
| [`raisechild`](../modules/raisechild.md) | Admin-tier | Privilege_Escalation | Compromise parent domain from child domain via trust abuse |
| [`resetnightmare`](../modules/resetnightmare.md) | Low-priv | Privilege_Escalation | Exploit ResetNightmare (CVE-2026-27912) to reset any account's password via Kerberos chang |
| [`sccm`](../modules/sccm.md) | Low-priv | Enumeration | Find a SCCM infrastructure in the Active Directory |
| [`shadow-creds`](../modules/shadow-creds.md) | Low-priv | Privilege_Escalation | List, add, inspect, remove, clear, backup, or revert Shadow Credentials on a user or compu |
| [`subnets`](../modules/subnets.md) | Low-priv | Enumeration | Retrieves the different Sites and Subnets of an Active Directory |
| [`tombstone`](../modules/tombstone.md) | Low-priv | Enumeration | Query, restore and delete AD objects |
| [`user-desc`](../modules/user-desc.md) | Low-priv | Credential_Dumping | Get user descriptions stored in Active Directory |
| [`whoami`](../modules/whoami.md) | Low-priv | Enumeration | Get details of provided user |

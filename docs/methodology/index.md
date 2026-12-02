# Methodology / kill-chain view

!!! abstract "How to read this page"

    Two layers. First, a [full engagement walkthrough](#full-engagement-walkthrough-start-to-finish) that runs start-to-finish through a real AD test across four common starting scenarios. Second, the complete module set reorganised as a quick-reference lookup — **what do I already have, and what does that let me run next?** — split by situation, then by phase, with the reasoning for each module spelled out instead of just its name.

??? abstract "Badge legend"

    **Access tier** — what you must already hold:

    - <span class="nxc-badge nb-none">No cred</span> no credential needed (pre-auth)
    - <span class="nxc-badge nb-cred">Any cred</span> any valid account, non-admin
    - <span class="nxc-badge nb-admin">Admin</span> admin-level access (local admin / DC admin / SQL sysadmin / Backup Operator)

    **Phase** — where it sits in the kill chain: <span class="nxc-badge nb-ph-discovery">Discovery</span> <span class="nxc-badge nb-ph-vulnerability-check">Vuln check</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-ph-execution">Execution</span>

    **Produces** — red pills are high-value loot (<span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod-hot">hashes</span> <span class="nxc-badge nb-prod-hot">shell</span>) vs informational (<span class="nxc-badge nb-prod">host info</span> <span class="nxc-badge nb-prod">domain info</span>).

## Pick your starting point

<div class="grid cards" markdown>

-   :material-lan-disconnect: __[No AD account](#scenario-1-network-access-no-ad-account)__

    On the network, no credential. Goal: turn access into one valid credential.

-   :material-account-key: __[One low-priv credential](#scenario-2-assumed-breach-one-low-privilege-credential)__

    Assumed breach. Goal: map the domain and find a path up.

-   :material-shield-account: __[Local admin on a host](#scenario-3-local-admin-on-at-least-one-host)__

    Dump credentials and spread laterally.

-   :material-crown: __[Domain Admin reached](#scenario-4-domain-admin-reached-dominance-and-write-up)__

    Prove impact and document the chain.

</div>

## Full engagement walkthrough: start to finish

The tier breakdown below answers "what can I run right now." This section answers the broader question:
**in what order, and why**, across a whole AD engagement. It's built from how public AD-pentest
methodology write-ups (HackTricks' AD methodology, the "Active Directory Attack Methodology: Initial
Access to Domain Admin" post, and several red-team playbooks) structure a real engagement, mapped onto
the modules this site documents, with Impacket/BloodHound/Certipy called out where nxc itself doesn't
cover a step. AD engagements don't follow one fixed script — they branch hard depending on what you're
handed on day one. Four starting scenarios cover almost every engagement; pick the one that matches your
foothold and follow it down.

- [Scenario 1 — network access, no AD account](#scenario-1-network-access-no-ad-account)
- [Scenario 2 — assumed breach: one low-privilege credential](#scenario-2-assumed-breach-one-low-privilege-credential)
- [Scenario 3 — local admin on at least one host](#scenario-3-local-admin-on-at-least-one-host)
- [Scenario 4 — domain admin reached: dominance and write-up](#scenario-4-domain-admin-reached-dominance-and-write-up)

### Scenario 1: network access, no AD account

Start here on an external-turned-internal test, an unauthenticated internal assessment, or day one of any
engagement before credentials are handed over. The goal of this scenario is one thing only: turn "I'm on
the network" into one valid credential, as fast and quietly as reasonable.

1. **Find the domain controllers and fingerprint hosts.** A DC is any host answering LDAP/389 and
   Kerberos/88. `nxc smb <range> --generate-hosts-file hosts.txt` sweeps a subnet and separates
   domain-joined hosts from standalone ones; `nxc ldap <dc-ip> -u '' -p ''` confirms the domain name even
   pre-auth.
2. **Check for sessions that need no credential at all — try both, they're not the same.** A **null
   session** (`nxc smb <DC_IP> -u '' -p '' --shares`) and a **guest session** (`nxc smb <DC_IP> -u 'guest'
   -p '' --shares`, or any made-up username with a blank password — many hosts don't check the username at
   all as long as the password is empty) can succeed or fail independently of each other on the same box:
   one target may refuse the null bind but list shares fine as guest, another the reverse. Try both before
   concluding "no unauthenticated path." Also try anonymous LDAP binds (`nxc ldap <DC_IP> -u '' -p ''`). If
   either works you can pull the full user list, password policy and share listing for free. This is also
   exactly where the [no-credential tier](#you-have-no-credential-yet) above earns its keep: run
   `zerologon`, `smbghost`, `ms17-010`, `mssql_cbt` and `timeroast` against every DC and SQL box you found.
   `timeroast` in particular can hand you a crackable hash with zero AD account, which is the fastest way
   out of this scenario if it works. See [Troubleshooting](#troubleshooting-gotchas-that-eat-real-time)
   below for what the response codes (`STATUS_ACCOUNT_DISABLED`, `STATUS_LOGON_FAILURE`, etc.) actually
   mean.
3. **Validate a username list.** Build candidates from null-session output, public sources (company site,
   LinkedIn-style naming conventions), or breach corpora, then confirm which are real accounts via Kerberos
   pre-auth responses (Impacket's `GetNPUsers.py`/Kerbrute-style enumeration; nxc doesn't do username
   validation itself). AS-REP roasting falls out of this step almost for free: any account enumerated as
   not requiring Kerberos pre-auth hands you a crackable hash with no interaction at all — try this before
   spraying, it's quieter.
4. **Check the password policy before you spray anything.** `nxc smb <dc> -u '' -p '' --pass-pol` (works
   anonymously on many DCs). Lockout threshold decides whether a spray is safe at all.
5. **Password-spray carefully**, one guess per account per lockout window, using a handful of
   season/company-pattern passwords — not a tool this site documents, but the credential it produces feeds
   directly into Scenario 2. nxc itself can drive the actual spray once you have a userlist and a guess list
   (`nxc smb <DC_IP> -u users.txt -p 'Spring2026!' --continue-on-success`) — see
   [Troubleshooting](#troubleshooting-gotchas-that-eat-real-time) for exactly how `-u`/`-p` file pairing and
   `--no-bruteforce`/`--continue-on-success` behave, because getting this wrong either locks out every
   account in the domain or silently stops after the first hit.
6. **Poison name resolution as a parallel track.** LLMNR/NBT-NS poisoning (Responder/Inveigh — outside
   nxc's scope) captures NetNTLMv2 hashes from normal broadcast traffic with no interaction needed; crack
   them offline or relay them live. `coerce_plus` and `slinky`/`drop-sc`/`drop-library-ms`/`scuffy`
   (all in the [any-credential tier](#you-have-a-valid-credential-domain-or-local-non-admin) once you have
   *any* session, even a low one) actively trigger more of this traffic instead of waiting for it, once you
   have a foothold to write from.

Any of steps 2, 3, 5 or 6 succeeding gets you a working credential — move to Scenario 2. If none do, the
honest answer for a report is "no unauthenticated path to a foothold found," which is itself a finding.

### Scenario 2: assumed breach — one low-privilege credential

This is the most common starting point for an internal AD test: you're handed one domain user and told
to see how far it goes.

1. **Validate the credential everywhere before you do anything else.** `nxc smb <DC_IP> -u <USER> -p <PASS>`
   and `nxc ldap <DC_IP> -u <USER> -p <PASS>` both confirm it's live and show you whether it's a domain or
   local account. Don't skip this — a surprising number of "handed" credentials are stale. If NTLM auth
   fails with `STATUS_ACCOUNT_RESTRICTED` (or any other ambiguous rejection) against a credential you're
   confident is correct, retry the exact same command with `-k` appended — logon-hour, workstation, or
   NTLM-disabled restrictions block NTLM but not Kerberos, and `-k` auth needs the **FQDN** of the target,
   not the bare hostname or domain name, or you'll get `KDC_ERR_WRONG_REALM`/name-resolution errors instead.
   If every `-k` command fails instead with `KRB_AP_ERR_SKEW`, your attack box's clock has drifted from the
   DC — sync it first (`sudo ntpdate -u <DC_IP>` or `sudo rdate -n <DC_IP>`) before touching Kerberos again;
   it's rejected outside roughly a 5-minute skew window.
2. **Map the domain, not just a host.** Collect a BloodHound dataset with nxc's own ingestor
   (`nxc ldap <dc> -u user -p pass --bloodhound --collection All`) before running anything else. This single
   step reframes the rest of the engagement from "try every module and see what sticks" into "here are the
   three specific paths to Domain Admin — go test those." Reading the graph is the actual skill; running
   the collector is not.
3. **Work the [any-credential tier](#you-have-a-valid-credential-domain-or-local-non-admin) systematically**
   rather than randomly, in roughly this order because each step is quieter and more likely to pay off than
   the next:
   - `gpp_password` / `gpp_autologin` — SYSVOL is almost free to check and still finds live creds.
   - `adcs` / `certipy-find` — ADCS misconfiguration (ESC1 and friends) is one of the single most common
     paths straight to Domain Admin in modern AD, and both are read-only LDAP queries.
   - `daclread` — once BloodHound names a principal with `GenericAll`/`WriteDacl`/`GenericWrite` on something
     useful, confirm the exact ACE here before acting on it.
   - `laps` — if BloodHound shows you have LAPS read rights anywhere, that's a free local admin password.
   - `get-desc-users` / `user-desc` / `get-info-users` — descriptions still hold passwords more often than
     they should.
   - `spider_plus` — share-content recon; follow it with targeted `--get-file` pulls rather than downloading
     everything.
   - Kerberoasting and AS-REP roasting (Impacket's `GetUserSPNs.py` / `GetNPUsers.py`, or nxc's own
     `nxc ldap <DC_IP> -u <USER> -p <PASS> --kerberoasting kerberoast.out` /
     `nxc ldap <DC_IP> -u <USER> -p <PASS> --asreproast asrep.out` once BloodHound has shown you which
     accounts are Kerberoastable/pre-auth-less) for offline-crackable hashes — both write hashcat-ready
     output (modes `13100` and `18200`): `hashcat -m 13100 kerberoast.out wordlist.txt` /
     `hashcat -m 18200 asrep.out wordlist.txt`.
   - If MSSQL (1433) is in scope, don't stop at the domain-credential check: SQL Server often carries a
     **local** sysadmin login distinct from AD (classically `sa`). Spray local accounts separately with
     `--local-auth` (`nxc mssql <TARGET_IP> -u sa -p <PASS> --local-auth`) — once a sysadmin login is
     confirmed, `-x '<cmd>'` runs it through `xp_cmdshell` directly and toggles the setting on/off around the
     command itself, so you don't need to run the `enable_cmdshell` module first.
4. **Decide what each finding gets you.** A cracked service-account password or a DACL path that lands you
   admin on a host moves you to Scenario 3. A cert-based or delegation path that hands you a Domain Admin
   credential or TGT directly skips you to Scenario 4. A share-loot or description-field credential for a
   *different* low-priv user just restarts this scenario with a better starting point — that's normal and
   still progress.

### Scenario 3: local admin on at least one host

Reached via a cracked hash, a DACL/delegation path, or handed directly as an assumed-breach starting point
for a specific box.

1. **Confirm admin and see what's watching before you touch anything sensitive.** `nxc smb <target> -u user
   -H hash` reports `(Pwn3d!)` when the account is actually admin, not just valid. Run `enum_av` first —
   knowing the EDR changes which credential-dumping module you reach for next.
2. **Pick a credential-dumping module by opsec, not by habit.** `masky` or `dpapi_hash` read certificates
   or masterkeys and never touch lsass, so they're far quieter than `procdump`/`nanodump`/`handlekatz`, which
   all write a dumper to disk and are commonly signatured. If this is a DC, prefer `--ntds drsuapi` (or
   `ntds-dump-raw`/`ntdsutil` as fallbacks) over a full lsass dump.
3. **Spread laterally with what you just dumped.** Pass-the-hash the recovered credentials across every
   host nxc found in step 1 of Scenario 1/2 (`nxc smb <range> -u user -H hash`), or let `hash_spider`
   automate exactly this loop against a BloodHound-derived local-admin graph instead of doing it by hand.
4. **Hunt specifically for privileged sessions rather than brute-forcing every box.** `presence` traces
   where Domain/Enterprise Admins are logged in right now — a session you can dump is worth more than ten
   hosts you merely have admin on. `backup_operator` is a direct shortcut to NTDS if that group membership
   shows up anywhere in BloodHound.
5. Any credential or session belonging to a Domain Admin — or a DC you now have admin on — moves you to
   Scenario 4.

### Scenario 4: Domain Admin reached — dominance and write-up

The technical objective is usually met here; what's left is proving domain-wide impact and leaving a
clean, well-documented trail for the report — not actually persisting, unless the rules of engagement
specifically call for a persistence test.

1. **Prove domain compromise, don't just claim it.** `nxc smb <dc> -u da-user -p pass --ntds drsuapi` (DCSync
   equivalent) is the standard evidence: every account hash in the domain, pulled the same way a real
   attacker would. Treat the output as highly sensitive from the moment it exists.
2. **Check for forest/cross-domain reach.** `subnets` and the LDAP `enum_trusts`-style queries show whether
   there's a parent/child or forest trust worth following; `raisechild` demonstrates child-to-parent
   compromise via trust abuse directly if the scope allows it.
3. **Ticket attacks are a reporting point, not an nxc feature.** Golden/Silver/Diamond tickets and the
   Skeleton Key are built with Impacket's `ticketer.py`/`secretsdump.py`, not nxc — but they belong in the
   write-up as "what persistence would look like" even on an engagement where you don't actually execute
   them.
4. **Log everything as you go, not at the end.** nxc's own logging (`--log`, and its per-protocol result
   database) is the easiest source of a clean, timestamped evidence trail — see the official wiki's
   [Logging](https://netexec.wiki/getting-started/log-your-results) page.
5. **If the engagement calls for a persistence test specifically**, do it narrowly and reversibly: several
   modules here support an explicit undo (`shadow-creds` backup/revert, `gpp_*` and `laps` are read-only by
   nature). Treat anything that changes a password, a trust, or `AdminSDHolder` as something you clear
   before the engagement closes, confirmed with the client beforehand — this is the one phase where "can I"
   and "should I, right now, on this system" are different questions.
6. **Write up the chain, not just the endpoint.** The useful finding for the client is the specific path
   (which SYSVOL script, which ACE, which ADCS template) — not "we got Domain Admin." Map each step back to
   the module or technique that produced it so the fix is specific too.

## Troubleshooting: gotchas that eat real time

These aren't bugs — they're the handful of behaviors that consume the most clock time in a lab/exam
setting because the command *looks* right and still doesn't do what you expect.

### Reading authentication response codes

nxc prints the raw NTSTATUS/Kerberos error, and it tells you something different from "wrong password"
more often than not:

| Response | What it actually means | What to do |
|---|---|---|
| `STATUS_LOGON_FAILURE` | Wrong username/password combination. | Keep spraying/guessing. |
| `STATUS_PASSWORD_MUST_CHANGE` | **Credential is correct** — the account is just forced to change its password at next logon. | This is a hit, not a miss. Follow up with `nxc smb <TARGET_IP> -u <USER> -p <OLD_PASS> -M change-password -o NEWPASS='<NEW_PASS>'`, or move straight to that protocol with the still-valid old password where a password change isn't required (e.g. some WinRM/LDAP paths). |
| `STATUS_ACCOUNT_DISABLED` | Username is real but the account (often `guest`) is disabled. | Don't retry this account; it's a dead end regardless of password. Switch from `guest` to a null session or a made-up username with a blank password instead. |
| `STATUS_ACCOUNT_LOCKED_OUT` | You (or someone else) already tripped the lockout policy on this account. | Stop spraying immediately — further attempts just extend the lockout window and are loud. |
| `STATUS_ACCOUNT_RESTRICTED` | Logon-hours, workstation restrictions, or (commonly) NTLM being disabled for the domain/account are blocking **NTLM** specifically. | Retry the identical command with `-k` (Kerberos) — see Scenario 2 step 1. |
| `STATUS_USER_SESSION_DELETED` / "session error" on an unauthenticated `--shares` | Totally unauthenticated listing isn't permitted, independent of whether a null or guest session works. | Try null (`-u '' -p ''`) and guest (`-u 'guest' -p ''`) explicitly — see Scenario 1 step 2 — rather than reading this as "no SMB access at all." |

### Password-spray file pairing: `-u`/`-p` with files, `--no-bruteforce`, `--continue-on-success`

Both `-u` and `-p` accept a file. What nxc does with two files depends on one flag, and getting it backwards
either runs a much louder/slower spray than you meant or misses the hit you were looking for entirely:

- `-u users.txt -p 'OnePassword'` — the classic spray: tries the one password against every user in the
  file. Safe default for "I have a guessed/default/seasonal password, who has it."
- `-u users.txt -p passwords.txt` (no `--no-bruteforce`) — **full cross-product**: every user tried against
  every password. This is `len(users) × len(passwords)` auth attempts — fine for a handful of candidates,
  a lockout risk if either file is long. Check `--pass-pol` first (Scenario 1 step 4).
- `-u users.txt -p passwords.txt --no-bruteforce` — **paired by line position**: `users.txt` line 1 is
  tried only with `passwords.txt` line 1, line 2 with line 2, and so on. This is what you want for
  username-as-password tests (`-u users.txt -p users.txt --no-bruteforce`) or when you've derived one
  specific candidate password per specific user and don't want nxc testing them against each other.
- `--continue-on-success` — without it, nxc stops at the very first valid credential found. Add it any
  time more than one account might be vulnerable (a default-password reset, a RID-brute-derived userlist
  sprayed with a blank or known password) or you want every valid pairing in one pass instead of re-running
  per hit.

### gMSA, LAPS and Kerberoast output feed straight into other tools

`--gmsa` (LDAP) and the `laps` module both print cleartext passwords directly — pipe straight into the next
`nxc ... -u <ACCOUNT> -p '<RECOVERED_PASS>'` validation. `--kerberoasting <file>` and `--asreproast <file>`
instead write hashcat-format hashes (modes `13100` and `18200` respectively) — they need an offline cracking
step before they're usable, they don't hand you a cleartext password on their own.


## Module quick reference, by situation

Start from what you already hold and read down.

- :material-lock-open-variant: [You have no credential yet](#you-have-no-credential-yet)
- :material-account-key: [You have a valid credential (domain or local, non-admin)](#you-have-a-valid-credential-domain-or-local-non-admin)
- :material-shield-crown: [You have admin-level access](#you-have-admin-level-access)

## You have no credential yet

<p class="nxc-badges"><span class="nxc-badge nb-none">No cred</span></p>

Nothing authenticated yet. These either need no credential at all, or only check for a vulnerability/misconfiguration pre-auth. Run these first on any new target — some of them (`gpp_password`, `timeroast`, `zerologon`) can hand you a credential outright.

### :material-radar: Discovery (no credential yet)

**[`test_connection`](../modules/test-connection.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">mssql</span>

> Quick reachability check before running heavier modules against a host.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

### :material-bug-check: Vulnerability checks

**[`ms17-010`](../modules/ms17-010.md)** <span class="nxc-badge nb-proto">smb</span>

> Checks EternalBlue (MS17-010) exposure; combine with a dedicated exploit, not included here.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">vuln status</span></p>

**[`mssql_cbt`](../modules/mssql-cbt.md)** <span class="nxc-badge nb-proto">mssql</span>

> Checks whether Channel Binding (EPA) is enabled, relevant for NTLM relay to MSSQL.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">vuln status</span></p>

**[`smbghost`](../modules/smbghost.md)** <span class="nxc-badge nb-proto">smb</span>

> Checks SMBGhost (CVE-2020-0796) exposure via SMB 3.1.1 compression support.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">vuln status</span></p>

**[`zerologon`](../modules/zerologon.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span>

> Checks CVE-2020-1472 exposure. Treat exploitation as a one-way, high-impact action.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">vuln status</span></p>

### :material-key-variant: Credential access / looting

**[`timeroast`](../modules/timeroast.md)** <span class="nxc-badge nb-proto">smb</span>

> Harvests crackable hashes for computer/trust accounts via NTP authentication, without any AD credential.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">hashes</span></p>


## You have a valid credential (domain or local, non-admin)

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span></p>

Any domain or local account, no admin rights. Most of what you can do here is read-only recon and looting of secrets that were left somewhere a regular user can reach. A few modules need something more specific on top of a credential (a writable share, a SQL login, a coercion listener) — that extra requirement is called out on each one.

### :material-bug-check: Vulnerability checks

**[`badsuccessor`](../modules/badsuccessor.md)** <span class="nxc-badge nb-proto">ldap</span>

> Checks for the dMSA (delegated Managed Service Account) condition behind the BadSuccessor issue by reviewing permissions on OUs.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">vuln status</span></p>

**[`coerce_plus`](../modules/coerce-plus.md)** <span class="nxc-badge nb-proto">smb</span> — needs **a listener you control (for coercion)** on top of this

> Without LISTENER it only checks whether coercion RPC interfaces are reachable; with ALWAYS and a LISTENER it actually triggers them.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">vuln status</span> <span class="nxc-badge nb-prod-hot">NTLM capture</span></p>

**[`nopac`](../modules/nopac.md)** <span class="nxc-badge nb-proto">smb</span>

> Checks for the sAMAccountName spoofing issue (CVE-2021-42278/42287, noPac).

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">vuln status</span></p>

**[`ntlmsign`](../modules/ntlmsign.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">ldap</span>

> Tests whether NTLM signing is actually enforced on the target (KB5135557 / ServerRequireNtlmSign), beyond what SMB negotiation reports.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">vuln status</span></p>

**[`printnightmare`](../modules/printnightmare.md)** <span class="nxc-badge nb-proto">smb</span>

> Checks PrintNightmare (CVE-2021-1675/34527) exposure.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">vuln status</span></p>

**[`reauth_swap`](../modules/reauth-swap.md)** <span class="nxc-badge nb-proto">smb</span> — needs **a second account to test with** on top of this

> Checks whether SMB signing enforcement can be bypassed by swapping the authenticated user mid-session.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">vuln status</span></p>

**[`remove-mic`](../modules/remove-mic.md)** <span class="nxc-badge nb-proto">smb</span>

> Checks CVE-2019-1040 (NTLM MIC removal relay) exposure.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">vuln status</span></p>

**[`webdav`](../modules/webdav.md)** <span class="nxc-badge nb-proto">smb</span>

> WebClient running is a prerequisite for several WebDAV-based coercion/relay tricks.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">vuln status</span></p>

### :material-format-list-bulleted: Enumeration (have a valid credential)

**[`adcs`](../modules/adcs.md)** <span class="nxc-badge nb-proto">ldap</span>

> First step of the AD CS workflow. Lists enrollment services (CAs) and template names, which feed later template review.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">domain info</span></p>

**[`certipy-find`](../modules/certipy-find.md)** <span class="nxc-badge nb-proto">ldap</span>

> Wraps Certipy's find logic inside nxc. By default only vulnerable templates are shown; options export text/csv/json.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">domain info</span> <span class="nxc-badge nb-prod">files</span></p>

**[`daclread`](../modules/daclread.md)** <span class="nxc-badge nb-proto">ldap</span>

> Reads and can back up the DACL of an AD object. Useful for spotting ACL-based paths (GenericAll, WriteDacl, etc.) on a specific target or principal.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">domain info</span> <span class="nxc-badge nb-prod">files</span></p>

**[`dns-nonsecure`](../modules/dns-nonsecure.md)** <span class="nxc-badge nb-proto">ldap</span>

> Finds AD-integrated DNS zones allowing nonsecure dynamic updates.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">domain info</span></p>

**[`dump-computers`](../modules/dump-computers.md)** <span class="nxc-badge nb-proto">ldap</span>

> Lists FQDN and operating system of all computer objects; good for building target lists.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`entra-id`](../modules/entra-id.md)** <span class="nxc-badge nb-proto">ldap</span>

> Finds the Entra ID (Azure AD Connect) sync server so it can be targeted with the msol module.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`enum_av`](../modules/enum-av.md)** <span class="nxc-badge nb-proto">smb</span>

> Identifies installed AV/EDR products — run this before choosing a credential-dumping module to pick an opsec-safe path.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`enum_ca`](../modules/enum-ca.md)** <span class="nxc-badge nb-proto">smb</span>

> Finds ADCS Certificate Authorities over SMB/RPC rather than LDAP; complements adcs.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`enum_cve`](../modules/enum-cve.md)** <span class="nxc-badge nb-proto">smb</span>

> Flags common exploitable CVEs from OS version/UBR; good first-touch triage module.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`enum_impersonate`](../modules/enum-impersonate.md)** <span class="nxc-badge nb-proto">mssql</span> — needs **a SQL login** on top of this

> Lists logins that can be impersonated (IMPERSONATE permission).

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">domain info</span></p>

**[`enum_links`](../modules/enum-links.md)** <span class="nxc-badge nb-proto">mssql</span> — needs **a SQL login** on top of this

> Lists linked servers and how their logins are mapped.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">domain info</span></p>

**[`enum_logins`](../modules/enum-logins.md)** <span class="nxc-badge nb-proto">mssql</span> — needs **a SQL login** on top of this

> Lists SQL, domain and local logins on the instance.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">domain info</span></p>

**[`find-computer`](../modules/find-computer.md)** <span class="nxc-badge nb-proto">ldap</span>

> Searches computer objects by text.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`get-network`](../modules/get-network.md)** <span class="nxc-badge nb-proto">ldap</span>

> Dumps DNS records and IPs from AD-integrated DNS.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`get-scriptpath`](../modules/get-scriptpath.md)** <span class="nxc-badge nb-proto">ldap</span>

> Lists users' scriptPath logon script attribute; scripts on writable shares are a modification target.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">domain info</span></p>

**[`gpp_privileges`](../modules/gpp-privileges.md)** <span class="nxc-badge nb-proto">smb</span>

> Extracts restricted-group/privilege GPO settings, useful for finding who was granted local admin via GPO.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">domain info</span></p>

**[`groupmembership`](../modules/groupmembership.md)** <span class="nxc-badge nb-proto">ldap</span>

> Shows the groups a user belongs to.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">domain info</span></p>

**[`ioxidresolver`](../modules/ioxidresolver.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span>

> Finds additional network interfaces of a host via the DCOM OXID resolver, useful for multi-homed pivot discovery.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`maq`](../modules/maq.md)** <span class="nxc-badge nb-proto">ldap</span>

> Reads ms-DS-MachineAccountQuota and related privilege settings that decide whether add-computer will work.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">domain info</span></p>

**[`obsolete`](../modules/obsolete.md)** <span class="nxc-badge nb-proto">ldap</span>

> Lists computer objects running obsolete operating systems.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`sccm`](../modules/sccm.md)** <span class="nxc-badge nb-proto">ldap</span>

> Locates SCCM/MECM infrastructure (site servers, management points) through the System Management container.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`spider_plus`](../modules/spider-plus.md)** <span class="nxc-badge nb-proto">smb</span>

> Best first pass for share-content recon; produces a JSON manifest of files you can later target with --get-file.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">files</span></p>

**[`spooler`](../modules/spooler.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span>

> Flags whether the Print Spooler is running, a prerequisite for several coercion attacks (PrinterBug).

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`subnets`](../modules/subnets.md)** <span class="nxc-badge nb-proto">ldap</span>

> Lists AD Sites and Subnets, useful for scoping internal ranges.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">domain info</span></p>

**[`tombstone`](../modules/tombstone.md)** <span class="nxc-badge nb-proto">ldap</span>

> Query, restore or delete objects in the Deleted Objects container.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">domain info</span></p>

**[`whoami`](../modules/whoami.md)** <span class="nxc-badge nb-proto">ldap</span>

> Shows details of a given user (groups, flags, attributes).

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">domain info</span></p>

### :material-key-variant: Credential access / looting

**[`aws-credentials`](../modules/aws-credentials.md)** <span class="nxc-badge nb-proto">ssh</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">winrm</span>

> Searches default AWS CLI/SDK credential file locations on Linux and Windows.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod">files</span></p>

**[`get-desc-users`](../modules/get-desc-users.md)** <span class="nxc-badge nb-proto">ldap</span>

> Dumps user description attributes, which sometimes contain passwords. See also user-desc for a more configurable version.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`get-info-users`](../modules/get-info-users.md)** <span class="nxc-badge nb-proto">ldap</span>

> Dumps the info attribute of users, which sometimes holds passwords.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`get-unixUserPassword`](../modules/get-unixuserpassword.md)** <span class="nxc-badge nb-proto">ldap</span>

> Reads unixUserPassword for all users.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod-hot">hashes</span></p>

**[`get-userPassword`](../modules/get-userpassword.md)** <span class="nxc-badge nb-proto">ldap</span>

> Reads userPassword for all users.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod-hot">hashes</span></p>

**[`gpp_autologin`](../modules/gpp-autologin.md)** <span class="nxc-badge nb-proto">smb</span>

> Classic GPP autologon credential extraction from SYSVOL.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`gpp_password`](../modules/gpp-password.md)** <span class="nxc-badge nb-proto">smb</span>

> The classic cPassword GPP extraction (MS14-025). Always run this against a DC early.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`laps`](../modules/laps.md)** <span class="nxc-badge nb-proto">ldap</span> — needs **read rights on LAPS attributes** on top of this

> Reads every LAPS password the current account is allowed to read. Plain LAPS and Windows LAPS are both handled.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`mssql_dumper`](../modules/mssql-dumper.md)** <span class="nxc-badge nb-proto">mssql</span> — needs **a SQL login** on top of this

> Searches all databases for sensitive data using presets, regex or LIKE patterns.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod">files</span></p>

**[`slinky`](../modules/slinky.md)** <span class="nxc-badge nb-proto">smb</span> — needs **write access to a share** on top of this

> Lighter-weight sibling of drop-sc/drop-library-ms/scuffy for coercing NTLM auth via share icon rendering. Not in the official wiki — found by reading nxc/modules/slinky.py directly.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">NTLM capture</span></p>

**[`user-desc`](../modules/user-desc.md)** <span class="nxc-badge nb-proto">ldap</span>

> Configurable description search (filters, keyword lists) for secrets left in user descriptions.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

### :material-arrow-up-bold-box: Privilege escalation / abuse

**[`add-computer`](../modules/add-computer.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">ldap</span> — needs **available Machine Account Quota** on top of this

> Creates a machine account you control, a building block for RBCD and relay-based chains. Check MAQ first with the maq module.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">config change</span> <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`change-password`](../modules/change-password.md)** <span class="nxc-badge nb-proto">smb</span>

> Change or reset a user's password through SAMR/Kerberos.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">config change</span></p>

**[`drop-library-ms`](../modules/drop-library-ms.md)** <span class="nxc-badge nb-proto">smb</span> — needs **write access to a share** on top of this

> Leaves a .library-ms file whose icon points to your listener, capturing NTLMv2 when a victim interacts with the share.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">NTLM capture</span></p>

**[`drop-sc`](../modules/drop-sc.md)** <span class="nxc-badge nb-proto">smb</span> — needs **write access to a share** on top of this

> Same coercion idea as drop-library-ms but with searchConnector-ms.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">NTLM capture</span></p>

**[`link_enable_cmdshell`](../modules/link-enable-cmdshell.md)** <span class="nxc-badge nb-proto">mssql</span> — needs **a SQL login, a linked SQL server** on top of this

> Remote equivalent of enable_cmdshell.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">config change</span></p>

**[`modify-group`](../modules/modify-group.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">ldap</span> — needs **write rights on a group** on top of this

> Adds or removes a user or computer from a group via SAMR (SMB) or LDAP. Needs write rights on the group.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">config change</span></p>

**[`mssql_coerce`](../modules/mssql-coerce.md)** <span class="nxc-badge nb-proto">mssql</span> — needs **a SQL login, a listener you control (for coercion)** on top of this

> SQL-based coercion of the service account's NTLM authentication.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">NTLM capture</span></p>

**[`mssql_priv`](../modules/mssql-priv.md)** <span class="nxc-badge nb-proto">mssql</span> — needs **a SQL login** on top of this

> Enumerate (ACTION=enum_priv) and exploit (privesc/rollback) MSSQL privilege paths such as impersonation and ownership chains.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">config change</span></p>

**[`pre2k`](../modules/pre2k.md)** <span class="nxc-badge nb-proto">ldap</span>

> Finds pre-created computer accounts whose password is predictable (lowercase hostname) and requests TGTs for them.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">tickets</span> <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`raisechild`](../modules/raisechild.md)** <span class="nxc-badge nb-proto">ldap</span> — needs **admin on a child domain** on top of this

> Child-to-parent domain compromise through trust abuse (equivalent to Impacket raiseChild). Requires admin on the child domain.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">tickets</span> <span class="nxc-badge nb-prod-hot">hashes</span></p>

**[`resetnightmare`](../modules/resetnightmare.md)** <span class="nxc-badge nb-proto">ldap</span>

> Exploits the issue tracked as CVE-2026-27912 (Kerberos change-password handling) to reset a target account's password. Lab-test before use; only run against systems you are authorized to test.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">config change</span></p>

**[`scuffy`](../modules/scuffy.md)** <span class="nxc-badge nb-proto">smb</span> — needs **write access to a share** on top of this

> Legacy .scf icon-coercion module, same family as slinky/drop-sc.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">NTLM capture</span></p>

**[`shadow-creds`](../modules/shadow-creds.md)** <span class="nxc-badge nb-proto">ldap</span> — needs **write rights on msDS-KeyCredentialLink** on top of this

> Manage Shadow Credentials on a user or computer. Backup/revert exist so the original attribute value can be restored.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">config change</span> <span class="nxc-badge nb-prod-hot">tickets</span></p>

### :material-flash: Execution / shells

**[`exec_on_link`](../modules/exec-on-link.md)** <span class="nxc-badge nb-proto">mssql</span> — needs **a SQL login, a linked SQL server** on top of this

> Pivot through linked servers.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">shell</span></p>

**[`link_xpcmd`](../modules/link-xpcmd.md)** <span class="nxc-badge nb-proto">mssql</span> — needs **a SQL login, a linked SQL server** on top of this

> Run OS commands on a linked SQL server.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">shell</span></p>


## You have admin-level access

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span></p>

Local admin on the target, admin on a DC, SQL sysadmin, or Backup Operator membership. This is where lsass/NTDS dumping, service exec and most privilege-abuse modules live. Prefer the quieter options (`masky`, `dpapi_hash`) over the loud ones (`procdump`, `nanodump`) when opsec matters — `enum_av` tells you what's watching before you choose.

### :material-bug-check: Vulnerability checks

**[`ntlmv1`](../modules/ntlmv1.md)** <span class="nxc-badge nb-proto">smb</span>

> Flags hosts with LmCompatibilityLevel < 3 (NTLMv1 enabled), a relay/crack target.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">vuln status</span></p>

### :material-format-list-bulleted: Enumeration (have a valid credential)

**[`bitlocker`](../modules/bitlocker.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span>

> Reports BitLocker protection status per volume.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`enum_dns`](../modules/enum-dns.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span>

> Dumps DNS records via WMI on an AD-integrated DNS server; needs admin.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`enum_interfaces`](../modules/enum-interfaces.md)** <span class="nxc-badge nb-proto">smb</span>

> Lists network interfaces/IP configuration, useful for pivot planning.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`get_netconnections`](../modules/get-netconnections.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span>

> Lists active network connections, an alternative to netstat without a shell.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`hyperv-host`](../modules/hyperv-host.md)** <span class="nxc-badge nb-proto">smb</span>

> Identifies the Hyper-V host of a VM, useful for finding hypervisor targets.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`install_elevated`](../modules/install-elevated.md)** <span class="nxc-badge nb-proto">smb</span>

> Checks AlwaysInstallElevated, a classic local-privesc misconfiguration, remotely across many hosts at once.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`keepass_discover`](../modules/keepass-discover.md)** <span class="nxc-badge nb-proto">smb</span>

> Finds KeePass installs/config/db files as a precursor to keepass_trigger.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span> <span class="nxc-badge nb-prod">files</span></p>

**[`lockscreendoors`](../modules/lockscreendoors.md)** <span class="nxc-badge nb-proto">smb</span>

> Detects lock-screen backdoors (sticky-keys style persistence) by checking replaced accessibility binaries.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`onelogon`](../modules/onelogon.md)** <span class="nxc-badge nb-proto">smb</span>

> Finds machine accounts vulnerable to the OneLogon GPO misconfiguration.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`presence`](../modules/presence.md)** <span class="nxc-badge nb-proto">smb</span>

> Finds where Domain/Enterprise Admins have sessions, useful for hunting a path to a DA session to dump.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`reg-query`](../modules/reg-query.md)** <span class="nxc-badge nb-proto">smb</span>

> General-purpose remote registry query/delete tool.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`runasppl`](../modules/runasppl.md)** <span class="nxc-badge nb-proto">smb</span>

> Checks whether RunAsPPL (LSA protection) is enabled, which affects whether lsass-dump modules will work.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`sccm-recon6`](../modules/sccm-recon6.md)** <span class="nxc-badge nb-proto">smb</span>

> Identifies SCCM Distribution Points / Primary Site Servers via registry (SCCM RECON-6 technique).

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`uac`](../modules/uac.md)** <span class="nxc-badge nb-proto">smb</span>

> Reports the UAC configuration of a host.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span></p>

**[`wcc`](../modules/wcc.md)** <span class="nxc-badge nb-proto">smb</span>

> Batches a set of common Windows hardening checks (similar to a mini security baseline) in one pass.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">host info</span> <span class="nxc-badge nb-prod">files</span></p>

### :material-key-variant: Credential access / looting

**[`dpapi_hash`](../modules/dpapi-hash.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span> <span class="nxc-badge nb-proto">winrm</span> <span class="nxc-badge nb-proto">mssql</span>

> Extracts DPAPI masterkey hashes for offline cracking (feeds secretsdump-style DPAPI decryption).

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">hashes</span></p>

**[`eventlog_creds`](../modules/eventlog-creds.md)** <span class="nxc-badge nb-proto">smb</span>

> Scans event IDs 4688/Sysmon process-creation for passwords passed on the command line.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`handlekatz`](../modules/handlekatz.md)** <span class="nxc-badge nb-proto">smb</span>

> lsass-dump via handle duplication, avoiding a direct process-open on lsass.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">hashes</span> <span class="nxc-badge nb-prod">files</span></p>

**[`iis`](../modules/iis.md)** <span class="nxc-badge nb-proto">smb</span>

> Reads IIS application pool identity passwords from configuration.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`keepass_trigger`](../modules/keepass-trigger.md)** <span class="nxc-badge nb-proto">smb</span> — needs **KeePass running on the target** on top of this

> Exports the KeePass DB in cleartext by planting an export trigger.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`lsassy`](../modules/lsassy.md)** <span class="nxc-badge nb-proto">smb</span>

> The most common lsass-dump-and-parse module; pick METHOD to dodge specific EDR signatures.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">hashes</span></p>

**[`masky`](../modules/masky.md)** <span class="nxc-badge nb-proto">smb</span> — needs **a usable ADCS enrollment template** on top of this

> Gets a user's NT hash via an ADCS certificate instead of touching lsass — much quieter than lsassy/procdump.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`mobaxterm`](../modules/mobaxterm.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span> <span class="nxc-badge nb-proto">winrm</span> <span class="nxc-badge nb-proto">mssql</span>

> Extracts saved MobaXterm session passwords.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`mremoteng`](../modules/mremoteng.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span> <span class="nxc-badge nb-proto">winrm</span> <span class="nxc-badge nb-proto">mssql</span>

> Extracts and decrypts mRemoteNG saved connection passwords.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`msol`](../modules/msol.md)** <span class="nxc-badge nb-proto">smb</span>

> Recovers the MSOL/Entra Connect sync account's cleartext password, which usually has DCSync rights.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`nanodump`](../modules/nanodump.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">mssql</span>

> Alternative lsass-dump method to lsassy/procdump when those are signatured.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">hashes</span></p>

**[`notepad`](../modules/notepad.md)** <span class="nxc-badge nb-proto">smb</span>

> Recovers unsaved Notepad content left in tab-state binary files.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">files</span></p>

**[`notepad++`](../modules/notepad-plus-plus.md)** <span class="nxc-badge nb-proto">smb</span>

> Same idea as notepad, for Notepad++'s unsaved-file cache.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">files</span></p>

**[`ntds-dump-raw`](../modules/ntds-dump-raw.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span> <span class="nxc-badge nb-proto">winrm</span> — needs **admin specifically on a DC** on top of this

> Use when vss/drsuapi NTDS dumping is blocked or monitored.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">ntds</span></p>

**[`ntdsutil`](../modules/ntdsutil.md)** <span class="nxc-badge nb-proto">smb</span> — needs **admin specifically on a DC** on top of this

> NTDS dump using the built-in ntdsutil IFM method as an alternative to --ntds.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">ntds</span></p>

**[`powershell_history`](../modules/powershell-history.md)** <span class="nxc-badge nb-proto">smb</span>

> Looks for secrets typed into PowerShell by past interactive sessions.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod">files</span></p>

**[`procdump`](../modules/procdump.md)** <span class="nxc-badge nb-proto">smb</span>

> Classic lsass dump via Sysinternals procdump + pypykatz parsing.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">hashes</span></p>

**[`putty`](../modules/putty.md)** <span class="nxc-badge nb-proto">smb</span>

> Finds PuTTY-saved SSH private keys.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">files</span></p>

**[`rclone`](../modules/rclone.md)** <span class="nxc-badge nb-proto">smb</span>

> Common exfil-tool config credential recovery.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`rdcman`](../modules/rdcman.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span> <span class="nxc-badge nb-proto">winrm</span> <span class="nxc-badge nb-proto">mssql</span>

> Extracts Sysinternals RDCMan saved RDP credentials.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`recent_files`](../modules/recent-files.md)** <span class="nxc-badge nb-proto">smb</span>

> Quick loot pass for interesting recently-touched files.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">files</span></p>

**[`recyclebin`](../modules/recyclebin.md)** <span class="nxc-badge nb-proto">smb</span>

> Looks for sensitive deleted-but-recoverable files.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">files</span></p>

**[`reg-winlogon`](../modules/reg-winlogon.md)** <span class="nxc-badge nb-proto">smb</span>

> Reads DefaultUserName/DefaultPassword autologon credentials from the registry.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`security-questions`](../modules/security-questions.md)** <span class="nxc-badge nb-proto">smb</span>

> Retrieves Windows security question answers, sometimes reused as passwords.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`snipped`](../modules/snipped.md)** <span class="nxc-badge nb-proto">smb</span>

> Recovers recent screenshots that may contain sensitive on-screen data.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">files</span></p>

**[`teams_localdb`](../modules/teams-localdb.md)** <span class="nxc-badge nb-proto">smb</span>

> Pulls the Teams SSO auth cookie, which can be reused to access Teams/Graph as the user.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`veeam`](../modules/veeam.md)** <span class="nxc-badge nb-proto">smb</span>

> Veeam backup server credentials are frequently domain admin — high-value target when present.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`vnc`](../modules/vnc.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span> <span class="nxc-badge nb-proto">winrm</span>

> Recovers VNC passwords (weakly obfuscated DES) from common VNC implementations.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`wam`](../modules/wam.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span> <span class="nxc-badge nb-proto">winrm</span> <span class="nxc-badge nb-proto">mssql</span>

> Extracts cached Azure AD / Entra ID tokens left by Windows Account Manager.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod-hot">tickets</span></p>

**[`wifi`](../modules/wifi.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span> <span class="nxc-badge nb-proto">winrm</span> <span class="nxc-badge nb-proto">mssql</span>

> Pulls saved Wi-Fi PSKs from a host, useful when pivoting toward physical/network access.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

**[`winscp`](../modules/winscp.md)** <span class="nxc-badge nb-proto">smb</span>

> Decodes WinSCP saved site passwords.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">cleartext creds</span></p>

### :material-arrow-up-bold-box: Privilege escalation / abuse

**[`backup_operator`](../modules/backup-operator.md)** <span class="nxc-badge nb-proto">smb</span>

> Abuses Backup Operators group membership to dump the SAM/NTDS without full local admin.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">ntds</span> <span class="nxc-badge nb-prod-hot">hashes</span></p>

**[`enable_cmdshell`](../modules/enable-cmdshell.md)** <span class="nxc-badge nb-proto">mssql</span>

> Manually enables or disables xp_cmdshell. nxc's -x already toggles xp_cmdshell on and off automatically around each command, so you only need this module for deliberate manual control (e.g. leaving it enabled across several -x calls, or re-disabling it afterwards for opsec).

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">config change</span></p>

**[`hash_spider`](../modules/hash-spider.md)** <span class="nxc-badge nb-proto">smb</span> — needs **a BloodHound dataset already collected** on top of this

> Chains lsass dumping across a BloodHound-derived local-admin graph to spread laterally from one hash.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">hashes</span></p>

**[`impersonate`](../modules/impersonate.md)** <span class="nxc-badge nb-proto">smb</span>

> Lists logged-on users' tokens and lets you run a command as one of them.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">shell</span></p>

**[`rdp`](../modules/rdp.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span>

> Enables/disables RDP remotely so you can RDP into a host that normally has it off.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">config change</span></p>

**[`remote-uac`](../modules/remote-uac.md)** <span class="nxc-badge nb-proto">smb</span>

> Enable/disable remote UAC restrictions, which affects whether local admin accounts can be used remotely.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">config change</span></p>

**[`shadowrdp`](../modules/shadowrdp.md)** <span class="nxc-badge nb-proto">smb</span>

> Toggle RDP Shadow so another logged-on user's session can be viewed/controlled.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">config change</span></p>

**[`wdigest`](../modules/wdigest.md)** <span class="nxc-badge nb-proto">smb</span>

> Flip WDigest on to make future logons leave a crackable cleartext password in lsass.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod">config change</span></p>

### :material-flash: Execution / shells

**[`empire_exec`](../modules/empire-exec.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">mssql</span> — needs **an Empire listener** on top of this

> Executes an Empire C2 launcher via WMI/service exec.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">shell</span></p>

**[`met_inject`](../modules/met-inject.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">mssql</span> — needs **a Metasploit handler** on top of this

> Gets a Meterpreter session without dropping a file to disk.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">shell</span></p>

**[`pi`](../modules/pi.md)** <span class="nxc-badge nb-proto">smb</span>

> Runs a command as a specific logged-on user via process injection — alternative to impersonate for targeting one PID.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">shell</span></p>

**[`schtask_as`](../modules/schtask-as.md)** <span class="nxc-badge nb-proto">smb</span>

> Runs a command as another logged-on user via a scheduled task, an alternative to impersonate/pi.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">shell</span></p>

**[`web_delivery`](../modules/web-delivery.md)** <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">mssql</span> — needs **a Metasploit handler** on top of this

> One-liner style Metasploit shell delivery through nxc's exec mechanism.

<p class="nxc-badges">produces: <span class="nxc-badge nb-prod-hot">shell</span></p>

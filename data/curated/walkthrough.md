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

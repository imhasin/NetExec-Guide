# Protocol reference

Each protocol page lists its command-line flags and the modules that run on it. Click a column header to sort.

| Protocol | Modules | Role in an engagement |
|---|---|---|
| [`ftp`](ftp.md) | 0 | Credential spraying and anonymous-access checks against FTP services. |
| [`ldap`](ldap.md) | 30 | AD enumeration and attack-path discovery; mostly works with any valid domain credential,… |
| [`mssql`](mssql.md) | 22 | Credential spraying and lateral movement through SQL Server instances, including… |
| [`nfs`](nfs.md) | 0 | Unauthenticated share enumeration via UID/GID spoofing; a classic way to read files with… |
| [`rdp`](rdp.md) | 0 | Credential spraying, screenshotting and command exec against RDP where NLA is on or off. |
| [`smb`](smb.md) | 88 | Primary pivot/exec/loot protocol once you have any credential or hash. |
| [`ssh`](ssh.md) | 1 | Credential spraying and command exec against *nix hosts. |
| [`vnc`](vnc.md) | 0 | Credential spraying and screenshot of VNC services. |
| [`winrm`](winrm.md) | 9 | Exec and loot over WinRM/PowerShell remoting when 5985/5986 is open. |
| [`wmi`](wmi.md) | 15 | Admin-level enumeration/exec over DCOM/WMI; largely overlaps with SMB module set for… |

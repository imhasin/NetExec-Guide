# `aws-credentials`

> Search for aws credentials files.

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-credential-access">Cred access</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">ssh</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">winrm</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-key-variant: Credential access / looting |
| **Protocols** | `ssh`, `smb`, `winrm` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">cleartext creds</span> <span class="nxc-badge nb-prod">files</span> |

!!! tip "When to use it"

    Searches default AWS CLI/SDK credential file locations on Linux and Windows.

!!! success "Opsec — quiet"

    Reads files via SMB/SSH/WinRM; no admin needed.

??? note "Module options (`-o KEY=value`)"

    ```text
    SEARCH_PATH_LINUX       Linux location where to search for aws credentials related files
                            Default: "'/home/' '/tmp/'"

    SEARCH_PATH_WIN         Windows locations where to search for aws credentials related files
                            Default: "'C:\\Users\\', 'C:\\ProgramData\\AWSCLI\\', 'C:\\Temp\\'"
    ```

## Usage

=== "ssh"

    ```bash
    nxc ssh <target> -u <user> -p <pass> -M aws-credentials
    ```

=== "smb"

    ```bash
    nxc smb <target> -u <user> -p <pass> -M aws-credentials
    ```

=== "winrm"

    ```bash
    nxc winrm <target> -u <user> -p <pass> -M aws-credentials
    ```

## See also

[`ssh` protocol](../protocols/ssh.md) · [`smb` protocol](../protocols/smb.md) · [`winrm` protocol](../protocols/winrm.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/aws-credentials.py` (50 lines)</small>

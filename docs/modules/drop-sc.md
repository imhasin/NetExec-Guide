# `drop-sc`

> Drop a searchConnector-ms file on each writable share

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-arrow-up-bold-box: Privilege escalation / abuse |
| **Protocols** | `smb` |
| **Requires** | `share-write` |
| **Produces** | <span class="nxc-badge nb-prod-hot">NTLM capture</span> |

!!! warning "Extra prerequisite"

    On top of the access tier above, this needs **write access to a share**.

!!! tip "When to use it"

    Same coercion idea as drop-library-ms but with searchConnector-ms.

!!! danger "Opsec — loud"

    Writes a searchConnector-ms file to shares; triggers on Explorer indexing/browsing.

??? note "Module options (`-o KEY=value`)"

    ```text
    Technique discovered by @DTMSecurity and @domchell to remotely coerce an host to start WebClient service.
    https://dtm.uk/exploring-search-connectors-and-library-files-on-windows/
    Module by @zblurx
    URL         URL in the searchConnector-ms file, default https://rickroll
    CLEANUP     Cleanup (choices: True or False)
    SHARE       Specify a share to target
    FILENAME    Specify the filename used WITHOUT the extension searchConnector-ms (it's automatically added), default is "Documents"
    ```

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M drop-sc
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/drop-sc.py` (81 lines)</small>

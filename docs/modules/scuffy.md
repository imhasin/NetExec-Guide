# `scuffy`

> Creates and dumps an arbitrary .scf file with the icon property containing a UNC path to the declared SMB server against all writeable shares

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

    Legacy .scf icon-coercion module, same family as slinky/drop-sc.

!!! danger "Opsec — loud"

    Writes a .scf file to each writable share; triggers on folder browsing in old Explorer versions.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `SERVER` | IP of the SMB server |
    | `NAME` | SCF file name |
    | `CLEANUP` | Cleanup (choices: True or False) |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M scuffy -o SERVER=<value>
```

Options: `SERVER`, `NAME`, `CLEANUP` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/scuffy.py` (76 lines)</small>

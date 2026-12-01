# `hash_spider`

> Dump lsass recursively from a given hash using BH to find local admins

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-arrow-up-bold-box: Privilege escalation / abuse |
| **Protocols** | `smb` |
| **Requires** | `admin-cred`, `bloodhound-data` |
| **Produces** | <span class="nxc-badge nb-prod-hot">hashes</span> |

!!! warning "Extra prerequisite"

    On top of the access tier above, this needs **a BloodHound dataset already collected**.

!!! tip "When to use it"

    Chains lsass dumping across a BloodHound-derived local-admin graph to spread laterally from one hash.

!!! danger "Opsec — loud"

    Recursively re-dumps lsass across hosts; very noisy, many admin logons.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `METHOD` | Method to use to dump lsass.exe with lsassy |
    | `RESET_DUMPED` | Allows re-dumping of hosts. (Default: False) |
    | `RESET` | Reset DB. (Default: False) |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M hash_spider -o METHOD=<value>
```

Options: `METHOD`, `RESET_DUMPED`, `RESET` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/hash_spider.py` (319 lines)</small>

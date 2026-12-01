# `hyperv-host`

> Performs a registry query on the VM to lookup its HyperV Host

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> |

!!! tip "When to use it"

    Identifies the Hyper-V host of a VM, useful for finding hypervisor targets.

!!! note "Opsec / footprint"

    Remote registry read.

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M hyperv-host
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/hyperv-host.py` (53 lines)</small>

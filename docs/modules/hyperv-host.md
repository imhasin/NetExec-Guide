# hyperv-host

`Admin-tier` · protocols: `smb` · category: Enumeration

Performs a registry query on the VM to lookup its HyperV Host

- **Phase:** `enumeration`
- **Requires:** admin-cred
- **Produces:** host-info

## Opsec

Remote registry read.

## Notes

Identifies the Hyper-V host of a VM, useful for finding hypervisor targets.

## Example

```bash
nxc smb <target> -u user -p pass -M hyperv-host
```

Source: `nxc/modules/hyperv-host.py` (53 lines)
# `impersonate`

> List and impersonate tokens to run command as locally logged on users

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-arrow-up-bold-box: Privilege escalation / abuse |
| **Protocols** | `smb` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod-hot">shell</span> |

!!! tip "When to use it"

    Lists logged-on users' tokens and lets you run a command as one of them.

!!! danger "Opsec — loud"

    Token manipulation and process injection on the target; heavily monitored behavior by EDR.

??? note "Module options (`-o KEY=value`)"

    | Option | Description |
    |---|---|
    | `TOKEN` | // Token id to usurp |
    | `EXEC` | // Command to exec |
    | `IMP_EXE` | // Path to the Impersonate binary on your local computer |

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M impersonate -o TOKEN=<value>
```

Options: `TOKEN`, `EXEC`, `IMP_EXE` — pass with `-o KEY=value`.

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/impersonate.py` (110 lines)</small>

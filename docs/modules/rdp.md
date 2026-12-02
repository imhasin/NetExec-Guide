# `rdp`

> Enables/Disables RDP

<p class="nxc-badges"><span class="nxc-badge nb-admin">Admin</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">wmi</span></p>

| | |
|---|---|
| **Access tier** | You have admin-level access |
| **Phase** | :material-arrow-up-bold-box: Privilege escalation / abuse |
| **Protocols** | `smb`, `wmi` |
| **Requires** | `admin-cred` |
| **Produces** | <span class="nxc-badge nb-prod">config change</span> |

!!! tip "When to use it"

    Enables/disables RDP remotely so you can RDP into a host that normally has it off.

!!! note "Opsec / footprint"

    Modifies fDenyTSConnections via registry/WMI; an obvious config change if monitored.

??? note "Module options (`-o KEY=value`)"

    ```text
    ACTION          Enable/Disable RDP (choices: enable, disable, enable-ram, disable-ram)
    METHOD          wmi(ncacn_ip_tcp)/smb(ncacn_np) (choices: wmi, smb, default is wmi)
    OLD             For old version system (under NT6, like: server 2003)
    DCOM-TIMEOUT    Set the Dcom connection timeout for WMI method (Default is 10 seconds)
    nxc smb 192.168.1.1 -u {user} -p {password} -M rdp -o ACTION={enable, disable, enable-ram, disable-ram} {OLD=true} {DCOM-TIMEOUT=5}
    nxc smb 192.168.1.1 -u {user} -p {password} -M rdp -o METHOD=smb ACTION={enable, disable, enable-ram, disable-ram}
    nxc smb 192.168.1.1 -u {user} -p {password} -M rdp -o METHOD=wmi ACTION={enable, disable, enable-ram, disable-ram} {OLD=true} {DCOM-TIMEOUT=5}
    ```

## Usage

=== "smb"

    ```bash
    nxc smb <target> -u <user> -p <pass> -M rdp
    ```

=== "wmi"

    ```bash
    nxc wmi <target> -u <user> -p <pass> -M rdp
    ```

## See also

[`smb` protocol](../protocols/smb.md) · [`wmi` protocol](../protocols/wmi.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/rdp.py` (349 lines)</small>

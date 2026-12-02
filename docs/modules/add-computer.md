# `add-computer`

> Adds or deletes a domain computer via SAMR (SMB) or LDAP

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-privilege-escalation">Privesc</span> <span class="nxc-badge nb-cat">Privilege Escalation</span> <span class="nxc-badge nb-proto">smb</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-arrow-up-bold-box: Privilege escalation / abuse |
| **Protocols** | `smb`, `ldap` |
| **Requires** | `valid-cred`, `machine-account-quota` |
| **Produces** | <span class="nxc-badge nb-prod">config change</span> <span class="nxc-badge nb-prod-hot">cleartext creds</span> |

!!! warning "Extra prerequisite"

    On top of the access tier above, this needs **available Machine Account Quota**.

!!! tip "When to use it"

    Creates a machine account you control, a building block for RBCD and relay-based chains. Check MAQ first with the maq module.

!!! note "Opsec / footprint"

    Creates a computer object (audit event 4741). Deleting it afterwards is possible with DELETE=True.

??? note "Module options (`-o KEY=value`)"

    ```text
    add-computer: Adds, deletes, or changes the password of a domain computer account.
    Uses SAMR when invoked with nxc smb.

    NAME        Computer name (required). Trailing '$' is added automatically.
    PASSWORD    Computer password (required for add/changepw).
    DELETE      Set to delete the computer account.
    CHANGEPW    Set to change an existing computer's password.

    Usage (same syntax for ldap):
        nxc smb  $DC-IP -u Username -p Password -M add-computer -o NAME="BADPC" PASSWORD="Password1"
        nxc smb  $DC-IP -u Username -p Password -M add-computer -o NAME="BADPC" DELETE=True
        nxc smb  $DC-IP -u Username -p Password -M add-computer -o NAME="BADPC" PASSWORD="Password2" CHANGEPW=True
    ```

## Usage

=== "smb"

    ```bash
    nxc smb <target> -u <user> -p <pass> -M add-computer
    ```

=== "ldap"

    ```bash
    nxc ldap <target> -u <user> -p <pass> -M add-computer
    ```

## See also

[`smb` protocol](../protocols/smb.md) · [`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/add-computer.py` (275 lines)</small>

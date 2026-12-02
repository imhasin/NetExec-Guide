# `find-computer`

> Finds computers in the domain via the provided text

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Enumeration</span> <span class="nxc-badge nb-proto">ldap</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `ldap` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">host info</span> |

!!! tip "When to use it"

    Searches computer objects by text.

!!! success "Opsec — quiet"

    LDAP reads.

??? note "Module options (`-o KEY=value`)"

    ```text
    TEXT    Search TEXT in the operating system or name of the computer.

    Examples:
    nxc ldap $DC-IP -u Username -p Password -M find-computer -o TEXT="server"
    nxc ldap $DC-IP -u Username -p Password -M find-computer -o TEXT="SQL"
    ```

## Usage

```bash
nxc ldap <target> -u <user> -p <pass> -M find-computer
```

## See also

[`ldap` protocol](../protocols/ldap.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/find-computer.py` (80 lines)</small>

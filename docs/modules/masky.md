# masky

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Remotely dump domain user credentials via an ADCS and a KDC

- **Phase:** `credential-access`
- **Requires:** admin-cred, adcs-template
- **Produces:** cleartext-creds

## Opsec

Requests a certificate and a TGT through ADCS/KDC; appears as normal certificate enrollment + Kerberos traffic.

## Notes

Gets a user's NT hash via an ADCS certificate instead of touching lsass — much quieter than lsassy/procdump.

## Module options

```text
CA              Certificate Authority Name (CA_SERVER\CA_NAME)
TEMPLATE        Template name allowing users to authenticate with (default: User)
DC_IP           IP Address of the domain controller
AGENT_EXE       Path to a custom executable masky agent to be deployed
```

## Example

```bash
nxc smb <target> -u user -p pass -M masky
```

Source: `nxc/modules/masky.py` (121 lines)
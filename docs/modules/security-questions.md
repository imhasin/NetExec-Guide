# security-questions

`Admin-tier` · protocols: `smb` · category: Credential Dumping

Gets security questions and answers for users on computer

- **Phase:** `credential-access`
- **Requires:** admin-cred
- **Produces:** cleartext-creds

## Opsec

Local account/registry read.

## Notes

Retrieves Windows security question answers, sometimes reused as passwords.

## Example

```bash
nxc smb <target> -u user -p pass -M security-questions
```

Source: `nxc/modules/security-questions.py` (129 lines)
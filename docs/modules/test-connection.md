# test_connection

`Admin-tier` · protocols: `smb`, `mssql` · category: Enumeration

Pings a host

- **Phase:** `discovery`
- **Requires:** none
- **Produces:** host-info

## Opsec

Simple ping/connectivity check.

## Notes

Quick reachability check before running heavier modules against a host.

## Module options

```text
HOST      Host to ping
```

## Example

```bash
nxc smb <target> -u user -p pass -M test_connection
```

Source: `nxc/modules/test_connection.py` (38 lines)
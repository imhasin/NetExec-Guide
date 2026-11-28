# spider_plus

`Low-priv` · protocols: `smb` · category: Credential Dumping

List files recursively and save a JSON share-file metadata to the 'OUTPUT_FOLDER'. See module options for finer configuration.

- **Phase:** `enumeration`
- **Requires:** valid-cred
- **Produces:** files

## Opsec

Walks every reachable share recursively; can be slow/noisy on large file servers — use EXCLUDE/MAX_FILE_SIZE to tune.

## Notes

Best first pass for share-content recon; produces a JSON manifest of files you can later target with --get-file.

## Module options

```text
List files recursively (excluding `EXCLUDE_FILTER` and `EXCLUDE_EXTS` extensions) and save JSON share-file metadata to the `OUTPUT_FOLDER`.
If `DOWNLOAD_FLAG`=True, download files smaller then `MAX_FILE_SIZE` to the `OUTPUT_FOLDER`.

DOWNLOAD_FLAG     Download all share folders/files (Default: False)
STATS_FLAG        Disable file/download statistics (Default: True)
EXCLUDE_EXTS      Case-insensitive extension filter to exclude (Default: ico,lnk)
EXCLUDE_FILTER    Case-insensitive filter to exclude folders/files (Default: print$,ipc$)
MAX_FILE_SIZE     Max file size to download (Default: 51200)
OUTPUT_FOLDER     Path of the local folder to save files (Default: NXC_PATH/nxc_spider_plus)
```

## Example

```bash
nxc smb <target> -u user -p pass -M spider_plus
```

Source: `nxc/modules/spider_plus.py` (527 lines)
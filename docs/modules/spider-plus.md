# `spider_plus`

> List files recursively and save a JSON share-file metadata to the 'OUTPUT_FOLDER'. See module options for finer configuration.

<p class="nxc-badges"><span class="nxc-badge nb-cred">Any cred</span> <span class="nxc-badge nb-ph-enumeration">Enumeration</span> <span class="nxc-badge nb-cat">Credential Dumping</span> <span class="nxc-badge nb-proto">smb</span></p>

| | |
|---|---|
| **Access tier** | You have a valid credential (domain or local, non-admin) |
| **Phase** | :material-format-list-bulleted: Enumeration (have a valid credential) |
| **Protocols** | `smb` |
| **Requires** | `valid-cred` |
| **Produces** | <span class="nxc-badge nb-prod">files</span> |

!!! tip "When to use it"

    Best first pass for share-content recon; produces a JSON manifest of files you can later target with --get-file.

!!! danger "Opsec — loud"

    Walks every reachable share recursively; can be slow/noisy on large file servers — use EXCLUDE/MAX_FILE_SIZE to tune.

??? note "Module options (`-o KEY=value`)"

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

## Usage

```bash
nxc smb <target> -u <user> -p <pass> -M spider_plus
```

## See also

[`smb` protocol](../protocols/smb.md) · [Methodology / kill-chain](../methodology/index.md)

---

<small>Source: `nxc/modules/spider_plus.py` (527 lines)</small>

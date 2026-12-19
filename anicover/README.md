# anicover

Sets Windows folder icons from AniList cover art.

Point it at a folder whose sub-folders are named after series. For each one,
anicover searches AniList's GraphQL API, picks the closest title with fuzzy
matching (romaji, English or native), downloads the cover, pads it to a square
256×256 `.ico` and applies it as the folder icon.

Lookups are cached in a JSON file so re-runs don't hit the API again, and
folders that already have an icon in the icon directory are reused.

## Requirements

- Windows (uses the Windows shell API to set folder icons)
- Python 3.8+

## Install

```powershell
cd anicover
pip install -r requirements.txt
pip install -e .
```

## Usage

```powershell
anicover D:\Videos\Series
```

Options:

| Option | Description |
| --- | --- |
| `--icons DIR` | Where covers and `.ico` files are saved (default: `<library>\ICO`) |
| `--cache FILE` | AniList lookup cache (default: `anilist_cache.json`) |
| `--ignore NAME ...` | Extra folder names to skip |
| `-v`, `--verbose` | Show debug output |

Run `anicover --help` for the full list.

## Notes

- Windows Explorer caches icons, so a change can take a moment (or an Explorer
  restart) to show up.
- If a folder gets the wrong cover, delete its `.ico` from the icon directory
  and its entry from the cache file, rename the folder to something closer to
  the official title, and run again.

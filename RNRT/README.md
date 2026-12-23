# reani

Rename subtitle files so they match their video files.

Most video players (mpv, VLC, MPC-HC) load a subtitle automatically when it has
the same base name as the video, e.g. `Episode 01.mkv` + `Episode 01.srt`.
Subtitle packs usually come with different names, so `reani` sorts the videos
and subtitles in a show folder in natural order (2 before 10) and renames each
subtitle after the video in the same position.

## Install

Requires Python 3.8+. No third-party packages.

```bash
cd RNRT
pip install -e .
```

## Usage

Your videos should live in one folder per show:

```
Shows/
├── Nature Docs/
│   ├── Nature Docs - 01.mkv
│   ├── Nature Docs - 02.mkv
│   ├── subs_ep01.srt
│   └── subs_ep02.srt
└── Cooking Show/
```

Preview the changes first with `--dry-run`:

```bash
reani --root "D:/Videos/Shows" --anime nature --ext .srt --dry-run
```

```
subs_ep01.srt -> Nature Docs - 01.srt
subs_ep02.srt -> Nature Docs - 02.srt
Dry run, no files changed.
```

Then run it again without `--dry-run` to rename the files.

| Option | Description |
| --- | --- |
| `-r, --root` | Folder with one subfolder per show. Defaults to `$REANI_ROOT`, or the current folder. |
| `-a, --anime` | Part of the show folder name (case-insensitive). Asked for if omitted; if several folders match you pick one from a list. |
| `-e, --ext` | Subtitle extension, e.g. `.srt` or `.ass`. Asked for if omitted. |
| `-i, --ignore` | Skip video files containing this text, e.g. `NCOP` for opening/ending extras. |
| `-n, --dry-run` | Print the planned renames without changing anything. |

Set `REANI_ROOT` once so you don't have to pass `--root` every time:

```powershell
setx REANI_ROOT "D:\Videos\Shows"
```

### Safety

- Nothing is renamed if the number of subtitles and videos differ; `reani`
  tells you both counts so you can fix the folder or use `--ignore`.
- Nothing is renamed if a target file name already exists.

## Tests

```bash
cd RNRT
python -m unittest -v
```

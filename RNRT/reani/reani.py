"""Rename subtitle files so they match the video files they belong to.

Video players load subtitles automatically when the subtitle file has the
same base name as the video (``Episode 01.mkv`` + ``Episode 01.srt``).
Subtitle packs rarely follow the naming of the video files, so ``reani``
sorts both lists in natural order and renames each subtitle after the video
in the same position.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path
from typing import Sequence

VIDEO_EXTENSIONS = ('.mp4', '.mkv', '.avi')
ROOT_ENV_VAR = 'REANI_ROOT'


def tryint(s: str) -> int | str:
    """Return ``s`` as an int if it is all digits, otherwise unchanged."""
    try:
        return int(s)
    except ValueError:
        return s


def alphanum_key(s: str) -> list[int | str]:
    """Turn a string into a list of string and number chunks.

    >>> alphanum_key('z23a')
    ['z', 23, 'a']
    """
    return [tryint(c) for c in re.split('([0-9]+)', s)]


def sort_nicely(items: list[str]) -> None:
    """Sort ``items`` in place the way humans expect (2 before 10)."""
    items.sort(key=alphanum_key)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog='reani',
        description='Rename subtitle files to match the video files in a '
                    'show folder, so players pick them up automatically.',
        epilog='example: reani --root "D:/Videos/Shows" -a "my show" '
               '-e .srt --dry-run')
    parser.add_argument(
        '-r', '--root',
        default=os.environ.get(ROOT_ENV_VAR, '.'),
        help=f'folder that contains one subfolder per show '
             f'(default: ${ROOT_ENV_VAR}, or the current folder)')
    parser.add_argument(
        '-a', '--anime',
        help='part of the show folder name to look for (asked if omitted)')
    parser.add_argument(
        '-e', '--ext',
        help='subtitle extension, e.g. .srt or .ass (asked if omitted)')
    parser.add_argument(
        '-i', '--ignore',
        help='skip video files whose name contains this text '
             '(useful for extras such as "NCOP")')
    parser.add_argument(
        '-n', '--dry-run', action='store_true',
        help='show what would be renamed without touching any files')
    return parser


def list_shows(root: Path) -> list[str]:
    """Return the names of the subfolders of ``root``, naturally sorted."""
    shows = [p.name for p in root.iterdir() if p.is_dir()]
    sort_nicely(shows)
    return shows


def choose_show(query: str, shows: Sequence[str]) -> str | None:
    """Pick the show whose folder name contains ``query`` (case-insensitive).

    If several match, the user is asked to choose one.
    """
    matches = [s for s in shows if query.lower() in s.lower()]
    if not matches:
        return None
    if len(matches) == 1:
        return matches[0]

    print('Found more than one show with that name, please choose one:')
    for i, name in enumerate(matches):
        print(f'[{i}] {name}')
    while True:
        answer = input('Number: ').strip()
        if answer.isdigit() and int(answer) < len(matches):
            return matches[int(answer)]
        print(f'Please enter a number from 0 to {len(matches) - 1}.')


def normalize_ext(ext: str) -> str:
    """Return ``ext`` with a leading dot (``srt`` -> ``.srt``)."""
    ext = ext.strip()
    return ext if ext.startswith('.') else '.' + ext


def plan_renames(folder: Path, sub_ext: str,
                 ignore: str | None = None) -> list[tuple[str, str]]:
    """Pair subtitle files with video files and return ``(old, new)`` names.

    Raises ``ValueError`` if the number of subtitles and videos differ,
    because pairing them by position would then give wrong results.
    """
    names = [p.name for p in folder.iterdir() if p.is_file()]
    videos = [n for n in names if n.lower().endswith(VIDEO_EXTENSIONS)]
    if ignore:
        videos = [n for n in videos if ignore not in n]
    subs = [n for n in names if n.lower().endswith(sub_ext.lower())]

    if len(subs) != len(videos):
        raise ValueError(
            f'found {len(subs)} subtitle file(s) but {len(videos)} video '
            f'file(s); use --ignore to skip extras, or tidy the folder first')

    sort_nicely(videos)
    sort_nicely(subs)
    pairs = [(sub, Path(video).stem + sub_ext)
             for sub, video in zip(subs, videos)]
    return [(old, new) for old, new in pairs if old != new]


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    root = Path(args.root).expanduser()
    if not root.is_dir():
        print(f'Error: root folder not found: {root}', file=sys.stderr)
        return 1

    query = args.anime or input('Name of the show you would like renamed: ')
    show = choose_show(query, list_shows(root))
    if show is None:
        print(f'Error: no folder in {root} matches "{query}"', file=sys.stderr)
        return 1

    sub_ext = normalize_ext(
        args.ext or input('Extension of subtitle files (ex: .srt, .ass): '))
    folder = root / show

    try:
        renames = plan_renames(folder, sub_ext, args.ignore)
    except ValueError as err:
        print(f'Error: {err}', file=sys.stderr)
        return 1

    if not renames:
        print('Nothing to rename, subtitles already match.')
        return 0

    for _, new in renames:
        if (folder / new).exists():
            print(f'Error: {new} already exists, nothing was renamed.',
                  file=sys.stderr)
            return 1

    for old, new in renames:
        print(f'{old} -> {new}')
        if not args.dry_run:
            (folder / old).rename(folder / new)

    print('Dry run, no files changed.' if args.dry_run else 'Done renaming!')
    return 0


if __name__ == '__main__':
    sys.exit(main())

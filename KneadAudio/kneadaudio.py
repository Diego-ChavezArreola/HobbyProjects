"""Look up a Japanese sentence in a local audio library and copy its clip.

The library is a folder of audio files plus a JSON index that maps each
sentence to its file name. Each entry in the index looks like::

    {"jap": "駅はどこですか。", "audio_jap": "000123.mp3"}

Example::

    python kneadaudio.py -i "駅はどこですか。" --library D:/audio/sentences
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from pathlib import Path
from typing import Optional

DEFAULT_INDEX = Path("sentences") / "all_v10.json"
DEFAULT_DEST = Path.home() / "Desktop"


def load_index(index_path: Path) -> list[dict]:
    """Read the sentence index (a JSON list of sentence entries)."""
    with open(index_path, "r", encoding="utf-8") as f:
        return json.load(f)


def search(query: str, entries: list[dict]) -> Optional[str]:
    """Return the audio file name for an exact sentence match, or None."""
    query = query.strip()
    for entry in entries:
        if entry.get("jap", "").strip() == query:
            return entry.get("audio_jap")
    return None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Find a sentence in a local audio library and copy its "
                    "audio clip somewhere handy (e.g. to drag into Anki).",
    )
    parser.add_argument(
        "-i", "--input", required=True,
        help="the exact Japanese sentence to look up",
    )
    parser.add_argument(
        "-l", "--library",
        default=os.environ.get("KNEADAUDIO_LIBRARY"),
        help="folder containing the audio files "
             "(default: $KNEADAUDIO_LIBRARY)",
    )
    parser.add_argument(
        "--index",
        help=f"path to the JSON index "
             f"(default: <library>/{DEFAULT_INDEX.as_posix()})",
    )
    parser.add_argument(
        "-d", "--dest", default=str(DEFAULT_DEST),
        help="folder to copy the clip into (default: your Desktop)",
    )
    return parser


def main(argv: Optional[list[str]] = None) -> int:
    args = build_parser().parse_args(argv)

    if not args.library:
        print("error: no library folder given. Use --library or set "
              "KNEADAUDIO_LIBRARY.", file=sys.stderr)
        return 2

    library = Path(args.library)
    index_path = Path(args.index) if args.index else library / DEFAULT_INDEX
    if not index_path.is_file():
        print(f"error: index file not found: {index_path}", file=sys.stderr)
        return 2

    audio_name = search(args.input, load_index(index_path))
    if audio_name is None:
        print(f"No audio found for: {args.input}", file=sys.stderr)
        return 1

    source = library / audio_name
    if not source.is_file():
        print(f"error: index points to a missing file: {source}",
              file=sys.stderr)
        return 1

    dest = Path(args.dest)
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, dest)
    print(f"Copied {audio_name} to {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

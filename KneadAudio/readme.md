# KneadAudio

Small helpers for getting sentence audio into Anki cards.

- `kneadaudio.py` looks up a Japanese sentence in a local audio library and copies the matching clip to a folder (your Desktop by default), ready to drop into a card.
- `ankiconnect.py` is a tiny [AnkiConnect](https://foosoft.net/projects/anki-connect/) client used by my other Anki scripts.

Standard library only, Python 3.8+.

## Library layout

The library is a folder of audio files plus a JSON index:

```
sentences-library/
├── 000123.mp3
├── 000124.mp3
└── sentences/
    └── all_v10.json
```

Each index entry maps a sentence to its file:

```json
[
  {"jap": "駅はどこですか。", "audio_jap": "000123.mp3"},
  {"jap": "今日はいい天気ですね。", "audio_jap": "000124.mp3"}
]
```

## Usage

```
python kneadaudio.py -i "駅はどこですか。" --library path/to/sentences-library
```

```
Copied 000123.mp3 to C:\Users\you\Desktop
```

| Option | Description |
|---|---|
| `-i`, `--input` | Exact sentence to look up (required) |
| `-l`, `--library` | Audio folder. Defaults to the `KNEADAUDIO_LIBRARY` environment variable |
| `--index` | JSON index path. Defaults to `<library>/sentences/all_v10.json` |
| `-d`, `--dest` | Where to copy the clip. Defaults to your Desktop |

Exit codes: `0` copied, `1` sentence or file not found, `2` bad setup (missing library or index).

## Tests

```
python -m unittest discover KneadAudio
```

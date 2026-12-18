# Python Projects

Command-line tools I've written, mostly for language learning and keeping files organized. They talk to REST and GraphQL APIs, Google Drive, MongoDB, and the Anki flashcard app.

| Project | What it does | Tech |
|---|---|---|
| [ankibuddy](ankibuddy/) | Send and receive Anki flashcards with friends through a shared Google Drive folder. | Google Drive API, OAuth, AnkiConnect |
| [ankibuddy (mongodb)](<ankibuddy(mongodb)/>) | Same idea with a MongoDB backend and an interactive menu. | MongoDB, PyInquirer-style prompts |
| [anicover](anicover/) | Looks up a show's cover art on AniList, resizes it, and sets it as the folder icon. Caches API results locally. | GraphQL, Pillow, JSON caching |
| [reani](RNRT/) | Batch-renames subtitle files to match their video files. | Regex, file I/O |
| [KneadAudio](KneadAudio/) | Finds a sentence's audio clip in a local library so it can be added to an Anki card. Includes a small AnkiConnect client and unit tests. | argparse, pathlib, AnkiConnect, unittest |
| [sokoani_dl](sokoani_dl/) | Finds and downloads podcast episodes for offline listening. | requests, BeautifulSoup |
| [super_ani](super_ani/) | Organizes a media library: matches titles, pulls metadata and cover art. | GraphQL, fuzzy matching, Pillow |

## Running

Most projects install as a command with:

```
cd <project>
pip install .
```

Credentials are never stored in the repo. Settings files ship with placeholders, and the qBittorrent helpers read `QBT_USER` / `QBT_PASSWORD` from environment variables.

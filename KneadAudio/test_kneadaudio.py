import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import kneadaudio  # noqa: E402

ENTRIES = [
    {"jap": "駅はどこですか。", "audio_jap": "000123.mp3"},
    {"jap": "今日はいい天気ですね。", "audio_jap": "000124.mp3"},
]


class SearchTests(unittest.TestCase):
    def test_exact_match(self):
        self.assertEqual(kneadaudio.search("駅はどこですか。", ENTRIES), "000123.mp3")

    def test_ignores_surrounding_whitespace(self):
        self.assertEqual(kneadaudio.search("  今日はいい天気ですね。 ", ENTRIES), "000124.mp3")

    def test_no_match_returns_none(self):
        self.assertIsNone(kneadaudio.search("図書館は何時までですか。", ENTRIES))


class MainTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.library = root / "library"
        (self.library / "sentences").mkdir(parents=True)
        (self.library / "sentences" / "all_v10.json").write_text(
            json.dumps(ENTRIES, ensure_ascii=False), encoding="utf-8")
        (self.library / "000123.mp3").write_bytes(b"fake audio")
        self.dest = root / "out"

    def tearDown(self):
        self.tmp.cleanup()

    def run_main(self, sentence):
        return kneadaudio.main(["-i", sentence, "-l", str(self.library),
                                "-d", str(self.dest)])

    def test_copies_clip(self):
        self.assertEqual(self.run_main("駅はどこですか。"), 0)
        self.assertTrue((self.dest / "000123.mp3").is_file())

    def test_unknown_sentence(self):
        self.assertEqual(self.run_main("図書館は何時までですか。"), 1)

    def test_missing_audio_file(self):
        self.assertEqual(self.run_main("今日はいい天気ですね。"), 1)


if __name__ == "__main__":
    unittest.main()

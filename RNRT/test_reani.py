"""Tests for reani. Run with: python -m unittest discover RNRT"""

import tempfile
import unittest
from pathlib import Path

from reani.reani import alphanum_key, choose_show, main, normalize_ext, plan_renames


def make_files(folder: Path, names):
    for name in names:
        (folder / name).write_text('')


class SortingTests(unittest.TestCase):
    def test_numbers_sort_naturally(self):
        names = ['ep10.srt', 'ep2.srt', 'ep1.srt']
        self.assertEqual(sorted(names, key=alphanum_key),
                         ['ep1.srt', 'ep2.srt', 'ep10.srt'])

    def test_normalize_ext_adds_dot(self):
        self.assertEqual(normalize_ext('srt'), '.srt')
        self.assertEqual(normalize_ext(' .ass '), '.ass')

    def test_choose_show_single_match(self):
        self.assertEqual(choose_show('nature', ['Cooking', 'Nature Docs']),
                         'Nature Docs')
        self.assertIsNone(choose_show('missing', ['Cooking']))


class PlanRenamesTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.folder = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def test_pairs_by_natural_order(self):
        make_files(self.folder, ['Show - 1.mkv', 'Show - 2.mkv', 'Show - 10.mkv',
                                 'sub_01.srt', 'sub_02.srt', 'sub_10.srt'])
        self.assertEqual(plan_renames(self.folder, '.srt'), [
            ('sub_01.srt', 'Show - 1.srt'),
            ('sub_02.srt', 'Show - 2.srt'),
            ('sub_10.srt', 'Show - 10.srt'),
        ])

    def test_ignore_skips_extras(self):
        make_files(self.folder, ['ep1.mkv', 'ep2.mkv', 'NCOP.mkv',
                                 'a.ass', 'b.ass'])
        self.assertEqual(plan_renames(self.folder, '.ass', ignore='NCOP'),
                         [('a.ass', 'ep1.ass'), ('b.ass', 'ep2.ass')])

    def test_count_mismatch_raises(self):
        make_files(self.folder, ['ep1.mkv', 'ep2.mkv', 'a.srt'])
        with self.assertRaises(ValueError):
            plan_renames(self.folder, '.srt')

    def test_already_matching_is_empty(self):
        make_files(self.folder, ['ep1.mkv', 'ep1.srt'])
        self.assertEqual(plan_renames(self.folder, '.srt'), [])


class MainTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.show = self.root / 'Nature Docs'
        self.show.mkdir()
        make_files(self.show, ['ep1.mkv', 'ep2.mkv', 'x1.srt', 'x2.srt'])

    def tearDown(self):
        self._tmp.cleanup()

    def test_dry_run_changes_nothing(self):
        code = main(['-r', str(self.root), '-a', 'nature', '-e', 'srt', '-n'])
        self.assertEqual(code, 0)
        self.assertTrue((self.show / 'x1.srt').exists())

    def test_renames_files(self):
        code = main(['-r', str(self.root), '-a', 'nature', '-e', '.srt'])
        self.assertEqual(code, 0)
        self.assertTrue((self.show / 'ep1.srt').exists())
        self.assertTrue((self.show / 'ep2.srt').exists())
        self.assertFalse((self.show / 'x1.srt').exists())

    def test_unknown_show_fails(self):
        self.assertEqual(main(['-r', str(self.root), '-a', 'zzz', '-e', 'srt']), 1)


if __name__ == '__main__':
    unittest.main()

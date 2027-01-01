"""Run: python3 packaging/test_studio.py"""
import datetime as dt, re, sys, unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import studio, title_check

BRAND = studio.load(studio.ROOT / 'knowledge/brand.json')
GOOD = (studio.ROOT / 'shorts/swipes/shark-devil-fruit-fridge.md').read_text()
NOW = dt.datetime(2026, 12, 31, tzinfo=dt.timezone.utc)


def vid(i, minute, secs, views, status='public'):
    t = dt.datetime(2026, 12, 20, 10, tzinfo=dt.timezone.utc) + dt.timedelta(minutes=minute)
    return {'videoId': i, 'publishedAt': t.isoformat().replace('+00:00', 'Z'), 'duration': f'PT{secs}S', 'viewCount': views,
            'privacyStatus': status, 'videoType': 'short'}


def raw(videos):
    col = lambda *n: [{'name': x} for x in n]
    return {'uploads': {'videos': videos}, 'posts': {'columnHeaders': col('video', 'views'), 'rows': [['a', 5], ['b', 9]]},
            'types': {'startDate': 'x', 'endDate': 'y', 'columnHeaders': col('day', 'creatorContentType', 'views', 'subscribersGained'),
                      'rows': [['1', 'posts', 10, 0], ['2', 'posts', 5, 0], ['1', 'shorts', 5, 2]]}}


def row(**k):
    return {'id': 'X', 'subject': 'X', 'format': 'short', 'stage': 'idea', 'topic_ok': '', 'script_ok': '', 'package': '', 'note': '', **k}


class Check(unittest.TestCase):
    def fails(self, text, word):
        self.assertTrue(any(word in b for b in studio.check_swipe(text, BRAND)), studio.check_swipe(text, BRAND))

    def test_good(self): self.assertEqual(studio.check_swipe(GOOD, BRAND), [])
    def test_verify(self): self.fails(GOOD + '\n[VERIFY]', 'VERIFY')
    def test_banned(self): self.fails(GOOD.replace('Pinned: ', 'Pinned: Here’s the catch. '), 'banned')
    def test_banned_is_whole_word(self): self.assertEqual(studio.banned('ultimate climate', ['mate']), [])
    def test_dash(self): self.fails(GOOD.replace('Pinned: ', 'Pinned: wow — '), 'dash')
    def test_ask(self): self.fails(GOOD.replace('Which one did you not know', 'Thoughts'), 'ask')
    def test_source(self): self.fails(GOOD.replace('https://onepiece.fandom.com/wiki/Lassoo', 'wiki'), 'slide 3: no source')
    def test_missing_slide(self): self.fails(re.sub(r'\n\| 5 .*', '', GOOD), '4 numbered')
    def test_empty_field(self): self.fails(re.sub(r'Title: .*', 'Title:', GOOD), 'no Title')


class Score(unittest.TestCase):
    def test_types_pairs_and_order(self):
        s = studio.build_score(raw([vid('s', 0, 20, 10), vid('l', 1, 35, 99), vid('p', 2, 35, 5000, 'private')]), {'b': 'Bee'}, NOW)
        self.assertEqual(s['by_type']['posts']['views'], 15)
        self.assertEqual(s['top_swipes'][0]['title'], 'Bee')
        self.assertEqual(s['pairs']['normal days'], {'count': 1, 'long_cut_won': 1})
        self.assertEqual(s['cuts']['30 to 40 s cut']['median_views'], 99)

    def test_burst_is_kept_apart(self):
        s = studio.build_score(raw([vid(str(i), i, 20 if i % 2 else 35, 10) for i in range(6)]), {}, NOW)
        self.assertEqual(s['pairs']['normal days']['count'], 0)
        self.assertEqual(s['pairs']['burst uploads'], {'count': 3, 'long_cut_won': 0})

    def test_too_young_is_left_out(self):
        s = studio.build_score(raw([vid('s', 0, 20, 10)]), {}, dt.datetime(2026, 12, 20, 12, tzinfo=dt.timezone.utc))
        self.assertEqual(s['cuts']['20 s cut']['count'], 0)
        studio.score_md(s)


class Board(unittest.TestCase):
    def task(self, *rows, age=0): return studio.next_task(studio.ROOT, list(rows), age, BRAND)

    def test_no_build_without_his_yes(self):
        self.assertIn('without his yes on the topic', self.task(row(stage='script')))
        self.assertIn('without his yes on the script', self.task(row(stage='build', topic_ok='yes')))

    def test_order(self):
        self.assertIn('Refresh', self.task(age=4))
        self.assertIn('missing', self.task(age=None))
        self.assertIn('topic', self.task(row()))
        self.assertIn('yes on the script', self.task(row(stage='script', topic_ok='yes')))
        # approved work comes before a new topic
        self.assertIn('yes on the script', self.task(row(), row(stage='script', topic_ok='yes')))
        self.assertIn('Check the build', self.task(row(stage='build', topic_ok='yes', script_ok='yes')))
        self.assertIn('empty', self.task(row(stage='posted')))
        self.assertIn('file is missing', self.task(row(format='swipe', package='nope.md')))


class Titles(unittest.TestCase):
    def test_gear(self):
        self.assertEqual(title_check.check('short', 'Luffy Never Stopped Using Gear 2')[0], [])
        for t in ('Using 2nd Gear', 'Gear Second', 'Gear 5th'):
            self.assertTrue(title_check.check('short', t)[0], t)


if __name__ == '__main__':
    unittest.main()

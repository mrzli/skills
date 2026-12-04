import re
import subprocess
import time
import unittest
from datetime import datetime, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / 'skills/engineering/workflow/queue-work/scripts/queue-time.sh'
STAMP = '%Y-%m-%d %H:%M'
LINE = re.compile(r'^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}), (\d+) min since (\d{4}-\d{2}-\d{2} \d{2}:\d{2})$')


def run_script(*args):
    return subprocess.run(['bash', str(SCRIPT), *args], capture_output=True, text=True)


class QueueTimeTests(unittest.TestCase):
    """Runs queue-time.sh against the real clock and checks its output shape and minute count."""

    def test_without_arguments_prints_the_local_time(self):
        result = run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertRegex(result.stdout, r'^\d{4}-\d{2}-\d{2} \d{2}:\d{2}\n$')

    def test_since_prints_whole_minutes_elapsed(self):
        since = (datetime.now() - timedelta(minutes=29)).strftime(STAMP)
        result = run_script(since)
        self.assertEqual(result.returncode, 0, result.stderr)
        match = LINE.match(result.stdout.strip())
        self.assertIsNotNone(match, result.stdout)
        now, minutes, since_out = match.groups()
        self.assertEqual(since_out, since)
        # Compare with the printed time, so a minute boundary between calls cannot fail the test.
        elapsed = datetime.strptime(now, STAMP) - datetime.strptime(since_out, STAMP)
        self.assertEqual(int(minutes), elapsed.total_seconds() // 60)

    def test_since_across_midnight_counts_the_whole_span(self):
        # A fixed number of minutes, not calendar days, so a DST change cannot shift the count.
        since = datetime.fromtimestamp(time.time() - 1455 * 60).strftime(STAMP)
        result = run_script(since)
        self.assertEqual(result.returncode, 0, result.stderr)
        minutes = int(LINE.match(result.stdout.strip()).group(2))
        self.assertIn(minutes, (1455, 1456))

    def test_rejects_unparseable_since(self):
        result = run_script('not a time')
        self.assertEqual(result.returncode, 1)
        self.assertIn('Cannot parse SINCE', result.stderr)
        self.assertEqual(result.stdout, '')

    def test_rejects_since_in_the_future(self):
        since = (datetime.now() + timedelta(days=1)).strftime(STAMP)
        result = run_script(since)
        self.assertEqual(result.returncode, 1)
        self.assertIn('lies in the future', result.stderr)
        self.assertEqual(result.stdout, '')

    def test_help_prints_usage_and_succeeds(self):
        result = run_script('--help')
        self.assertEqual(result.returncode, 0)
        self.assertIn('Usage: queue-time.sh', result.stderr)

    def test_two_arguments_are_a_usage_error(self):
        result = run_script('2026-12-04 03:11', 'extra')
        self.assertEqual(result.returncode, 2)
        self.assertIn('Usage: queue-time.sh', result.stderr)


if __name__ == '__main__':
    unittest.main()

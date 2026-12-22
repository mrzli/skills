import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[2] / 'skills/engineering/workflow/create-project'
LIST = '''# Codenames

## Stars

vega, lyra, rigel

## Birds

heron, wren, lyra
'''
NAMES = {'vega', 'lyra', 'rigel', 'heron', 'wren'}
# Stands in for gh, so no test reaches the network. It records its arguments.
GH = '''#!/usr/bin/env bash
printf '%s\\n' "$@" >"$GH_ARGS"
cat "$GH_REPOS"
exit "$GH_STATUS"
'''


class SuggestCodenamesTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.skill = self.base / 'skill'
        shutil.copytree(SKILL / 'scripts', self.skill / 'scripts')
        (self.skill / 'references').mkdir()
        (self.skill / 'references/codenames.md').write_text(LIST)
        self.owner = self.base / 'personal/some-owner'
        self.owner.mkdir(parents=True)
        gh = self.base / 'bin/gh'
        gh.parent.mkdir()
        gh.write_text(GH)
        gh.chmod(0o755)
        self.repos()

    def repos(self, *names):
        (self.base / 'repos').write_text(''.join(f'{name}\n' for name in names))

    def run_script(self, *args, skill=None, gh_status=0):
        env = {**os.environ,
               'PATH': f'{self.base / "bin"}{os.pathsep}{os.environ["PATH"]}',
               'GH_ARGS': str(self.base / 'gh-args'),
               'GH_REPOS': str(self.base / 'repos'),
               'GH_STATUS': str(gh_status)}
        script = (skill or self.skill) / 'scripts/suggest-codenames.sh'
        return subprocess.run(['bash', str(script), *args], cwd=self.base,
                              capture_output=True, text=True, env=env)

    def suggested(self, *args, **kwargs):
        result = self.run_script(str(self.owner), *args, **kwargs)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.splitlines()

    def test_suggests_three_different_listed_names_by_default(self):
        names = self.suggested()
        self.assertEqual(len(set(names)), 3, names)
        self.assertLessEqual(set(names), NAMES)

    def test_count_sets_how_many_names(self):
        self.assertEqual(len(self.suggested('1')), 1)

    def test_prints_each_free_name_once_when_fewer_are_free_than_asked(self):
        self.assertEqual(sorted(self.suggested('20')), sorted(NAMES))

    def test_leaves_out_folders_and_repositories_whatever_their_case(self):
        (self.owner / 'Vega').mkdir()
        (self.owner / 'lyra').write_text('a file takes the name too\n')
        self.repos('HERON', 'unrelated')
        self.assertEqual(sorted(self.suggested('20')), ['rigel', 'wren'])

    def test_asks_gh_for_the_folder_owner_with_a_high_limit(self):
        self.suggested()
        self.assertEqual((self.base / 'gh-args').read_text().splitlines(),
                         ['repo', 'list', 'some-owner', '--json', 'name',
                          '--jq', '.[].name', '--limit', '100000'])

    def test_when_gh_fails_checks_folders_only_and_says_so(self):
        (self.owner / 'vega').mkdir()
        self.repos('heron')
        result = self.run_script(str(self.owner), '20', gh_status=1)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(sorted(result.stdout.splitlines()), sorted(NAMES - {'vega'}))
        self.assertIn('GitHub was not checked', result.stderr)

    def test_says_when_the_repository_list_reaches_the_limit(self):
        self.repos(*(f'repo-{number}' for number in range(100000)))
        result = self.run_script(str(self.owner))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('GitHub was checked only in part', result.stderr)

    def test_check_reports_each_given_name(self):
        (self.owner / 'mine').mkdir()
        self.repos('Theirs')
        result = self.run_script('--check', str(self.owner), 'Mine', 'theirs', 'own-name')
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stdout.splitlines(), [
            'Mine: taken, folder exists',
            'theirs: taken, GitHub repository exists',
            'own-name: free',
        ])

    def test_check_succeeds_when_every_name_is_free(self):
        result = self.run_script('--check', str(self.owner), 'own-name', 'vega')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), ['own-name: free', 'vega: free'])
        self.assertEqual(result.stderr, '')

    def test_check_says_when_github_was_not_checked(self):
        result = self.run_script('--check', str(self.owner), 'vega', gh_status=1)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, 'vega: free\n')
        self.assertIn('GitHub was not checked', result.stderr)

    def test_finds_the_list_when_the_skill_is_installed_as_a_link(self):
        installed = self.base / 'installed/create-project'
        installed.parent.mkdir()
        installed.symlink_to(self.skill)
        self.assertLessEqual(set(self.suggested(skill=installed)), NAMES)

    def test_reads_every_name_of_the_real_list_as_one_word(self):
        names = self.suggested('100000', skill=SKILL)
        self.assertIn('vega', names)
        self.assertIn('celadon', names)
        self.assertEqual([name for name in names if not re.fullmatch('[a-z]+', name)], [])

    def test_changes_nothing(self):
        before = sorted(self.owner.rglob('*'))
        self.suggested()
        self.run_script('--check', str(self.owner), 'own-name')
        self.assertEqual(sorted(self.owner.rglob('*')), before)

    def test_rejects_a_missing_owner_folder_and_a_bad_count(self):
        for args, message in (([str(self.base / 'gone')], 'No such owner folder'),
                              ([str(self.owner), '0'], 'not a positive whole number'),
                              (['--check', str(self.owner), ''], 'NAME is empty')):
            with self.subTest(args=args):
                result = self.run_script(*args)
                self.assertEqual(result.returncode, 1)
                self.assertIn(message, result.stderr)
                self.assertEqual(result.stdout, '')

    def test_usage_errors(self):
        for args in ([], [str(self.owner), '1', 'extra'], ['--check', str(self.owner)], ['--other']):
            with self.subTest(args=args):
                result = self.run_script(*args)
                self.assertEqual(result.returncode, 2)
                self.assertIn('Usage: suggest-codenames.sh', result.stderr)

    def test_help_prints_usage_and_succeeds(self):
        result = self.run_script('--help')
        self.assertEqual(result.returncode, 0)
        self.assertIn('Usage: suggest-codenames.sh', result.stderr)


if __name__ == '__main__':
    unittest.main()

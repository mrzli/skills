import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / 'skills/engineering/workflow/maintain-skills/scripts/routing-test.sh'

CLAUDE_INIT = {'type': 'system', 'subtype': 'init', 'skills': ['alpha', 'plugin:beta']}
CLAUDE_TOOL_USE = {'type': 'assistant', 'message': {'content': [
    {'type': 'tool_use', 'name': 'Skill', 'input': {'skill': 'alpha'}},
]}}
CLAUDE_INJECTED = {'type': 'user', 'message': {'content': [
    {'type': 'text', 'text': '<skill><name>gamma</name>body</skill>'},
]}}
CLAUDE_TEXT = {'type': 'assistant', 'message': {'content': [
    {'type': 'text', 'text': 'Paris.'},
]}}
CLAUDE_API_ERROR = {'type': 'assistant', 'error': 'authentication_failed', 'message': {'content': [
    {'type': 'text', 'text': 'Not logged in'},
]}}
CLAUDE_RESULT = {'type': 'result', 'subtype': 'success', 'is_error': False}
CODEX_ITEM = {'type': 'item.completed', 'item': {
    'type': 'command_execution', 'command': 'cat /x/some-skill/SKILL.md'}}


class RoutingTestTests(unittest.TestCase):
    """Runs routing-test.sh with fake claude and codex executables that print fixtures."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.project = self.base / 'project'
        self.project.mkdir()
        self.bin = self.base / 'bin'
        self.bin.mkdir()
        self.args_file = self.base / 'args'

    def fake(self, name, records):
        fixture = self.base / f'{name}.jsonl'
        fixture.write_text(''.join(json.dumps(r) + '\n' for r in records))
        exe = self.bin / name
        exe.write_text(f'#!/usr/bin/env bash\nprintf "%s\\n" "$@" >"{self.args_file}"\ncat "{fixture}"\n')
        exe.chmod(0o755)

    def run_script(self, agent, *expected, project=None):
        cases_file = self.base / 'cases.tsv'
        cases_file.write_text(''.join(
            f'{project or self.project}\t{e}\trequest {i}\n' for i, e in enumerate(expected)))
        env = {k: v for k, v in os.environ.items() if k != 'ANTHROPIC_API_KEY'}
        env['PATH'] = f'{self.bin}:{env["PATH"]}'
        env['TMPDIR'] = str(self.base)
        result = subprocess.run(['bash', str(SCRIPT), '--agent', agent, str(cases_file)],
                                capture_output=True, text=True, env=env)
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [line.split() for line in result.stdout.splitlines()]
        return [row for row in rows if row and row[0].isdigit()]

    def test_claude_verdicts(self):
        self.fake('claude', [CLAUDE_INIT, CLAUDE_TOOL_USE, CLAUDE_INJECTED, CLAUDE_RESULT])
        rows = self.run_script('claude', 'alpha', 'beta', 'none', '!gamma', 'delta', 'beta,alpha')
        self.assertEqual([(r[1], r[2], r[3]) for r in rows], [
            ('alpha', 'alpha,gamma', 'pass'),
            ('beta', 'alpha,gamma', 'missed'),
            ('none', 'alpha,gamma', 'extra'),
            ('!gamma', 'alpha,gamma', 'extra'),
            ('delta', 'alpha,gamma', 'absent'),
            ('beta,alpha', 'alpha,gamma', 'pass'),
        ])

    def test_claude_skill_file_read(self):
        self.fake('claude', [CLAUDE_INIT, {'type': 'assistant', 'message': {'content': [
            {'type': 'tool_use', 'name': 'Read', 'input': {'file_path': '/x/alpha/SKILL.md'}},
        ]}}, CLAUDE_RESULT])
        rows = self.run_script('claude', 'alpha')
        self.assertEqual([(r[2], r[3]) for r in rows], [('alpha', 'pass')])

    def test_codex_skill_path_in_other_item(self):
        self.fake('codex', [{'type': 'item.completed', 'item': {
            'type': 'file_read', 'path': '/x/some-skill/SKILL.md'}}])
        rows = self.run_script('codex', 'some-skill')
        self.assertEqual([(r[2], r[3]) for r in rows], [('some-skill', 'pass')])

    def test_claude_loading_nothing(self):
        self.fake('claude', [CLAUDE_INIT, CLAUDE_TEXT, CLAUDE_RESULT])
        rows = self.run_script('claude', 'none', 'alpha')
        self.assertEqual([(r[2], r[3]) for r in rows], [('-', 'pass'), ('-', 'missed')])

    def assert_errors(self, agent, records, project=None):
        self.fake(agent, records)
        rows = self.run_script(agent, 'none', '!alpha', 'alpha', project=project)
        self.assertEqual([r[3] for r in rows], ['error'] * 3, records)

    def test_missing_project_folder_is_an_error_and_runs_no_agent(self):
        for agent, record in (('claude', CLAUDE_TEXT), ('codex', CODEX_ITEM)):
            self.assert_errors(agent, [record], project=self.base / 'missing')
            self.assertFalse(self.args_file.exists())

    def test_claude_run_without_agent_output_is_an_error(self):
        for records in ([], [CLAUDE_INIT], [CLAUDE_INIT, CLAUDE_API_ERROR]):
            self.assert_errors('claude', records)

    def test_codex_run_without_agent_output_is_an_error(self):
        started = [{'type': 'thread.started'}, {'type': 'turn.started'}]
        warning = {'type': 'item.completed', 'item': {'type': 'error', 'message': 'x'}}
        for records in ([], [*started, {'type': 'turn.failed'}], [*started, warning]):
            self.assert_errors('codex', records)

    def test_claude_run_that_failed_partway_is_an_error(self):
        for subtype in ('success', 'error_during_execution'):
            result = {'type': 'result', 'subtype': subtype, 'is_error': True}
            self.assert_errors('claude', [CLAUDE_INIT, CLAUDE_TOOL_USE, result])

    def test_claude_run_without_a_result_is_an_error(self):
        self.assert_errors('claude', [CLAUDE_INIT, CLAUDE_TOOL_USE])

    def test_codex_run_that_failed_partway_is_an_error(self):
        self.assert_errors('codex', [CODEX_ITEM, {'type': 'turn.failed'}])

    def test_claude_run_stopped_by_the_budget_is_judged(self):
        result = {'type': 'result', 'subtype': 'error_max_budget_usd', 'is_error': True}
        self.fake('claude', [CLAUDE_INIT, CLAUDE_TOOL_USE, result])
        rows = self.run_script('claude', 'alpha', 'none')
        self.assertEqual([(r[2], r[3]) for r in rows], [('alpha', 'pass'), ('alpha', 'extra')])

    def test_finished_run_is_judged(self):
        for agent, records, skill in (
            ('claude', [CLAUDE_INIT, CLAUDE_TOOL_USE, CLAUDE_RESULT], 'alpha'),
            ('codex', [CODEX_ITEM, {'type': 'turn.completed'}], 'some-skill'),
        ):
            self.fake(agent, records)
            rows = self.run_script(agent, skill)
            self.assertEqual([(r[2], r[3]) for r in rows], [(skill, 'pass')])

    def test_codex_message_counts_as_agent_output(self):
        self.fake('codex', [{'type': 'item.completed', 'item': {
            'type': 'agent_message', 'text': 'Paris.'}}])
        rows = self.run_script('codex', 'none')
        self.assertEqual([(r[2], r[3]) for r in rows], [('-', 'pass')])

    def test_claude_offers_only_tools_that_cannot_act_outside_the_run(self):
        self.fake('claude', [CLAUDE_INIT])
        self.run_script('claude', 'none')
        args = self.args_file.read_text().splitlines()
        values = {flag: args[args.index(flag) + 1:] for flag in
                  ('--permission-mode', '--tools', '--disallowedTools') if flag in args}
        self.assertEqual(values.get('--permission-mode', [])[:1], ['dontAsk'])
        self.assertEqual(values.get('--tools', [])[:1],
                         ['Bash,Read,Skill,ToolSearch,WebSearch,WebFetch'])
        self.assertEqual(values.get('--disallowedTools'), ['mcp__*'])

    def test_help_prints_usage_and_exits_zero(self):
        result = subprocess.run(['bash', str(SCRIPT), '-h'], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Usage: routing-test.sh', result.stdout)

    def test_unknown_option_exits_two(self):
        result = subprocess.run(['bash', str(SCRIPT), '--bogus'], capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn('Usage: routing-test.sh', result.stderr)

    def test_codex_skill_paths(self):
        self.fake('codex', [CODEX_ITEM])
        rows = self.run_script('codex', 'some-skill', 'other', 'none')
        self.assertEqual([(r[2], r[3]) for r in rows], [
            ('some-skill', 'pass'), ('some-skill', 'missed'), ('some-skill', 'extra')])


if __name__ == '__main__':
    unittest.main()

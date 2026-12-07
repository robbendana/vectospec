"""Isolated regression harness; never calls a real model or edits downstream projects."""
import ast
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import zipfile

ROOT = Path(__file__).resolve().parent.parent

def module(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj

D = module('doctor_under_test', 'tools/doctor.py')
Q = module('decide_under_test', 'tools/decide.py')
P = module('package_under_test', 'tools/package-system.py')
POINTS = Q.load_points()

class Fixtures(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='vectospec-regression-')
        self.root = Path(self.temp.name)
        self.cwd = Path.cwd()
        os.chdir(self.root)
        D.results.clear()
        self.write('docs/STATUS.md', self.status())
    def tearDown(self):
        os.chdir(self.cwd)
        self.temp.cleanup()
    def write(self, name, value):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value, encoding='utf-8')
        return path
    def status(self, stage='3-build', autonomy='2', tier='standard', gates=('G1', 'G2'), tasks='- [ ] R1.1\n', next_task='R1.1'):
        return (f'---\nproject: fixture\nmode: A\ntier: {tier}\nautonomy: {autonomy}\n'
                f'track: personal\nstage: {stage}\nnext: {next_task}\ndecider: self\n---\n'
                '## Gates\n' + ''.join(f'- [x] {g} approved\n' for g in gates) +
                '## Tasks\n' + tasks + '## Blocked\n- none\n## Friction\n-\n## Log\n-\n')
    def run_cmd(self, *args):
        return subprocess.run(args, cwd=self.root, text=True, capture_output=True, timeout=30)
    def finish(self, point, answer, confidence=None, probabilities=None):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            Q.finish(point, POINTS[point], 'FAKE_PRIVATE_STATE', 'self', answer, confidence, probabilities)
        return json.loads(output.getvalue())
    def main(self, obj, *args):
        with mock.patch.object(sys, 'argv', ['tool', *args]), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return obj.main()
    def lifecycle(self):
        D.check_lifecycle(self.root / 'docs', D.front_matter(D.read(self.root / 'docs/STATUS.md')))
        return [message for level, message, _ in D.results if level == 'FAIL']
    def git(self, *args):
        result = self.run_cmd('git', *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result

class DecisionTests(Fixtures):
    def test_probability_boundaries(self):
        for name, boundary in [('task_sensitive', .3), ('stop_and_ask', .5)]:
            for value in [0, boundary - .0001, boundary, 1]:
                with self.subTest(name=name, value=value):
                    policy = POINTS[name]['policy']
                    self.assertEqual(Q.apply_policy(POINTS[name], value, None), policy['yes'] if value >= boundary else policy['no'])
    def test_invalid_probabilities_fail_closed(self):
        for value in [float('nan'), float('inf'), -float('inf'), -.1, 1.1, True, None, 'garbage']:
            with self.subTest(value=repr(value)):
                self.assertEqual(Q.apply_policy(POINTS['task_sensitive'], value, None), 'ask_owner')
    def test_choice_labels_and_confidence(self):
        for value in ['made_up', True, None, {}, 42]:
            self.assertEqual(Q.apply_policy(POINTS['heal_fix_safety'], value, 1), 'ask_owner')
        for confidence in [None, .899, 0]:
            self.assertEqual(Q.apply_policy(POINTS['heal_fix_safety'], 'safe_mechanical', confidence), 'treat_as:needs_owner')
        self.assertEqual(Q.apply_policy(POINTS['heal_fix_safety'], 'safe_mechanical', .9), 'auto_fix')
        for confidence in [float('nan'), float('inf'), -.1, 1.1, True, 'bad']:
            self.assertEqual(Q.apply_policy(POINTS['heal_fix_safety'], 'safe_mechanical', confidence), 'ask_owner')
    def test_autonomy_and_tier_matrix(self):
        for autonomy in ['1', '2', '3', 'unknown']:
            for tier in ['strict', 'standard', 'expert', 'unknown']:
                with self.subTest(autonomy=autonomy, tier=tier):
                    self.write('docs/STATUS.md', self.status(autonomy=autonomy, tier=tier))
                    expected = 'self_decide_and_log' if autonomy == '3' and tier in {'standard', 'expert'} else 'ask_owner'
                    self.assertEqual(Q.apply_policy(POINTS['ask_first_low_risk'], .85, 1), expected)
        self.write('docs/STATUS.md', 'no header')
        self.assertEqual(Q.apply_policy(POINTS['ask_first_low_risk'], 1, 1), 'ask_owner')
    def test_low_risk_threshold(self):
        self.write('docs/STATUS.md', self.status(autonomy='3'))
        self.assertEqual(Q.apply_policy(POINTS['ask_first_low_risk'], .8499, None), 'ask_owner')
    def test_scores(self):
        for value in [0, 1, 2, 3, '1.0']:
            self.assertEqual(Q.apply_policy(POINTS['task_complexity'], value, None), 'proceed' if float(value) < 2 else 'split_if_strict_or_use_strongest_model')
        for value in [-1, 4, 1.5, True, float('nan')]:
            self.assertEqual(Q.apply_policy(POINTS['task_complexity'], value, None), 'ask_owner')
    def test_missing_severity_distribution_escalates(self):
        self.assertEqual(self.finish('finding_severity', 'low', .1)['action'], 'ask_owner')
    def test_severity_distribution_never_lowers(self):
        probs = {'low': .6, 'medium': .3, 'high': .1, 'critical': 0}
        self.assertEqual(self.finish('finding_severity', 'critical', .1, probs)['answer'], 'critical')
        self.assertEqual(self.finish('finding_severity', 'low', .1, probs)['answer'], 'medium')
    def test_malformed_distributions_escalate(self):
        for probs in [{'low': 1}, {'low': .2, 'medium': .2, 'high': .2, 'critical': .2}, {'low': float('nan'), 'medium': 0, 'high': 0, 'critical': 0}, ['low']]:
            with self.subTest(probs=repr(probs)):
                self.assertEqual(self.finish('finding_severity', 'low', .1, probs)['action'], 'ask_owner')
    def test_invalid_provider_answer_and_log_privacy(self):
        out = self.finish('route_intent', 'invalid', 1)
        self.assertEqual(out['action'], 'ask_owner')
        self.assertIsNone(out['answer'])
        log = (self.root / 'docs/reports/decisions.jsonl').read_text(encoding='utf-8')
        self.assertNotIn('FAKE_PRIVATE_STATE', log)
        self.assertTrue(json.loads(log)['invalid_response'])
    def test_nonfinite_provider_response_is_valid_json(self):
        self.assertEqual(self.finish('task_sensitive', float('nan'))['action'], 'ask_owner')
        self.assertNotIn('NaN', (self.root / 'docs/reports/decisions.jsonl').read_text(encoding='utf-8'))
    def test_cli_invalid_answers(self):
        for point, answer in [('task_sensitive', 'nan'), ('task_sensitive', '2'), ('task_complexity', '1.5'), ('route_intent', 'invalid')]:
            self.assertEqual(self.main(Q, 'log', point, '--state', 'synthetic', '--answer', answer), 2)
    def test_cli_valid_log_and_list(self):
        self.assertEqual(self.main(Q, 'list'), 0)
        self.assertEqual(self.main(Q, 'log', 'route_intent', '--state', 'synthetic', '--answer', 'continue', '--confidence', '1'), 0)
        self.assertEqual(json.loads((self.root / 'docs/reports/decisions.jsonl').read_text(encoding='utf-8'))['action'], 'proceed:continue')
        self.assertEqual(self.main(Q, 'ask', 'unknown', '--state', 'synthetic'), 2)
    def test_provider_invalid_confidence_escalates(self):
        self.assertEqual(self.finish('heal_fix_safety', 'safe_mechanical', float('nan'))['action'], 'ask_owner')

class DoctorTests(Fixtures):
    def test_header_and_sections(self):
        text = '\ufeff' + self.status().replace('\n', '\r\n')
        self.assertEqual(D.front_matter(text)['stage'], '3-build')
        self.assertNotIn('## Log', D.section(self.status(), 'Tasks'))
    def test_invalid_mode_and_track(self):
        self.write('docs/STATUS.md', self.status().replace('mode: A', 'mode: invalid').replace('track: personal', 'track: invalid'))
        D.check_status(self.root / 'docs')
        self.assertEqual(sum(level == 'FAIL' for level, _, _ in D.results), 2)
    def test_valid_lifecycle(self):
        self.write('docs/plan.md', '- [ ] **R1.1 Work.** **Done check:** python check.py')
        self.assertEqual(self.lifecycle(), [])
    def test_missing_gate_rejected(self):
        self.write('docs/STATUS.md', self.status(gates=(), next_task='design'))
        self.assertEqual(len(self.lifecycle()), 2)
    def test_combined_gate(self):
        self.write('docs/STATUS.md', self.status(autonomy='3', gates=('G2',), next_task='design'))
        self.assertEqual(self.lifecycle(), [])
    def test_unknown_next_task(self):
        self.assertTrue(any('unknown task' in message for message in self.lifecycle()))
    def test_completion_disagreement(self):
        self.write('docs/plan.md', '- [x] **R1.1 Work.** **Done check:** done\n')
        self.assertTrue(any('disagrees' in message for message in self.lifecycle()))
    def test_valid_launched_state(self):
        self.write('docs/plan.md', '- [x] **R1.1 Work.** **Done check:** done\n')
        self.write('docs/STATUS.md', self.status(stage='launched', gates=('G1', 'G2', 'G4'), tasks='- [x] R1.1\n- [x] R1 accepted\n', next_task='measure'))
        self.assertEqual(self.lifecycle(), [])
    def test_invalid_launch_state(self):
        self.write('docs/plan.md', '- [ ] **R1.1 Work.** **Done check:** done\n')
        self.write('docs/STATUS.md', self.status(stage='launched', gates=(), next_task='measure'))
        self.assertGreaterEqual(len(self.lifecycle()), 5)
    def test_duplicate_cards_and_missing_reports(self):
        self.write('docs/plan.md', '- [ ] **R1.1 Work.** **Done check:** done\n' * 2)
        self.write('docs/STATUS.md', self.status(tasks='- [ ] R1.1\n- [ ] R1.1\n- [x] R1 accepted\n'))
        D.check_plan_and_status(self.root / 'docs')
        messages = [message for _, message, _ in D.results]
        self.assertTrue(any('duplicate task IDs' in message for message in messages))
        self.assertEqual(sum('missing' in message for message in messages), 4)
    def test_heal_missing_tasks_without_inventing_approval(self):
        self.write('docs/plan.md', '- [x] **R1.2 Work.** **Done check:** done\n')
        before = D.front_matter(D.read(self.root / 'docs/STATUS.md'))
        D.heal(self.root)
        text = D.read(self.root / 'docs/STATUS.md')
        self.assertIn('- [ ] R1.2', D.section(text, 'Tasks'))
        self.assertEqual(before, D.front_matter(text))
        self.assertEqual(D.heal(self.root), [])
    def test_heal_creates_absent_tasks_section(self):
        self.write('docs/STATUS.md', self.status().replace('## Tasks', '## Old tasks'))
        self.write('docs/plan.md', '- [ ] **R1.2 Work.** **Done check:** done\n')
        D.heal(self.root)
        self.assertIn('R1.2', D.section(D.read(self.root / 'docs/STATUS.md'), 'Tasks'))
    def test_heal_preserves_newest_duplicate(self):
        entries = ['- duplicate'] + [f'- event {n}' for n in range(1, 30)] + ['- duplicate', '- oldest']
        self.write('docs/STATUS.md', self.status().split('## Log')[0] + '## Log\n' + '\n'.join(entries) + '\n## After\n- duplicate\n')
        D.heal(self.root)
        text = D.read(self.root / 'docs/STATUS.md')
        self.assertEqual(D.section(text, 'Log').strip().splitlines(), entries[:30])
        self.assertEqual((self.root / 'docs/reports/log-archive.md').read_text(encoding='utf-8').splitlines(), entries[30:])
        self.assertEqual(D.section(text, 'After').strip(), '- duplicate')
        self.assertEqual(D.heal(self.root), [])
    def test_metrics_malformed_records_and_actual_attempts(self):
        self.write('docs/reports/decisions.jsonl', '{bad\n[]\n{"action":"ask_owner"}\n{"answer":NaN}\n')
        self.write('docs/STATUS.md', self.status().split('## Log')[0] + '## Log\n- date · R1.1 · task · gate: pass · attempts: 1\n- date · R1.2 · task · gate: pass · attempts: 3\n- R1.3 · check: legacy\n- other attempts: 99\n')
        data = D.metrics(self.root)
        self.assertEqual(data['invalid_decision_lines'], [1, 2, 4])
        self.assertEqual(data['gate_first_pass_rate'], .5)
        self.assertEqual(data['avg_attempts'], 2)
        self.assertEqual(data['task_log_entries_missing_pass_attempts'], 1)
        self.assertEqual(self.main(D, str(self.root), '--metrics'), 0)
    def test_env_variants_and_example(self):
        for name in ['.env', '.env.staging', 'sub/.env.local', '.ENV.PRODUCTION']:
            self.assertTrue(D.is_secret_env(name))
        self.assertFalse(D.is_secret_env('.env.example'))
    def test_git_ignored_environment_and_safe_example(self):
        self.git('init', '-q')
        self.write('.gitignore', '.env*\n!.env.example\n')
        self.write('.env.example', 'FAKE_ONLY=\n')
        self.git('add', '.env.example')
        D.check_env_files(self.root)
        self.assertEqual(D.results, [])
    def test_git_tracked_staging_and_nested_secret(self):
        self.git('init', '-q')
        self.write('.gitignore', '.env*\n')
        self.write('.env.staging', 'FAKE_ONLY=fixture\n')
        self.write('nested/.env.custom', 'FAKE_ONLY=fixture\n')
        self.git('add', '-f', '.env.staging', 'nested/.env.custom')
        D.check_env_files(self.root)
        self.assertTrue(any('.env.staging' in message and 'nested/.env.custom' in message for _, message, _ in D.results))
    def test_git_comment_and_negation_are_not_ignores(self):
        self.git('init', '-q')
        self.write('.gitignore', '# .env*\n')
        D.check_env_files(self.root)
        self.assertTrue(any('not ignored' in message for _, message, _ in D.results))
        D.results.clear()
        self.write('.gitignore', '.env*\n!.env.staging\n')
        D.check_env_files(self.root)
        self.assertTrue(any('.env.staging' in message for _, message, _ in D.results))
    def test_unavailable_git_fails(self):
        with mock.patch.object(D.subprocess, 'run', side_effect=FileNotFoundError()):
            D.check_env_files(self.root)
        self.assertEqual(D.results[0][0], 'FAIL')
    def test_doctor_valid_project_cli(self):
        self.git('init', '-q')
        self.write('.gitignore', '.env*\n!.env.example\n')
        self.write('AGENTS.md', 'fixture rules')
        for name in D.BUILD_DOCS:
            self.write('docs/' + name, '### In\n### Out\n')
        self.write('docs/plan.md', '- [ ] **R1.1 Work.** **Done check:** done\n')
        self.assertEqual(self.main(D, str(self.root)), 0)
        self.assertEqual(self.main(D, str(self.root)), 0)
    def test_empty_plan_rejected_at_build(self):
        self.write('docs/plan.md', 'No tasks\n')
        D.check_plan_and_status(self.root / 'docs')
        self.assertTrue(any(level == 'FAIL' and 'no task cards' in message for level, message, _ in D.results))
    def test_accepted_release_cannot_hide_incomplete_tasks(self):
        self.write('docs/plan.md', '- [ ] **R1.1 Work.** **Done check:** done\n')
        self.write('docs/STATUS.md', self.status(tasks='- [ ] R1.1\n- [x] R1 accepted\n'))
        self.assertTrue(any('incomplete' in message for message in self.lifecycle()))
    def test_ignore_command_errors_fail(self):
        responses = [subprocess.CompletedProcess([], 0, '', ''), subprocess.CompletedProcess([], 128, '', 'error')]
        with mock.patch.object(D.subprocess, 'run', side_effect=responses):
            D.check_env_files(self.root)
        self.assertTrue(any(level == 'FAIL' and 'ignore check failed' in message for level, message, _ in D.results))
    def test_unknown_git_repository_fails(self):
        D.check_env_files(self.root)
        self.assertTrue(any(level == 'FAIL' and 'inventory unavailable' in message for level, message, _ in D.results))
    def test_heal_new_section_and_friction_do_not_change_gates(self):
        self.write('docs/STATUS.md', self.status(gates=()).replace('## Friction\n-\n', ''))
        D.heal(self.root)
        text = D.read(self.root / 'docs/STATUS.md')
        self.assertIn('## Friction', text)
        self.assertNotIn('[x] G', text)

class PackagingAndChecks(Fixtures):
    def test_packaging_isolated_round_trip_and_stale_removal(self):
        for name in P.ROOT_FILES:
            self.write(name, 'fixture\n')
        self.write('tools/example.py', 'x=1\n')
        self.write('tools/__pycache__/ignored.py', 'exclude\n')
        self.write('_archive/old.md', 'exclude\n')
        self.write('_publication/private.md', 'exclude\n')
        self.write('.env', 'FAKE_ONLY=fixture\n')
        self.write('Dual-Agent Desktop Automation Syste.md', 'exclude\n')
        self.write('vectospec-v4.0/stale.md', 'stale\n')
        with mock.patch.object(P, 'ROOT', self.root), contextlib.redirect_stdout(io.StringIO()):
            P.main()
        self.assertFalse((self.root / 'vectospec-v4.0/stale.md').exists())
        with zipfile.ZipFile(self.root / 'vectospec-v4.0.zip') as archive:
            self.assertEqual(len(archive.namelist()), len(P.ROOT_FILES) + 1)
            self.assertEqual(archive.read('vectospec/tools/example.py'), (self.root / 'tools/example.py').read_bytes())
            self.assertNotIn('FAKE_ONLY', ''.join(archive.namelist()))
    def test_source_and_function_sizes_and_syntax(self):
        for path in P.source_paths():
            if path.suffix not in {'.py', '.mjs', '.ps1'}:
                continue
            with self.subTest(file=str(path.relative_to(ROOT))):
                text = path.read_text(encoding='utf-8')
                self.assertLessEqual(len(text.splitlines()), 400)
                if path.suffix == '.py':
                    tree = ast.parse(text)
                    for node in ast.walk(tree):
                        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                            self.assertLessEqual(node.end_lineno - node.lineno + 1, 60, node.name)
    def test_size_scripts_normal_boundary_missing_empty(self):
        for name in ['scripts/check_size.py', 'scripts/check-size.mjs']:
            source = ROOT / 'templates' / name
            command = [sys.executable, '-B', str(source)] if source.suffix == '.py' else ['node', str(source)]
            self.assertNotEqual(self.run_cmd(*command, 'missing').returncode, 0)
            self.assertNotEqual(self.run_cmd(*command).returncode, 0)
            self.write('source.py', 'x=1\n' * 400)
            self.assertEqual(self.run_cmd(*command).returncode, 0)
            self.write('source.py', 'x=1\n' * 401)
            self.assertNotEqual(self.run_cmd(*command).returncode, 0)
            (self.root / 'source.py').unlink()
    def test_node_syntax(self):
        self.assertEqual(self.run_cmd('node', '--check', str(ROOT / 'templates/scripts/check-size.mjs')).returncode, 0)
    def test_scorer_thresholds(self):
        text = (ROOT / 'evals/scenarios.md').read_text(encoding='utf-8')
        expected = dict(re.findall(r'^\| (S\d+) \|.*\| (\w+) \|\s*$', text, flags=re.M))
        total = len(expected)
        self.assertGreaterEqual(total, 30)
        max_pass_wrong = int(total * 0.10)
        for wrong, expected_exit in [(0, 0), (max_pass_wrong, 0), (max_pass_wrong + 1, 1), (total, 1)]:
            answers = '\n'.join(f'{key}: ' + ('invalid' if i < wrong else value) for i, (key, value) in enumerate(expected.items()))
            self.write('answers.txt', answers)
            result = self.run_cmd(sys.executable, '-B', str(ROOT / 'tools/score_evals.py'), str(self.root / 'answers.txt'))
            self.assertEqual(result.returncode, expected_exit, result.stdout)
    def test_python_ci_contract_scripts_execute_in_fixture(self):
        workflow = (ROOT / 'templates/ci/python-check.yml').read_text(encoding='utf-8')
        for name in ['e2e.py', 'build.py']:
            self.assertIn('python scripts/' + name, workflow)
            self.write('scripts/' + name, 'print("fixture contract only")\n')
            self.assertEqual(self.run_cmd(sys.executable, 'scripts/' + name).returncode, 0)
        self.assertIn('contents: read', workflow)
    def test_redirected_package_output_rejected_without_writes(self):
        with mock.patch.object(P, 'ROOT', self.root), mock.patch.object(Path, 'is_symlink', return_value=True):
            with self.assertRaises(ValueError):
                P.main()
        self.assertFalse((self.root / 'vectospec-v4.0.zip').exists())
    def test_packaging_repeated_runs_keep_identical_contents(self):
        for name in P.ROOT_FILES:
            self.write(name, 'fixture\n')
        self.write('tools/tool.py', 'x=1\n')
        with mock.patch.object(P, 'ROOT', self.root), contextlib.redirect_stdout(io.StringIO()):
            P.main()
            before = (self.root / 'vectospec-v4.0.zip').read_bytes()
            P.main()
        self.assertEqual((self.root / 'vectospec-v4.0.zip').read_bytes(), before)
    def test_size_ignored_dependencies_do_not_mask_real_files(self):
        self.write('source.py', 'x=1\n')
        self.write('node_modules/dependency.py', 'x=1\n' * 401)
        for command in [[sys.executable, '-B', str(ROOT / 'templates/scripts/check_size.py')], ['node', str(ROOT / 'templates/scripts/check-size.mjs')]]:
            self.assertEqual(self.run_cmd(*command).returncode, 0)

if __name__ == '__main__':
    unittest.main(verbosity=2)

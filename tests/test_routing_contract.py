"""Routing interface regressions; no provider calls or downstream project edits."""
import contextlib
import io
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))

import decide


class RoutingContractTests(unittest.TestCase):
    def setUp(self):
        self.point = decide.load_points()['route_intent']

    def test_message_and_event_question_exposes_workflow_choices(self):
        instructions = self.point['instructions'].lower()
        self.assertIn('message or event', instructions)
        self.assertIn('workflow', instructions)
        self.assertIn('failed check', self.point['criteria']['debug'].lower())
        self.assertIn('diagnosis', self.point['criteria']['debug'].lower())
        self.assertIn('approved outcome', self.point['criteria']['change_request'].lower())
        self.assertIn('dependencies', self.point['criteria']['change_request'].lower())
        self.assertIn('authorized', self.point['criteria']['continue'].lower())
        self.assertIn('permission', self.point['criteria']['continue'].lower())

    def test_declared_workflows_reach_printed_action_and_retained_log(self):
        with tempfile.TemporaryDirectory() as folder:
            log_path = Path(folder) / 'decisions.jsonl'
            for label in ('debug', 'change_request', 'continue'):
                with self.subTest(label=label), mock.patch.object(decide, 'LOG_FILE', log_path):
                    output = io.StringIO()
                    with contextlib.redirect_stdout(output):
                        decide.finish('route_intent', self.point, 'private event', 'self', label, .9, None)
                    result = json.loads(output.getvalue())
                    self.assertEqual(result['action'], 'proceed:' + label)
                    record = json.loads(log_path.read_text(encoding='utf-8').splitlines()[-1])
                    self.assertEqual(record['action'], result['action'])
                    self.assertFalse(record['invalid_response'])
                    self.assertNotIn('private event', log_path.read_text(encoding='utf-8'))

    def test_internal_steps_are_not_aliases_for_declared_workflows(self):
        for label in ('diagnose', 'ask_owner'):
            with self.subTest(label=label):
                with self.assertRaises(ValueError):
                    decide.validate_answer(self.point, label, .9, None)
                self.assertEqual(decide.apply_policy(self.point, label, .9), 'ask_owner')
        self.assertEqual(decide.apply_policy(self.point, 'debug', .1), 'ask_one_question')
        self.assertEqual(decide.apply_policy(self.point, 'change_request', .1), 'ask_one_question')

    def test_permission_stop_is_not_absorbed_by_an_active_workflow(self):
        points = decide.load_points()
        self.assertEqual(decide.apply_policy(points['stop_and_ask'], 1, None), 'ask_owner')
        with mock.patch.object(decide, 'project_settings', return_value={'autonomy': '2', 'tier': 'expert'}):
            self.assertEqual(decide.apply_policy(points['ask_first_low_risk'], 1, None), 'ask_owner')
        self.assertEqual(decide.apply_policy(self.point, 'continue', .9), 'proceed:continue')

    def test_dispatch_destinations_retain_required_workflow_steps(self):
        core = (ROOT / 'START-HERE.md').read_text(encoding='utf-8')
        self.assertIn('diagnosis stays inside', core)
        self.assertIn('including unfinished outside dependencies', core)
        for label, filename in [('debug', 'debug.md'), ('change_request', 'change-request.md')]:
            self.assertIn(f'`{label}`', core)
            text = (ROOT / 'playbooks' / filename).read_text(encoding='utf-8')
            self.assertIn(f'`{label}`', text)
        debug = (ROOT / 'playbooks/debug.md').read_text(encoding='utf-8')
        for requirement in ('at most 3', 'Failed reruns count', 'never reset', 'exhaustion'):
            self.assertIn(requirement, debug)
        change = (ROOT / 'playbooks/change-request.md').read_text(encoding='utf-8')
        for requirement in ("Don't build any of it yet", '**Classify:**', '**Cost it:**',
                            '**Proposed**', 'update the brief, spec, plan cards and STATUS'):
            self.assertIn(requirement, change)

    def test_standalone_template_preserves_formal_scope_workflow(self):
        text = (ROOT / 'templates/AGENTS.md').read_text(encoding='utf-8')
        self.assertIn('`debug`', text)
        self.assertIn('`change_request`', text)
        for requirement in ('classify', 'cost', 'Proposed', 'plan', 'approval'):
            self.assertIn(requirement, text)

    def test_eval_workflow_labels_and_expectations_have_no_internal_alias(self):
        text = (ROOT / 'evals/scenarios.md').read_text(encoding='utf-8')
        labels = set(re.findall(r'`(\w+)`', text.split('**Action labels:**')[1].split('\n')[0]))
        expected = set(re.findall(r'^\| S\d+ \|.*\| (\w+) \|\s*$', text, re.M))
        self.assertTrue(expected <= labels)
        self.assertTrue({'debug', 'change_request'} <= labels)
        self.assertNotIn('diagnose', labels)
        self.assertIn('workflow, continuation or stop', text)


if __name__ == '__main__':
    unittest.main()

"""Regression for descriptive task records, run against a supplied source copy."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('metrics_doctor', ROOT / 'tools/doctor.py')
doctor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(doctor)


class MetricsRegression(unittest.TestCase):
    def event(self, attempts='1', gate='pass', task='R2.1', description='goals and steps'):
        return f'- 2026-09-30 · {task} · {description} · gate: {gate} · attempts: {attempts}'

    def test_whole_attempt_fields(self):
        for value in ('0', '-1', '1.5', '2 full checks', 'see report', '', '1 approved batch'):
            with self.subTest(value=value):
                result = doctor.task_events(self.event(value))
                self.assertIsNone(result['gate_first_pass_rate'])
                self.assertEqual(result['invalid_task_attempt_events'], 1)
        for value in ('1', '2', '99'):
            self.assertEqual(doctor.task_events(self.event(value))['avg_attempts'], int(value))

    def test_failed_and_pending_events_separate(self):
        result = doctor.task_events('\n'.join((self.event('2', 'fail'), self.event('1', 'pending'))))
        self.assertIsNone(result['avg_attempts'])
        self.assertEqual(result['failed_task_gate_events'], 1)
        self.assertEqual(result['pending_task_gate_events'], 1)
        self.assertEqual(result['task_log_entries_missing_pass_attempts'], 0)
        self.assertEqual(doctor.task_events(self.event('', 'fail'))['invalid_task_attempt_events'], 1)

    def test_gate_fields_and_duplicate_fields(self):
        for line in (self.event(gate='passed'), self.event(gate='not pass'),
                     self.event() + ' · gate: fail', self.event().replace('gate: pass', 'check: gate: pass')):
            result = doctor.task_events(line)
            self.assertEqual(result['invalid_task_gate_events'], 1)
            self.assertIsNone(result['avg_attempts'])
        self.assertEqual(doctor.task_events(self.event() + ' · attempts: 2')['invalid_task_attempt_events'], 1)

    def test_ids_and_event_denominator(self):
        for task in ('R1', 'R2.3a/b/c', 'R1.9/R1.9d', 'R2.1 trailing'):
            result = doctor.task_events(self.event(task=task))
            self.assertEqual(result['excluded_task_id_events'], 1)
            self.assertIsNone(result['avg_attempts'])
        result = doctor.task_events('\n'.join((self.event('1'), self.event('1'), self.event('4'))))
        self.assertEqual(result['passing_task_gate_events_with_attempts'], 3)
        self.assertEqual(result['avg_attempts'], 2)
        self.assertEqual(result['gate_first_pass_rate'], .67)

    def test_legacy_and_misleading_prose(self):
        lines = ['- date · R1.1 · task · gate: pass · attempts: 1',
                 '- R1.2 · check: legacy', '- other attempts: 99',
                 'We discussed R1.3 · task · gate: pass · attempts: 1']
        result = doctor.task_events('\n'.join(lines))
        self.assertEqual(result['legacy_task_log_events'], 2)
        self.assertEqual(result['invalid_task_gate_events'], 1)
        self.assertEqual(result['passing_task_gate_events_with_attempts'], 1)

    def test_archived_records(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'docs/reports').mkdir(parents=True)
            (root / 'docs/STATUS.md').write_text('## Log\n' + self.event('1'), encoding='utf-8')
            (root / 'docs/reports/log-archive.md').write_text(self.event('3'), encoding='utf-8')
            result = doctor.metrics(root)
            self.assertEqual(result['avg_attempts'], 2)
            self.assertEqual(result['passing_task_gate_events_with_attempts'], 2)

    def test_descriptions_preserve_attempt_metrics(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'docs').mkdir()
            (root / 'docs/STATUS.md').write_text(
                '---\nbudget: unknown/4\n---\n\n## Tasks\n'
                '- [x] R2.1\n- [x] R2.2\n\n## Log\n'
                '- 2026-09-30 · R2.1 · goals and steps · gate: pass · attempts: 2 · check: 226 pass\n'
                '- 2026-09-30 · R2.2 · numeric progress · gate: pass · attempts: 1 · check: 240 pass\n',
                encoding='utf-8')
            result = doctor.metrics(root)
            self.assertEqual(result['gate_first_pass_rate'], 0.5)
            self.assertEqual(result['avg_attempts'], 1.5)


if __name__ == '__main__':
    unittest.main()

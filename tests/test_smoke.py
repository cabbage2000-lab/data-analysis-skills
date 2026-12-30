"""Regression cases for the public report and synthetic data checks."""

from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import smoke_test
from prepare_evals import prepare_evals


class IndustryEvalTest(unittest.TestCase):
    def test_public_industry_inputs(self):
        samples = ROOT / 'examples/smoke'
        for number in range(15, 21):
            with self.subTest(number=number):
                case, = prepare_evals(samples, number)['evals']
                for name in case['files']:
                    self.assertIn(str(samples / name), case['prompt'])
                    self.assertGreater((samples / name).stat().st_size, 0)


class ReportTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.output = Path(temp.name) / 'report.html'
        self.data = smoke_test.check_report(ROOT / 'examples/sample_report.html')

    def check(self):
        self.output.write_text(smoke_test.render_report(self.data), encoding='utf-8')
        return smoke_test.check_report(self.output)

    def test_static_shell_cannot_substitute_for_content(self):
        for key in ('background', 'data_overview', 'conclusions'):
            with self.subTest(key=key):
                original = self.data.pop(key)
                with self.assertRaisesRegex(ValueError, key):
                    self.check()
                self.data[key] = {}
                with self.assertRaisesRegex(ValueError, key):
                    self.check()
                self.data[key] = original

    def test_require_chart_settings_only_for_present_charts(self):
        chart = self.data['sections'][0]['charts'][0]
        del chart['option']
        with self.assertRaisesRegex(ValueError, 'option'):
            self.check()
        self.data['sections'][0]['charts'] = [None]
        with self.assertRaisesRegex(ValueError, 'charts'):
            self.check()
        for section in self.data['sections']:
            section.pop('charts', None)
        self.assertEqual(self.check(), self.data)

    def test_reversed_monthly_sales_with_unchanged_total(self):
        root = self.output.parent
        for folder in ('scripts', 'examples', 'skills/data-analysis-skills'):
            shutil.copytree(ROOT / folder, root / folder)
        sales = root / 'examples/smoke/sales.csv'
        rows = sales.read_text().replace('01,S1,3000,30', '01,S1,5000,50')
        sales.write_text(rows.replace('03,S1,4200,42', '03,S1,2200,22'))
        result = subprocess.run([sys.executable, '-B', 'scripts/smoke_test.py'], cwd=root,
                                capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('monthly', result.stderr)

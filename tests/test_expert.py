"""Check WorkBuddy package contents and preserve the last valid ZIP on failure."""

import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
import zipfile


ROOT = Path(__file__).resolve().parents[1]


class ExpertTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for folder in ('packaging/workbuddy', 'skills/data-analysis-skills'):
            shutil.copytree(ROOT / folder, self.root / folder)
        shutil.copy2(ROOT / 'LICENSE', self.root)

    def build(self):
        return subprocess.run([sys.executable, '-B', 'packaging/workbuddy/package_expert.py', 'out'],
                              cwd=self.root, capture_output=True, text=True)

    def test_package_version_matches_plugin_manifests(self):
        self.assertEqual(self.build().returncode, 0)
        archive, = (self.root / 'out').glob('*.zip')
        name, version = archive.stem.rsplit('-v', 1)
        with zipfile.ZipFile(archive) as package:
            manifest = json.loads(package.read(f'{name}/.codebuddy-plugin/plugin.json'))
        self.assertEqual(manifest['version'], version)
        for path in ('.claude-plugin/plugin.json', '.codex-plugin/plugin.json'):
            self.assertEqual(json.loads((ROOT / path).read_text())['version'], version)
        market = json.loads((ROOT / '.claude-plugin/marketplace.json').read_text())
        plugin = next(p for p in market['plugins'] if p['name'] == 'data-analysis-skills')
        self.assertEqual(plugin['version'], version)

    def test_industry_routes_ship_with_the_skill(self):
        self.assertEqual(self.build().returncode, 0)
        archive, = (self.root / 'out').glob('*.zip')
        source = self.root / 'skills/data-analysis-skills'
        templates = {path.name for path in (source / 'industries').glob('*.md')}
        with zipfile.ZipFile(archive) as package:
            prefix = f'{archive.name.split("-v")[0]}/skills/data-analysis-skills/'
            entry = package.read(prefix + 'SKILL.md').decode()
            routes = re.findall(r'^\| `industries/([\w-]+\.md)` \|', entry, re.MULTILINE)
            self.assertCountEqual(routes, templates)
            self.assertIn('general.md', routes)
            for name in routes:
                self.assertEqual(package.read(prefix + 'industries/' + name),
                                 (source / 'industries' / name).read_bytes())

    def test_invalid_png_cannot_replace_last_build(self):
        avatar = self.root / 'packaging/workbuddy/avatars/expert.png'
        png = avatar.read_bytes()
        self.assertEqual(self.build().returncode, 0)
        archive, = (self.root / 'out').glob('*.zip')
        good = archive.read_bytes()
        with zipfile.ZipFile(archive) as package:
            self.assertIsNone(package.testzip())
            self.assertEqual(package.read(f'{archive.name.split("-v")[0]}/avatars/expert.png'), png)
        changed = bytearray(png)
        changed[changed.index(b'IDAT') + 5] ^= 1
        for bad in (png[:24], png[:-12], png[:33] + png[-12:], changed):
            with self.subTest(length=len(bad)):
                avatar.write_bytes(bad)
                result = self.build()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('PNG', result.stderr)
                self.assertEqual(archive.read_bytes(), good)
        avatar.write_bytes(png)
        self.assertEqual(self.build().returncode, 0)
        self.assertEqual(archive.read_bytes(), good)

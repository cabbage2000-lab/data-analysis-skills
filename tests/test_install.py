"""Exercise the installation commands against disposable host directories."""

import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
NAME = 'data-analysis-skills'


class InstallationTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory(prefix='skill install ')
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / 'skills' / NAME
        shutil.copytree(ROOT / 'skills' / NAME, self.source)
        shutil.copy2(ROOT / 'sync-to-user.sh', self.root)
        self.home = self.root / 'home'
        self.home.mkdir()
        self.claude = self.home / '.claude' / 'skills' / NAME
        self.env = dict(HOME=str(self.home), PATH=os.environ['PATH'], TMPDIR=str(self.root))

    def sync(self, **overrides):
        return subprocess.run(['bash', 'sync-to-user.sh'], cwd=self.root,
                              env={**self.env, **overrides}, capture_output=True, text=True)

    def test_developer_links(self):
        self.claude.parent.mkdir(parents=True)
        self.claude.symlink_to(self.source)
        result = self.sync()
        self.assertEqual(result.returncode, 0)
        self.assertIn('symlink to source', result.stdout)
        other = self.root / 'other checkout' / NAME
        shutil.copytree(self.source, other)
        note = other / 'local-notes.md'
        note.write_text('keep')
        self.claude.unlink()
        self.claude.symlink_to(other)
        self.assertNotEqual(self.sync(DATA_ANALYSIS_CLAUDE_SKILL=str(self.claude) + '/').returncode, 0)
        self.assertEqual(note.read_text(), 'keep')

    def test_all_targets_checked_before_mirroring(self):
        self.assertEqual(self.sync().returncode, 0)
        marker = self.claude / 'old-resource'
        marker.touch()
        project = self.root / 'project'
        skills = project / '.agents' / 'skills'
        sibling = skills / 'other' / 'SKILL.md'
        sibling.parent.mkdir(parents=True)
        sibling.write_text('---\nname: other\n---\nExample:\nname: data-analysis-skills\n')
        for dest in (project, skills, sibling.parent):
            with self.subTest(dest=dest):
                result = self.sync(DATA_ANALYSIS_CODEX_SKILL=str(dest))
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(str(dest), result.stderr)
                self.assertTrue(marker.exists())
                self.assertIn('name: other', sibling.read_text())
        self.assertEqual(self.sync(DATA_ANALYSIS_CODEX_SKILL=str(skills / NAME)).returncode, 0)
        self.assertTrue((skills / NAME / 'SKILL.md').exists())
        self.assertFalse(marker.exists())
        self.assertTrue(sibling.exists())

    def test_same_size_and_timestamp_upgrade(self):
        original = self.source / 'SKILL.md'
        self.assertEqual(self.sync().returncode, 0)
        installed = self.claude / 'SKILL.md'
        installed.write_bytes(original.read_bytes().replace(b'version:', b'VERSION:', 1))
        self.assertNotEqual(original.read_bytes(), installed.read_bytes())
        shutil.copystat(original, installed)
        self.assertEqual(self.sync().returncode, 0)
        self.assertEqual(installed.read_bytes(), original.read_bytes())

    def test_incomplete_package_preserves_previous_renderer(self):
        renderer = Path('scripts/render_report.py')
        self.assertEqual(self.sync().returncode, 0)
        before = (self.claude / renderer).read_bytes()
        (self.source / renderer).unlink()
        self.assertNotEqual(self.sync().returncode, 0)
        self.assertEqual((self.claude / renderer).read_bytes(), before)

    def test_package_predating_the_renderer(self):
        (self.source / 'scripts/render_report.py').unlink()
        (self.source / 'SKILL.md').write_text(f'---\nname: {NAME}\n---\nUse the template directly.')
        self.assertEqual(self.sync().returncode, 0)
        self.assertIn('directly', (self.claude / 'SKILL.md').read_text())

    def test_three_host_install_and_upgrade(self):
        hosts = ('.claude', '.codex', '.workbuddy')
        for host in hosts:
            (self.home / host).mkdir()
        for release in ('first', 'upgrade'):
            (self.source / 'release.txt').write_text(release)
            self.assertEqual(self.sync().returncode, 0)
            for host in hosts:
                with self.subTest(release=release, host=host):
                    dest = self.home / host / 'skills' / NAME
                    self.assertEqual((dest / 'release.txt').read_text(), release)
                    self.assertEqual((dest / 'SKILL.md').read_bytes(), (self.source / 'SKILL.md').read_bytes())
                    self.assertFalse((dest / NAME).exists())

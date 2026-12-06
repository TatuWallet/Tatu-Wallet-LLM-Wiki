"""Testes com dados sintéticos; não acessam os arquivos reais da Wiki."""
import tempfile
import unittest
from pathlib import Path
from validate_wiki import validate


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.wiki = self.root / 'wiki'
        self.wiki.mkdir()
        self.write('index.md', '---\nokf_version: "0.3"\n---\n# Índice\n\n- [A](a.md)\n')
        self.write('log.md', '# Log\n\n## 2026-12-06\n\n- Teste\n')
        self.page = '---\ntype: concept\ntitle: A\ndescription: Teste\nsources: [{resource: "https://example.invalid"}]\ngenerated: {by: "agent:test", at: "2026-12-06"}\n---\n# A\n'
        self.write('a.md', self.page)

    def write(self, name, text):
        (self.wiki / name).write_text(text, encoding='utf-8')

    def run_check(self):
        return validate(self.root, check_git=False)

    def test_valid(self):
        _, errors, warnings = self.run_check()
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_broken_link(self):
        self.write('a.md', self.page + '\n[Ausente](missing.md)\n')
        self.assertTrue(any('destino interno inexistente' in e for e in self.run_check()[1]))

    def test_duplicate_yaml(self):
        self.write('a.md', self.page.replace('type: concept', 'type: concept\ntype: source'))
        self.assertTrue(any('frontmatter inválido' in e for e in self.run_check()[1]))

    def test_secret_redaction(self):
        marker = '-----BEGIN ' + 'PRIVATE KEY-----'
        self.write('a.md', self.page + marker)
        errors = self.run_check()[1]
        self.assertTrue(any('chave privada PEM' in e for e in errors))
        self.assertTrue(all(marker not in e for e in errors))

    def test_unreachable(self):
        self.write('b.md', self.page.replace('title: A', 'title: B'))
        self.assertTrue(any('não alcançável' in w for w in self.run_check()[2]))

    def test_reserved_log(self):
        self.write('log.md', '---\ntype: concept\n---\n# Log\n')
        self.assertTrue(any('log.md não deve' in e for e in self.run_check()[1]))

    def test_root_relative_source(self):
        self.write('a.md', self.page.replace('https://example.invalid', '/missing.md'))
        self.assertTrue(any('destino interno inexistente' in e for e in self.run_check()[1]))


if __name__ == '__main__':
    unittest.main()

"""Tests for privacy_check.py. Samples are put together at run time so this file holds none itself."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
from privacy_check import BAD_NAME, scan_text  # noqa: E402


def found(text):
    return {what for _, what in scan_text(text)}


class Finds(unittest.TestCase):
    def test_secrets(self):
        self.assertIn("a private key", found("-----BEGIN RSA " + "PRIVATE KEY-----"))
        self.assertIn("an AWS access key", found("AKIA" + "ABCDEFGHIJKLMNOP"))
        self.assertIn("a GitHub token", found("ghp_" + "a" * 36))
        self.assertIn("an API key", found("sk-" + "ant-" + "x" * 30))
        self.assertIn("a signed token (JWT)", found("eyJ" + "a" * 10 + ".eyJ" + "b" * 10 + "." + "c" * 10))
        self.assertIn("a credential in a URL", found("https://bob:" + "hunter2222" + "@host.test/x"))
        self.assertIn("a secret with a value", found("pass" + "word = " + "Tr0ub4dor3xyz"))
        self.assertIn("a secret with a value", found('"api_' + 'key": "' + "abcdef123456789" + '"'))

    def test_personal(self):
        self.assertIn("an email address", found("write to jane.doe" + "@" + "mail.test.io"))
        self.assertIn("a phone number", found("call (512) " + "555-0147"))
        self.assertIn("a phone number", found("call 512-" + "555-0147"))
        self.assertIn("a network address", found("server at 10.1." + "2.3"))
        self.assertIn("a person's folder in a path", found("C:\\Users\\" + "jane\\notes"))
        self.assertIn("a person's folder in a path", found("/home/" + "jane/.ssh"))

    def test_file_names(self):
        for name in (".env", "config/.env.local", "id_rsa", "deploy.pem", "x/credentials.json"):
            self.assertTrue(BAD_NAME.search(name), name)
        for name in ("README.md", "skills/security-check/SKILL.md", "install.sh", "docs/keynote.md"):
            self.assertFalse(BAD_NAME.search(name), name)


class LeavesAlone(unittest.TestCase):
    def test_ordinary_text(self):
        for text in (
            "Co-Authored-By: Claude <noreply@anthropic.com>",
            "someone@example.com and 12345+name@users.noreply.github.com",
            "listen on 127.0.0.1 only",
            "version 1.2.3 of 10.0 and 2026-12-29 at 7:52 AM",
            "/home/user/project and %USERPROFILE%\\.claude and C:\\Users\\<name>",
            "grep -nEi '(api[_-]?key|secret|token|password)\\s*[:=]' | cut -c1-200",
            "token: <your token>, password=$PASSWORD, secret: ${{ secrets.X }}",
            "gh api -X PUT repos/<owner>/<repo>/pulls/<n>/merge -f sha=<sha>",
            "a 45 minute limit, 2,000 minutes a month, step 3 of 7",
        ):
            self.assertEqual(found(text), set(), text)

    def test_allow_marker(self):
        self.assertEqual(found("call 512-" + "555-0147  <!-- privacy-check: allow -->"), set())


if __name__ == "__main__":
    unittest.main()

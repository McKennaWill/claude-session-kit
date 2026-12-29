#!/usr/bin/env python3
"""Fails when the repository holds something that should not be public.

    python3 checks/privacy_check.py            # every tracked file, and every commit's author and message
    python3 checks/privacy_check.py --staged   # what is staged, before a commit

This repository is public. It looks for secrets (keys, tokens, private keys, passwords with a value), personal
details (email addresses, phone numbers, a person's folder in a file path, network addresses) and files that
usually hold secrets. It cannot recognise a person's name, a street or a private project by sight: those are
kept out by the rule in global/CLAUDE.md and by reading the diff.

A line that must show such a pattern on purpose (an example in a skill) ends with:  privacy-check: allow
Standard library only.
"""
import re
import subprocess
import sys

ALLOW = "privacy-check: allow"
SKIP_FILES = {"checks/privacy_check.py", "checks/test_privacy_check.py"}

OK_EMAIL = re.compile(r"(?i)^(noreply@anthropic\.com|[\w.+-]+@users\.noreply\.github\.com|noreply@github\.com"
                      r"|[\w.+-]+@example\.(com|org|net))$")
OK_IP = re.compile(r"^(127\.0\.0\.1|0\.0\.0\.0|255\.255\.255\.\d+|192\.0\.2\.\d+|198\.51\.100\.\d+|203\.0\.113\.\d+)$")
OK_HOME = {"user", "runner", "you", "me", "name", "username", "owner"}

RULES = [
    ("a private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("an AWS access key", re.compile(r"\b(AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("a GitHub token", re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b")),
    ("an API key", re.compile(r"\b(sk-[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{30,}|xox[baprs]-[A-Za-z0-9-]{10,})")),
    ("a signed token (JWT)", re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}")),
    ("a credential in a URL", re.compile(r"[a-z][a-z0-9+.-]*://[^/\s:@<>]+:[^/\s:@<>]+@")),
    ("a secret with a value", re.compile(
        r"(?i)\b(pass(word|wd)?|secret|token|api[_-]?key|client[_-]?secret|bearer)\b[\"']?\s*[:=]\s*[\"']?"
        r"(?![<$({\[])[A-Za-z0-9/+_.-]{12,}")),
    ("a phone number", re.compile(r"(?<![\w.-])(\+?1[ .-]?)?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?![\w-])")),
]
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
IP = re.compile(r"(?<![\d.])(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})(?![\d.])")
HOME = re.compile(r"(?i)(?:[A-Z]:[\\/]+Users[\\/]+|/Users/|/home/)([A-Za-z0-9._-]+)")
BAD_NAME = re.compile(r"(?i)(^|/)(\.env(\..*)?|id_(rsa|dsa|ecdsa|ed25519)|credentials(\..*)?|secrets?(\.\w+)?"
                      r"|.*\.(pem|key|p12|pfx|keystore|jks))$")


def scan_text(text):
    """Yields (line number, what) for each finding in text."""
    for n, line in enumerate(text.splitlines(), 1):
        if ALLOW in line:
            continue
        for what, rule in RULES:
            if rule.search(line):
                yield n, what
        for m in EMAIL.finditer(line):
            if not OK_EMAIL.match(m.group(0)):
                yield n, "an email address"
        for m in IP.finditer(line):
            if all(int(p) <= 255 for p in m.groups()) and not OK_IP.match(m.group(0)):
                yield n, "a network address"
        for m in HOME.finditer(line):
            if m.group(1).lower() not in OK_HOME:
                yield n, "a person's folder in a path"


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout


def main(argv):
    staged = "--staged" in argv
    found = []
    names = git("diff", "--cached", "--name-only", "--diff-filter=ACMR") if staged else git("ls-files")
    for path in filter(None, names.splitlines()):
        if BAD_NAME.search(path):
            found.append(f"{path}: a file that usually holds secrets")
        if path in SKIP_FILES:
            continue
        try:
            text = git("show", f":{path}") if staged else open(path, encoding="utf-8").read()
        except (UnicodeDecodeError, subprocess.CalledProcessError, OSError):
            found.append(f"{path}: not readable as text (binary files are not allowed here)")
            continue
        found += [f"{path}:{n}: {what}" for n, what in scan_text(text)]
    if not staged:
        for line in git("log", "--format=%h%x09%ae%x09%ce").splitlines():
            commit, *emails = line.split("\t")
            for e in emails:
                if not OK_EMAIL.match(e):
                    found.append(f"commit {commit}: an author or committer email that is not a no-reply address")
        for block in git("log", "--format=%h%x00%B%x01").split("\x01"):
            if "\x00" in block:
                commit, body = block.strip().split("\x00", 1)
                found += [f"commit {commit} message, line {n}: {what}" for n, what in scan_text(body)]
    for f in found:  # never print the matched text: CI logs are public too
        print(f)
    print(f"privacy check: {len(found)} finding(s)" if found else "privacy check: clean")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

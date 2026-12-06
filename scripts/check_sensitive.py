#!/usr/bin/env python3
"""
Zero-dependency sensitive & personal information guard for Git hooks and CI.

Modes:
  --staged          Scan staged changes in the Git index (for pre-commit)
  --push-range REF  Scan added lines in commits reachable from HEAD not in REF (for pre-push)
  --all             Scan all Git-tracked text files (for CI / manual audits)

Local-only custom patterns (never committed to public repos):
  Add one regex per line (blank lines and '#' comments ignored) in:
    .git/sensitive-patterns.local

Inline escape hatch for intentional examples:
  Add `sensitive-check: ignore` on the same line.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

# Files that should never be committed to a public repo
BLOCKED_FILENAMES = (
    re.compile(r"(^|/)\.env(\.[^/]+)?$"),
    re.compile(r"(^|/)\.DS_Store$"),
    re.compile(r"(^|/)id_(rsa|dsa|ecdsa|ed25519)(\.pub)?$"),
    re.compile(r"\.(pem|key|p12|pfx|kdbx)$", re.I),
    re.compile(r"(^|/)\.obsidian/workspace[^/]*\.json$"),
)

# Built-in generic rules safe to version-control in a public repository
BUILTIN_RULES: list[tuple[str, re.Pattern[str]]] = [
    ("private-key-block", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("github-token", re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("aws-access-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z\-_]{35}\b")),
    ("openai-or-llm-key", re.compile(r"\bsk-(proj-|ant-)?[A-Za-z0-9\-_]{20,}\b")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9\-]{10,}\b")),
    (
        "hardcoded-secret-assignment",
        re.compile(
            r"""(?i)\b(api[_-]?key|secret[_-]?key|access[_-]?token|auth[_-]?token|password)\s*[:=]\s*["'][A-Za-z0-9/\+=._\-]{16,}["']"""
        ),
    ),
    ("local-macos-path", re.compile(r"/Users/[A-Za-z0-9._-]+/")),
    ("local-linux-path", re.compile(r"/home/[A-Za-z0-9._-]+/")),
    ("local-windows-path", re.compile(r"[A-Za-z]:\\Users\\[A-Za-z0-9._-]+\\")),
    ("google-drive-or-docs-url", re.compile(r"https?://(drive|docs)\.google\.com/")),
    ("email-address", re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b")),
]

# Benign placeholder domains/emails allowed in documentation & examples
ALLOWED_EMAIL_DOMAINS = (
    "@example.com",
    "@example.org",
    "@example.net",
    "@users.noreply.github.com",
)

TEXT_SKIP_EXTS = {
    ".pdf", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico",
    ".zip", ".tar", ".gz", ".woff", ".woff2", ".ttf", ".eot",
}

SELF_SKIP_PATHS = {"scripts/check_sensitive.py"}


def repo_root() -> Path:
    out = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
    return Path(out)


def load_local_rules(root: Path) -> list[tuple[str, re.Pattern[str]]]:
    local_file = root / ".git" / "sensitive-patterns.local"
    rules: list[tuple[str, re.Pattern[str]]] = []
    if not local_file.is_file():
        return rules
    for idx, raw in enumerate(local_file.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        try:
            rules.append((f"local-rule-{idx}", re.compile(line, re.I)))
        except re.error as exc:
            print(f"WARN: invalid regex in {local_file}:{idx}: {exc}", file=sys.stderr)
    return rules


def is_binary_bytes(data: bytes) -> bool:
    return b"\x00" in data[:4096]


def redact_match(text: str) -> str:
    if len(text) <= 8:
        return "***"
    return f"{text[:4]}...{text[-3:]}"


def check_filename(rel_path: str) -> list[str]:
    hits: list[str] = []
    for pat in BLOCKED_FILENAMES:
        if pat.search(rel_path):
            hits.append(f"blocked-filename ({pat.pattern})")
    return hits


def scan_lines(
    rel_path: str,
    lines: list[tuple[int, str]],
    rules: list[tuple[str, re.Pattern[str]]],
) -> list[str]:
    if rel_path in SELF_SKIP_PATHS:
        return []
    if Path(rel_path).suffix.lower() in TEXT_SKIP_EXTS:
        return []

    findings: list[str] = []
    for lineno, line in lines:
        if "sensitive-check: ignore" in line:
            continue
        for rule_name, pat in rules:
            for m in pat.finditer(line):
                matched = m.group(0)
                if rule_name == "email-address" and any(
                    matched.lower().endswith(dom) for dom in ALLOWED_EMAIL_DOMAINS
                ):
                    continue
                findings.append(
                    f"{rel_path}:{lineno} [{rule_name}] matched {redact_match(matched)!r}"
                )
    return findings


def scan_staged(root: Path, rules: list[tuple[str, re.Pattern[str]]]) -> list[str]:
    findings: list[str] = []
    out = subprocess.check_output(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
        cwd=root,
        text=True,
    )
    files = [f for f in out.splitlines() if f.strip()]
    for rel in files:
        for hit in check_filename(rel):
            findings.append(f"{rel}:0 [{hit}]")
        if rel in SELF_SKIP_PATHS or Path(rel).suffix.lower() in TEXT_SKIP_EXTS:
            continue
        raw = subprocess.check_output(["git", "show", f":{rel}"], cwd=root)
        if is_binary_bytes(raw):
            continue
        text = raw.decode("utf-8", errors="replace")
        indexed = [(i + 1, ln) for i, ln in enumerate(text.splitlines())]
        findings.extend(scan_lines(rel, indexed, rules))
    return findings


def scan_all_tracked(root: Path, rules: list[tuple[str, re.Pattern[str]]]) -> list[str]:
    findings: list[str] = []
    out = subprocess.check_output(["git", "ls-files"], cwd=root, text=True)
    for rel in [f for f in out.splitlines() if f.strip()]:
        for hit in check_filename(rel):
            findings.append(f"{rel}:0 [{hit}]")
        if rel in SELF_SKIP_PATHS or Path(rel).suffix.lower() in TEXT_SKIP_EXTS:
            continue
        fpath = root / rel
        if not fpath.is_file():
            continue
        raw = fpath.read_bytes()
        if is_binary_bytes(raw):
            continue
        text = raw.decode("utf-8", errors="replace")
        indexed = [(i + 1, ln) for i, ln in enumerate(text.splitlines())]
        findings.extend(scan_lines(rel, indexed, rules))
    return findings


def scan_push_range(
    root: Path,
    rev_range: str,
    rules: list[tuple[str, re.Pattern[str]]],
) -> list[str]:
    findings: list[str] = []
    # Check filenames touched in range
    names_out = subprocess.check_output(
        ["git", "log", "--name-only", "--pretty=format:", rev_range],
        cwd=root,
        text=True,
    )
    for rel in sorted({ln.strip() for ln in names_out.splitlines() if ln.strip()}):
        for hit in check_filename(rel):
            findings.append(f"{rel}:0 [{hit}]")

    # Check every added line in diff across the push range
    diff_out = subprocess.check_output(
        ["git", "log", "-p", "--unified=0", "--no-color", rev_range],
        cwd=root,
        text=True,
        errors="replace",
    )
    cur_file = ""
    cur_line = 0
    for ln in diff_out.splitlines():
        if ln.startswith("+++ b/"):
            cur_file = ln[6:]
            cur_line = 0
        elif ln.startswith("@@ "):
            m = re.search(r"\+(\d+)", ln)
            cur_line = int(m.group(1)) if m else 0
        elif ln.startswith("+") and not ln.startswith("+++"):
            if cur_file:
                findings.extend(scan_lines(cur_file, [(cur_line, ln[1:])], rules))
            cur_line += 1
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Check for personal/sensitive info in Git changes.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--staged", action="store_true", help="Scan staged files (pre-commit)")
    group.add_argument("--all", action="store_true", help="Scan all tracked files (CI / audit)")
    group.add_argument("--push-range", metavar="RANGE", help="Scan added lines in git rev range")
    args = parser.parse_args()

    root = repo_root()
    rules = BUILTIN_RULES + load_local_rules(root)

    if args.staged:
        findings = scan_staged(root, rules)
    elif args.all:
        findings = scan_all_tracked(root, rules)
    else:
        findings = scan_push_range(root, args.push_range, rules)

    if findings:
        print("BLOCKED: Potential personal or sensitive information detected:", file=sys.stderr)
        for item in findings:
            print(f"  - {item}", file=sys.stderr)
        print(
            "\nFix the finding(s) above, or append `sensitive-check: ignore` to an intentional example line.",
            file=sys.stderr,
        )
        return 1

    print("sensitive-check: OK (0 findings)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

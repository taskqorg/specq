"""Validate local Markdown links, skill front matter, unmodified upstream snapshots and the specq contract lint."""
import hashlib
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
errors = []
# Tracked and untracked-unignored files; skips nested worktrees and .git.
listed = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard', '*.md'],
                        cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\0')
files = [ROOT / name for name in dict.fromkeys(listed) if name and 'vendor' not in pathlib.PurePath(name).parts]
for path in files:
    text = path.read_text()
    if not text.endswith('\n'):
        errors.append(f'{path.relative_to(ROOT)}: missing final newline')
    for bare in re.findall(r'(?m)^(?:- \*\*|#+ )(?!SPECQ-)([A-Z]{1,2}\d+(?:\.\d+)?)[. ]', text):
        errors.append(f'{path.relative_to(ROOT)}: rule ID {bare} lacks scope; use SPECQ-{bare}')
    for link in re.findall(r'\]\(([^)]+)\)', text):
        if '://' in link or link.startswith('#'):
            continue
        target = (path.parent / link.split('#')[0]).resolve()
        if not target.is_relative_to(ROOT) or not target.exists():
            errors.append(f'{path.relative_to(ROOT)}: broken local link {link}')
for skill in sorted((ROOT / 'skills').glob('*/SKILL.md')):
    head = re.match(r'---\n(.*?)\n---\n', skill.read_text(), re.S)
    fields = dict(line.split(': ', 1) for line in head.group(1).splitlines() if ': ' in line) if head else {}
    if fields.get('name') != skill.parent.name or not fields.get('description'):
        errors.append(f'{skill.relative_to(ROOT)}: front matter needs name {skill.parent.name} and a description')
manifest = json.loads((ROOT / 'caveman/vendor/caveman/source.json').read_text())
for name, entry in manifest['files'].items():
    digest = hashlib.sha256((ROOT / 'caveman/vendor/caveman' / name).read_bytes()).hexdigest()
    if digest != entry['sha256']:
        errors.append(f'Changed upstream snapshot: {name}')
lint = ROOT / 'engineering/scripts'
for command in ([sys.executable, lint / 'contract_lint.py', ROOT / 'specq.md'],
                [sys.executable, '-m', 'unittest', '-q', 'contract_lint_test']):
    if subprocess.run(command, cwd=lint).returncode:
        errors.append(f'Failed: {" ".join(map(str, command[1:]))}')
if errors:
    raise SystemExit('\n'.join(errors))
print(f'PASS: {len(files)} Markdown files; local links, upstream checksums and contract lint verified.')

#!/usr/bin/env python3
"""Validate the 99-skill kit. Exit 1 with one error per line on failure."""
import pathlib, re, json, sys, urllib.parse

root = pathlib.Path(__file__).parent.parent
skills = sorted(p for p in (root / 'skills').iterdir() if p.is_dir())
errors = []
if len(skills) != 99:
    errors.append(f'expected 99 skills, found {len(skills)}')
names = [d.name for d in skills]

EMPTY_SLOTS = [
    (r'starting with: \.', 'empty How starting slot'),
    (r'\b0 method steps\b', 'zero method steps claim'),
    (r'^Start here:\s*$', 'empty Quick start slot'),
    (r'\| (?:Start|Finish) with:\s*\|', 'empty Do/Do not slot'),
    (r'step one \(\)', 'empty FAQ step slot'),
    (r'flowchart TD\s*\n\s*\n```', 'empty diagram'),
    (r'A careful run:\s*\n\s*\n\s*\nThe output', 'empty worked example'),
    (r'## Common mistakes\s*\n\s*\n##', 'empty common mistakes'),
    (r'^- Method steps: 0\.', 'zero method steps in Numbers'),
]

for d in skills:
    p = d / 'SKILL.md'
    if not p.exists():
        errors.append(f'{d.name}: missing SKILL.md')
        continue
    t = p.read_text()
    m = re.match(r'---\n(.*?)\n---', t, re.S)
    if not m:
        errors.append(f'{d.name}: bad frontmatter')
        continue
    fm = m.group(1)
    name = re.search(r'^name: (.+)$', fm, re.M)
    if not name or name.group(1).strip() != d.name:
        errors.append(f'{d.name}: name mismatch')
    dm = re.search(r'^description: (".+")$', fm, re.M)
    desc = None
    if not dm:
        errors.append(f'{d.name}: description must be quoted YAML')
    else:
        desc = json.loads(dm.group(1))
        if not 100 <= len(desc) <= 1024:
            errors.append(f'{d.name}: description length {len(desc)}')
    for sec in ['## What, why, who, how', '## Diagram', '## Finish checklist', '## Quick start']:
        if sec not in t:
            errors.append(f'{d.name}: missing {sec}')
    if '—' in t:
        errors.append(f'{d.name}: em dash found')
    if re.search(r'(api[_-]?key|secret|password)\s*[:=]\s*\S{12,}', t, re.I):
        errors.append(f'{d.name}: possible secret')

    reflex = re.search(r'^## [^\n]*reflex[^\n]*$\n(.*?)(?=^## |\Z)', t, re.M | re.I | re.S)
    if not reflex or not reflex.group(1).strip():
        errors.append(f'{d.name}: missing or empty reflex section')

    for pattern, label in EMPTY_SLOTS:
        if re.search(pattern, t, re.M):
            errors.append(f'{d.name}: {label}')

    pre = t.split('## When to use this')[0]
    steps = re.findall(r'^(\d+)\. ', pre, re.M)
    n = len(steps)
    if n == 0:
        errors.append(f'{d.name}: no numbered method steps')
    elif steps != [str(i) for i in range(1, n + 1)]:
        errors.append(f'{d.name}: method steps not sequential 1..{n}: {steps}')
    how = re.search(r'\*\*How:\*\* Work the (\d+) method steps .*?starting with: (.+?)\. Keep', t, re.S)
    if not how:
        errors.append(f'{d.name}: missing How method claim')
    else:
        if int(how.group(1)) != n:
            errors.append(f'{d.name}: How claims {how.group(1)} method steps, actual {n}')
        if not how.group(2).strip():
            errors.append(f'{d.name}: How starting slot empty')
    claim = re.search(r'^- Method steps: (\d+)\.', t, re.M)
    if not claim:
        errors.append(f'{d.name}: missing Method steps number')
    elif int(claim.group(1)) != n:
        errors.append(f'{d.name}: Numbers claims {claim.group(1)} method steps, actual {n}')
    if '## Worked example' in t and '## Anti-patterns' in t:
        example = t.split('## Worked example')[1].split('## Anti-patterns')[0]
        ex_steps = re.findall(r'^(\d+)\. ', example, re.M)
        if len(ex_steps) != n:
            errors.append(f'{d.name}: worked example has {len(ex_steps)} steps, method has {n}')
    if '## Finish checklist' in t and '## Numbers' in t:
        checklist = t.split('## Finish checklist')[1].split('## Numbers')[0]
        items = len(re.findall(r'^- \[ \]', checklist, re.M))
        chk_claim = re.search(r'Checklist items to pass: (\d+)', t)
        if not chk_claim or int(chk_claim.group(1)) != items:
            errors.append(f'{d.name}: checklist claim {chk_claim.group(1) if chk_claim else None}, actual {items}')
    if desc is not None:
        desc_claim = re.search(r'Description length: (\d+)', t)
        if not desc_claim or int(desc_claim.group(1)) != len(desc):
            errors.append(f'{d.name}: description length claim {desc_claim.group(1) if desc_claim else None}, actual {len(desc)}')

    if not (root / 'evals' / f'{d.name}.md').exists():
        errors.append(f'{d.name}: missing evals/{d.name}.md')

# No prose paragraph may be identical across more than 10 skills: templated
# filler (the old universal Where / Why not lines) must stay bespoke per skill.
# A paragraph is a blank-line-separated block, excluding frontmatter, code
# fences, headings, list blocks and table blocks. Only license lines,
# related-skills routing lines and the Numbers intro are allowlisted.
ALLOWED_DUPLICATES = {
    'Real numbers for this skill, no invented statistics:',
    'license: MIT',
}
ALLOWED_DUPLICATE_PATTERNS = [
    r'^Pair \S+ with brief-first when the request is vague, think-first '
    r'before you act, and verify-first before you claim it is done\.$',
    r'^license: .+$',
]
paragraph_skills = {}
for d in skills:
    p = d / 'SKILL.md'
    if not p.exists():
        continue
    body = re.sub(r'^---\n.*?\n---\n', '', p.read_text(), flags=re.S)
    body = re.sub(r'```.*?```', '', body, flags=re.S)
    for block in re.split(r'\n\s*\n', body):
        para = ' '.join(block.split())
        if not para or para.startswith(('#', '- ', '|')) or re.match(r'\d+\. ', para):
            continue
        if para in ALLOWED_DUPLICATES:
            continue
        if any(re.match(pat, para) for pat in ALLOWED_DUPLICATE_PATTERNS):
            continue
        paragraph_skills.setdefault(para, set()).add(d.name)
for para, owners in sorted(paragraph_skills.items(), key=lambda kv: -len(kv[1])):
    if len(owners) > 10:
        sample = ', '.join(sorted(owners)[:5])
        errors.append(
            f'duplicate paragraph in {len(owners)} skills ({sample}, ...): {para[:100]}')

changelog = (root / 'CHANGELOG.md').read_text()
top = re.search(r'^## v(\d+\.\d+\.\d+)', changelog, re.M)
if not top:
    errors.append('CHANGELOG.md: no top version heading')
else:
    for rel in ['.claude-plugin/plugin.json', '.cursor-plugin/plugin.json',
                '.codex-plugin/plugin.json', 'gemini-extension.json']:
        path = root / rel
        if not path.exists():
            errors.append(f'{rel}: missing manifest')
            continue
        version = json.loads(path.read_text()).get('version')
        if version != top.group(1):
            errors.append(f'{rel}: version {version} != changelog top {top.group(1)}')

for rel in ['README.md', 'docs/index.html', 'llms.txt', 'docs/llms.txt']:
    text = (root / rel).read_text()
    if '99' not in text:
        errors.append(f'{rel}: does not say 99')
    missing = [n for n in names if n not in text]
    if missing:
        errors.append(f'{rel}: does not name {len(missing)} skills: {", ".join(missing[:5])}')

link_files = sorted(root.rglob('*.md')) + [root / 'docs/index.html', root / 'llms.txt', root / 'docs/llms.txt']
for f in link_files:
    text = f.read_text(errors='ignore')
    links = re.findall(r'\]\(([^)\s]+)\)', text) + re.findall(r'(?:href|src)="([^"]+)"', text)
    for link in links:
        if re.match(r'(https?:|mailto:|#|data:)', link):
            continue
        target = urllib.parse.unquote(link.split('#')[0].split('?')[0])
        if target and not (f.parent / target).exists():
            errors.append(f'{f.relative_to(root)}: broken relative link {link}')

print('\n'.join(errors) if errors else f'OK: {len(skills)} skills valid')
sys.exit(1 if errors else 0)

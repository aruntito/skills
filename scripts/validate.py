#!/usr/bin/env python3
import pathlib, re, json, sys
root=pathlib.Path(__file__).parent.parent
skills=sorted((root/'skills').iterdir())
errors=[]
if len(skills)!=99: errors.append(f'expected 99 skills, found {len(skills)}')
for d in skills:
    p=d/'SKILL.md'
    if not p.exists(): errors.append(f'{d.name}: missing SKILL.md'); continue
    t=p.read_text()
    m=re.match(r'---\n(.*?)\n---',t,re.S)
    if not m: errors.append(f'{d.name}: bad frontmatter'); continue
    fm=m.group(1)
    name=re.search(r'^name: (.+)$',fm,re.M)
    if not name or name.group(1).strip()!=d.name: errors.append(f'{d.name}: name mismatch')
    dm=re.search(r'^description: (".+")$',fm,re.M)
    if not dm: errors.append(f'{d.name}: description must be quoted YAML')
    else:
        desc=json.loads(dm.group(1))
        if not 100<=len(desc)<=1024: errors.append(f'{d.name}: description length {len(desc)}')
    for sec in ['## What, why, who, how','## Diagram','## Finish checklist','## Quick start']:
        if sec not in t: errors.append(f'{d.name}: missing {sec}')
    if '—' in t: errors.append(f'{d.name}: em dash found')
    if re.search(r'(api[_-]?key|secret|password)\s*[:=]\s*\S{12,}',t,re.I): errors.append(f'{d.name}: possible secret')
print('\n'.join(errors) if errors else f'OK: {len(skills)} skills valid')
sys.exit(1 if errors else 0)

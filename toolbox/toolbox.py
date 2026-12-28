#!/usr/bin/env python3
"""The toolbox: 22 outside skills and tools, one door.

    python3 toolbox.py list                    all 22, what they are for, where they are
    python3 toolbox.py find "remove silence"   the right one for a job, and the closest single guides inside all of them
    python3 toolbox.py show ghost-editor       files to read, licence, what to watch out for
    python3 toolbox.py install yt-dlp ...      fetch what is not included (or the full version of what is)
    python3 toolbox.py check                   are all files, licences and tools in place?

Tools go into the Python you run this with. Skills are fetched at a fixed, reviewed commit into toolbox/external/, which git ignores. Nothing is started.
"""
import json, math, os, re, shutil, subprocess, sys
T = os.path.dirname(os.path.abspath(__file__)); C = json.load(open(T + '/catalog.json'))['tools']; by = {t['name']: t for t in C}
here = lambda p: os.path.exists(os.path.join(T, p)); ready = lambda t: all(here(e) for e in t.get('entry', [])) if t.get('entry') else bool(shutil.which(t['try'][0]) or shutil.which(os.path.join(os.path.dirname(sys.executable), t['try'][0])))

def one(n):
    n = n.lower().strip()
    t = by.get(n) or next((t for t in C if n in (str(t['n']), t['title'].lower(), t['repo'].lower())), None)
    if not t: sys.exit(f'no "{n}" in the toolbox. Try: python3 toolbox.py list')
    return t

def find(q):
    W = [w for w in re.findall(r'[a-z0-9.\-]+', q.lower()) if len(w) > 2 and w not in 'the and from for with make made into out want need this that video videos please'.split()]; S = []
    for t in C:
        a, b = set(t['words'].split()), (t['use'] + ' ' + t['title']).lower(); s = sum(3 if w in a else 2 if any(x.startswith(w[:5]) for x in a if len(w) > 4) else 1 if w in b else 0 for w in W)
        if s: S.append((s, t))
    if re.search(r'\b(game|games)\b', q.lower()): S = [(s + 4 * ('game' in t['words'].split()), t) for s, t in S]  # "a phone game" is about the game, not the phone
    return [t for _, t in sorted(S, key=lambda x: -x[0])[:3]]

STOP = set('the and from for with make made making into out want need this that video videos please how can you our your some any not use when skill feel feels feeling too are very get does has have more better'.split())
def stem(w): return re.sub(r'(ing|ers|er|ies|es|s|ed|y)$', '', w) if len(w) > 4 else w
SAME = {'boring': 'dead alive flat', 'dull': 'dead alive flat', 'money': 'monetization', 'earn': 'monetization', 'hard': 'difficulty balance', 'easy': 'difficulty balance', 'jumping': 'platformer jump', 'juice': 'feel', 'punch': 'impact feel', 'enemies': 'enemy ai behavior', 'enemy': 'ai behavior', 'stupid': 'ai behavior', 'website': 'landing websites', 'site': 'websites', 'homepage': 'landing', 'silence': 'silence pauses', 'pauses': 'silence', 'phone': 'mobile touch', 'buttons': 'button interface'}
def guides(q, tools=(), n=5):
    """the closest single SKILL.md files: rare words count more, words in the name more still, and the tools `find` chose come first"""
    D = []
    for d, ds, fs in os.walk(T):
        ds[:] = [x for x in ds if x not in ('external', 'node_modules', 'evals')]
        if 'SKILL.md' not in fs: continue
        p = os.path.join(d, 'SKILL.md'); h = open(p, encoding='utf-8', errors='replace').read(6000); m = re.match(r'---\n(.*?)\n---', h, re.S); m = m.group(1) if m else h[:600]
        nm = (re.search(r'^name:\s*(.+)', m, re.M) or [0, os.path.basename(d)])[1].strip().strip('"'); de = re.search(r'^description:\s*(.*?)(?=\n[a-z_-]+:|\Z)', m, re.M | re.S); de = re.sub(r'[>|]-?\s*\n', ' ', de[1]) if de else ''
        de = ' '.join(de.strip().strip('"').split()); D.append((os.path.relpath(p, T), nm, de, {stem(w) for w in re.findall(r'[a-z0-9]+', re.split(r'\bNot (?:for|to)\b', de)[0].lower())}, {stem(w) for w in re.findall(r'[a-z0-9]+', nm.lower())}))
    q = q.lower(); q += ' ' + ' '.join(v for k, v in SAME.items() if re.search(rf'\b{k}\b', q)); W = {stem(w) for w in re.findall(r'[a-z0-9]+', q) if (len(w) > 2 or w in ('ai', '2d', '3d', 'ui', 'vr', 'ar')) and w not in STOP}; R = []; fav = {t['name']: 1.6 - .2 * i for i, t in enumerate(tools)}
    for p, nm, de, a, b in D:
        s = fav.get(p.split(os.sep)[0], 1) * sum((1.6 if w in b else 1 if w in a else 0) * max(0, math.log(len(D) / (1 + sum(w in x[3] or w in x[4] for x in D)))) ** 1.5 for w in W)
        if s > 1.5: R.append((s, p, nm, de))
    R.sort(key=lambda x: (-round(x[0], 3), x[1].count(os.sep), x[1])); return [r for r in R if r[0] > .45 * R[0][0]][:n]

def install(t):
    if t.get('pip'): return subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '-U', t['pip']]).returncode == 0
    d = os.path.join(T, 'external', t['name'])
    if os.path.isdir(d + '/.git') and subprocess.run(['git', '-C', d, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip() == t['commit']: print(f"{t['name']} is already there"); return True
    os.makedirs(d, exist_ok=True); g = lambda *a: subprocess.run(['git', '-c', 'core.hooksPath=/dev/null', '-C', d, *a]).returncode == 0
    return g('init', '-q') and g('fetch', '-q', '--depth', '1', 'https://github.com/' + t['repo'], t['commit']) and g('checkout', '-q', '--detach', 'FETCH_HEAD')

def main():
    a = sys.argv[1:] or ['help']; k = a[0]
    if k == 'list':
        for t in C: print(f"{t['n']:2d}  {t['name']:28s} {'ready' if ready(t) else 'install first':14s} {t['use']}")
    elif k == 'find' and a[1:]:
        r = find(' '.join(a[1:]))
        for rx, way in ((r'\b(game|games|playtest|prototype|level|boss fight|enem)', 'route E, references/games.md, examples/rain-rally/'), (r'\b(website|web ?site|landing|homepage|portfolio|web ?page|dashboard)', 'route F, references/websites.md')):
            if re.search(rx, ' '.join(a[1:]).lower()): print('ours first: ' + way + '\n')
        for t in r: print(f"{t['name']} ({'ready' if ready(t) else 'python3 toolbox.py install ' + t['name']}): {t['use']}\n   read {', '.join('toolbox/' + e for e in t.get('entry', [])[:3]) or 'toolbox/README.md'}")
        g = guides(' '.join(a[1:]), r)
        if g: print('\nclosest single guides (read only the one you need):')
        for _, p, nm, de in g: print(f"   toolbox/{p}\n      {de[:170]}")
        if not r and not g: print('nothing fits. Our own routes A, B and C in SKILL.md, or toolbox/awesome-claude-video-skills/README.md')
    elif k == 'show' and a[1:]:
        t = one(a[1]); print(f"{t['title']}  https://github.com/{t['repo']}\nfor: {t['use']}\nlicence: {t['licence']}" + (f"\ncommit: {t['commit']}" if t.get('commit') else '') + (f"\ncare: {t['care']}" if t.get('care') else ''))
        for e in t.get('entry', []): print('  ' + ('ok   ' if here(e) else 'miss ') + 'toolbox/' + e)
    elif k == 'install' and a[1:]:
        bad = 0
        for t in (C if a[1] == 'all' else [one(n) for n in a[1:]]):
            if a[1] == 'all' and t['how'] == 'included': continue
            print('getting', t['name']); ok = install(t); bad += not ok; print('  done' if ok else '  FAILED'); t.get('care') and print('  note:', t['care'])
        sys.exit(bool(bad))
    elif k == 'check':
        bad = 0
        for t in C:
            m = [e for e in t.get('entry', []) if not here(e)] if t['how'] == 'included' else []; lic = t['how'] != 'included' or here(os.path.join(t['entry'][0].split('/')[0], 'LICENSE')); bad += bool(m) or not lic
            print(f"{t['name']:28s} {'MISSING ' + ', '.join(m) if m else 'NO LICENCE FILE' if not lic else 'included' if t['how'] == 'included' else 'installed' if ready(t) else 'not installed (optional)'}")
        print('all included skills are complete' if not bad else f'{bad} to repair'); sys.exit(bool(bad))
    else: print(__doc__)

if __name__ == '__main__': main()

#!/usr/bin/env python3
"""The toolbox: 15 outside skills and tools, one door.

    python3 toolbox.py list                    all 15, what they are for, where they are
    python3 toolbox.py find "remove silence"   the right one for a job
    python3 toolbox.py show ghost-editor       files to read, licence, what to watch out for
    python3 toolbox.py install yt-dlp ...      fetch what is not included (or the full version of what is)
    python3 toolbox.py check                   are all files, licences and tools in place?

Tools go into the Python you run this with. Skills are fetched at a fixed, reviewed commit into toolbox/external/, which git ignores. Nothing is started.
"""
import json, os, re, shutil, subprocess, sys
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
    return [t for _, t in sorted(S, key=lambda x: -x[0])[:3]]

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
        for t in r: print(f"{t['name']} ({'ready' if ready(t) else 'python3 toolbox.py install ' + t['name']}): {t['use']}\n   read {', '.join('toolbox/' + e for e in t.get('entry', [])[:3]) or 'toolbox/README.md'}")
        if not r: print('nothing fits. Our own routes A, B and C in SKILL.md, or toolbox/awesome-claude-video-skills/README.md')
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

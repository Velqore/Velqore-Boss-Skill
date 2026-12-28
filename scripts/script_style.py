#!/usr/bin/env python3
"""Write and check scripts in the Boss style (references/script-style.md). The model is examples/dadi-ka-sawaal-1.

    python3 script_style.py new   <film dir> "topic" [--short]      an empty script with all beats and slots to fill («...»)
    python3 script_style.py check <film dir>                        compare a script with the style; uses timeline.json when the voice exists
    python3 script_style.py voice <film dir>                        the whole scene as turns with feelings, ready for a dialogue voice engine
"""
import json, os, re, sys
# beat: (who, share of the film where it starts, job, pattern, feeling)
BEATS = [
 ('hook', 'expert', 0.00, 'the viewer believes a false picture, then it flips', 'Yeh «FALSE PICTURE» nahi hai, yeh «PERSON» ki «HOME OBJECT» hai!', 'whispers dramatically, then excited'),
 ('witness', 'asker', 0.08, 'somebody screams what the viewer thinks', 'Haaye Ram! Meri «HOME OBJECT» mein «STRANGE THING»?!', 'shocked'),
 ('bridge', 'expert', 0.12, 'why the strange thing is true', 'Haan «NAME»! Aise hi «STRANGE THING» aapki «DAILY NEED» laate hain!', 'laughs'),
 ('trouble', 'expert', 0.20, 'the story starts here', 'Aur ek din, saare «STRANGE THINGS» «WENT WRONG»!', 'suddenly serious'),
 ('why', 'asker', 0.24, 'the question every viewer has now', 'Hain? «WENT WRONG»? Kyun?', 'worried'),
 ('cause', 'expert', 0.28, 'one strong word, then one place or person', '«ONE WORD»! «PLACE OR PERSON» «WHAT HAPPENED»!', 'intense'),
 ('stake', 'asker', 0.33, 'what it means for ME', 'Arre! Toh mera «THING I LOSE»?!', 'panicking'),
 ('way-out', 'expert', 0.36, 'who did what', '«WHO» ne «FROM WHERE» se «WHAT» «DID»!', 'confident, excited'),
 ('doubt', 'asker', 0.41, 'a short repeat with a question mark', '«KEY WORD»? Itna «BIG WORD»?', 'amazed'),
 ('number', 'expert', 0.45, 'one before and after, one comparison', '«OLD», ab «NEW»! «SMALL NUMBER» se seedha «BIG NUMBER»!', 'fast, excited'),
 ('home', 'asker', 0.57, 'back to the kitchen, two words', 'Aur «MY COST»?', 'suspicious'),
 ('answer', 'expert', 0.58, 'one surprising, checked fact', '«WHERE» mein, «SINCE WHEN» se «FACT»!', 'proud'),
 ('callback', 'asker', 0.64, 'a joke with the object from the hook', 'Toh «WHO» ko bhi «HOME OBJECT» «DO SOMETHING FUNNY»!', 'relieved, laughing'),
 ('secret-question', 'asker', 0.68, 'the promise from the start comes due', 'Par beta, «THE SECRET QUESTION»?', 'curious'),
 ('secret', 'expert', 0.73, 'name it, put in, opens, comes out', 'Meri «NAME» ne! Koi bhi «INPUT» daalo, «ONE», «TWO», «THREE», «FOUR», sab khol deti hai! Aur naya «OUTPUT» bana deti hai!', 'mischievously, then excited and fast'),
 ('wish', 'asker', 0.88, 'she wants it before you ask them to', 'Mujhe bhi chahiye!', 'thrilled'),
 ('cta', 'expert', 0.90, 'one word to write, one reason, follow', 'Toh comment karo «WORD», «WHAT THEY GET» ke liye! Aur follow karo, agla sawaal aapka!', 'excited')]
SHORT = ('doubt', 'secret-question', 'secret', 'wish'); GREET = r'\b(namaste|namaskar|hello|hi guys|hey guys|dosto|doston|welcome|aaj hum|aaj ke video|is video mein hum|in this video)\b'

def new(d, topic, short):
    os.makedirs(d, exist_ok=True); f = d + '/script.json'
    if os.path.exists(f): sys.exit(f + ' exists already; not touched')
    L, c = [], dict(expert=0, asker=0)
    for b, w, a, job, pat, feel in BEATS:
        if short and b in SHORT: continue
        c[w] += 1; L.append(dict(id=('e' if w == 'expert' else 'a') + str(c[w]), who=w, beat=b, feel=feel, job=job, say='', show=pat))
    json.dump(dict(style='boss', topic=topic, false_picture='«what the viewer believes for 1.4 seconds»', real_object='«a thing from the viewer\'s home»', callback='«that thing in one word»', tease='' if short else '«END MEIN: ...»', cta_word='«ONE WORD»', facts=[dict(claim='«...»', source='«two good sources»')], lead=.10, tail=.42, gap=.035, pause=.10, speed=1.1, cast=dict(expert='gora', asker='dadi'), lines=L), open(f, 'w'), ensure_ascii=False, indent=1); print(f, 'with', len(L), 'beats. Fill the slots, say = native script with the same number of words as show. Then: check')

def check(d):
    S = json.load(open(d + '/script.json')); L = S['lines']; T = json.load(open(d + '/timeline.json')) if os.path.exists(d + '/timeline.json') else None; bad = note = 0; W = lambda l: [w for w in l['show'].split() if w != '_']; at = {l['id']: l for l in T['L']} if T else {}; B = {l.get('beat'): l for l in L}
    def ok(c, good, fix, hard=True):
        nonlocal bad, note
        if c: print('ok     ', good)
        elif hard: bad += 1; print('FIX    ', fix)
        else: note += 1; print('look   ', fix)
    text = ' '.join(l['show'] for l in L); slots = re.findall(r'«[^»]*»', json.dumps(S, ensure_ascii=False)); ok(not slots, 'no empty slots', f'{len(slots)} slots are still empty, for example {slots[:2]}')
    first, second = L[0], L[1] if len(L) > 1 else None; ok(not re.search(GREET, first['show'].lower()), 'no greeting', 'the first line greets or announces. Start inside the false picture')
    ok(len(W(first)) <= 11 and re.search(r'\b(nahi|not|nahin)\b', first['show'].lower()), f'the hook flips in one line ({len(W(first))} words)', 'the first line should deny the picture and reveal the home object in 11 words or less: "Yeh X nahi hai, yeh Y hai!"', S.get('style') == 'boss')
    ok(second and second['who'] != first['who'] and len(W(second)) <= 7 and re.search('[?!]', second['show']), 'a second voice reacts at once', 'line two: another person, seven words or less, with a question or a scream')
    P = {}
    for l in L: P.setdefault(l['who'], []).append(l)
    ok(len(P) >= 2, f'{len(P)} voices', 'one voice only. Give the question to somebody who has something to lose')
    if len(P) >= 2:
        avg = {k: sum(len(W(l)) for l in v) / len(v) for k, v in P.items()}; q = min(avg, key=avg.get); Q = P[q]; ask = sum('?' in l['show'] for l in Q); ok(avg[q] <= 6, f'{q} asks in short lines ({avg[q]:.1f} words)', f'{q} talks too long ({avg[q]:.1f} words a line, aim for 4 to 5)'); ok(ask >= len(Q) / 2, f'{ask} of {len(Q)} lines of {q} are questions', f'only {ask} of {len(Q)} lines of {q} are questions; each one should open the next answer')
        run = m = 1
        for a, b in zip(L, L[1:]): run = run + 1 if a['who'] == b['who'] else 1; m = max(m, run)
        ok(m <= 2, 'the voices take turns', f'one person speaks {m} lines in a row')
    long = [l for l in L if len(W(l)) > 18 and l.get('beat') != 'secret']; ok(not long, 'no speeches', f"over 18 words: {', '.join(l['id'] for l in long)}. Let the other one interrupt")
    ok('trouble' in B or any(re.search(r'aur ek din|lekin|phir|but then|suddenly', l['show'].lower()) for l in L[1:6]), 'trouble starts early', 'nothing goes wrong in the first six lines', False); n = len(re.findall(r'\d[\d,.]*', text)); ok(n <= 4, f'{n} numbers on screen', f'{n} numbers: keep one comparison and one price', False)
    cb = str(S.get('callback', '')).lower(); ok(cb and sum(cb in l['show'].lower() for l in L) >= 2 and any(cb in l['show'].lower() for l in L[len(L) // 2:]), f'"{cb}" from the hook comes back in the second half', 'bring the object from the hook back as a joke in the second half ("callback" in script.json)'); feel = [l.get('feel') for l in L]; ok(all(feel) and all(a != b for a, b in zip(feel, feel[1:])), 'a new feeling on every line', 'give every line its own "feel", different from the line before')
    if B.get('secret'): ok(S.get('tease'), 'the secret is promised early', 'there is a secret at the end but no "tease" on screen near the start'); ok('wish' in B, 'somebody wants it before you ask', 'add a line in which the asker wants it too')
    last = L[-1]['show']; w = S.get('cta_word', ''); ok(re.search(r'comment|follow|subscribe', last.lower()) and len(last.split()) <= 15 and (not w or w in last), 'one clear request at the end', 'last line: one word to comment, what they get, follow. 15 words or less'); ok(S.get('facts') or os.path.exists(d + '/POST.md'), 'sources are written down', 'write claims and sources into "facts" or POST.md', False)
    for l in L:
        if l.get('say') and len(l['say'].split()) != len(l['show'].split()): bad += 1; print('FIX    ', f"{l['id']}: {len(l['say'].split())} spoken words, {len(l['show'].split())} caption words")
    if T:
        D = T['dur']; ws = sum(len(l['words']) for l in T['L']) / D; g = [b['s'] - a['s'] - a['dur'] for a, b in zip(T['L'], T['L'][1:])]; ok(3.0 <= ws <= 4.0, f'{ws:.1f} words a second', f'{ws:.1f} words a second, aim for 3.1 to 3.8'); ok(max(g) <= .5, f'longest gap between lines {max(g):.2f} s', f'a gap of {max(g):.2f} s between lines', False); ok(T['L'][1]['s'] <= 3.6, f"second voice at {T['L'][1]['s']:.1f} s", f"the second voice comes at {T['L'][1]['s']:.1f} s, aim for 3")
        t = next((at[l['id']]['s'] for l in L if l.get('beat') == 'trouble'), None); t is not None and ok(t <= .25 * D, f'trouble at {t:.1f} s', f'trouble at {t:.1f} s, aim for the first quarter'); ok(D <= 45, f'{D:.0f} s long', f'{D:.0f} s: over 45', False)
        tq = [at[l['id']]['s'] for l in L if '?' in l['show']]; gaps = [b - a for a, b in zip(tq, tq[1:])]; gaps and ok(sum(gaps) / len(gaps) <= 5.5, f'a new question every {sum(gaps) / len(gaps):.1f} s', f'a new question only every {sum(gaps) / len(gaps):.1f} s', False)
    print(f'{bad} to fix, {note} to look at' if bad or note else 'in style'); sys.exit(bool(bad))

def voice(d):
    S = json.load(open(d + '/script.json')); turn = lambda l: dict(speakerName=l['who'], text=f"[{l['feel']}] {l['say'] or l['show']}"); R = [turn(l) for l in S['lines']]; print(json.dumps(R, ensure_ascii=False, indent=1)); print(f"{sum(len(r['text']) for r in R)} characters, {len({r['speakerName'] for r in R})} voices. Ask for the price before you generate.", file=sys.stderr)

a = sys.argv[1:]
if len(a) >= 3 and a[0] == 'new': new(a[1], a[2], '--short' in a)
elif len(a) == 2 and a[0] == 'check': check(a[1])
elif len(a) == 2 and a[0] == 'voice': voice(a[1])
else: sys.exit(__doc__)

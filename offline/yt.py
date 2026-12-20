"""YouTube-Material: Untertitel (SRT), Kapitelmarken, Beschreibung.
python3 yt.py outdir"""
import os
import sys

import quer as Q


def ts(x, srt=True):
    h, r = divmod(max(0.0, x), 3600)
    m, s = divmod(r, 60)
    if srt:
        return f'{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}'
    return f'{int(m)}:{int(s):02d}' if h < 1 else f'{int(h)}:{int(m):02d}:{int(s):02d}'


SUBS = {'neunzehnhundertneunzig': '1990'}


def split(ws):
    """Satz (Liste von (w,s,e)) in Stücke mit höchstens ~84 Zeichen teilen, bevorzugt an Kommas."""
    txt = ' '.join(w for w, _, _ in ws)
    if len(txt) <= 84 or len(ws) < 4: return [ws]
    n = len(ws); best = None
    for k in range(2, n - 1):
        left = len(' '.join(w for w, _, _ in ws[:k]))
        sc = abs(left - len(txt) / 2) - (25 if ws[k - 1][0][-1:] in ',;:' else 0)
        if best is None or sc < best[0]: best = (sc, k)
    k = best[1]
    return split(ws[:k]) + split(ws[k:])


def cues():
    out = []
    for i in range(len(Q.STORY)):
        off = Q.START[i] + Q.VOFF[i]
        sent = []
        for wse in Q.VOICE[i]:
            sent.append(wse)
            if wse[0][-1:] in '.?!':
                for p in split(sent): out.append([off + p[0][1], off + p[-1][2], ' '.join(w for w, _, _ in p)])
                sent = []
        if sent:
            for p in split(sent): out.append([off + p[0][1], off + p[-1][2], ' '.join(w for w, _, _ in p)])
    for c in out:
        for k, v in SUBS.items(): c[2] = c[2].replace(k, v)
    for k in range(len(out) - 1):  # Lücken bis 0,6 s überbrücken
        if out[k + 1][0] - out[k][1] < 0.6: out[k][1] = out[k + 1][0] - 0.02
    return out


def wrap2(s, n=42):
    if len(s) <= n: return s
    best = min((abs(i - len(s) / 2), i) for i, ch in enumerate(s) if ch == ' ')[1]
    return s[:best] + '\n' + s[best + 1:]


def main(outdir):
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, 'OFFLINE.de.srt'), 'w') as f:
        for k, (a, b, txt) in enumerate(cues(), 1):
            f.write(f'{k}\n{ts(a)} --> {ts(b)}\n{wrap2(txt)}\n\n')
    chaps = ['0:00 Intro']
    for i, sc in enumerate(Q.STORY):
        if sc['kind'] == 'chapter':
            chaps.append(f'{ts(Q.START[i], False)} Kapitel {sc["num"]}: {sc["title"]}')
    desc = f"""Was passiert, wenn das Internet für immer ausfällt? Ein Gedankenexperiment in sieben Kapiteln: von der ersten Nacht über die ersten Wochen und Monate bis fünf Jahre danach. Was bricht zusammen, was funktioniert weiter, wer verliert, wer wird plötzlich gebraucht?

Wichtig: Das ist ein fiktives Szenario, keine Prognose. Alle Zahlen und Diagramme im Video sind beispielhaft (fiktiv) und dienen nur der Veranschaulichung.

Kapitel:
{chr(10).join(chaps)}

Und du? Wie lange würdest du ohne Netz zurechtkommen? Schreib es in die Kommentare.

#Gedankenexperiment #Internet #Szenario #Blackout #Offline
"""
    with open(os.path.join(outdir, 'YouTube_Beschreibung.txt'), 'w') as f:
        f.write('TITEL\nOFFLINE – Was passiert, wenn das Internet für immer ausfällt?\n\n'
                'ALTERNATIVE TITEL\nOhne Internet: Die ersten 5 Jahre (Gedankenexperiment)\n'
                'Das Internet fällt für immer aus – was dann?\n\n'
                'BESCHREIBUNG\n' + desc + '\nTAGS\nInternet, Internetausfall, Gedankenexperiment, Szenario, offline, '
                'Blackout, Zukunft, Gesellschaft, Erklärvideo, Was wäre wenn\n')
    print('\n'.join(chaps))


if __name__ == '__main__':
    main(sys.argv[1])

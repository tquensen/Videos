"""Tonspur für das Querformat: Stimme + Klangfläche je Kapitel (unter der Stimme abgesenkt) + Übergangsgeräusche.

    python3 qaudio.py mix.wav            # komplette Tonspur (44,1 kHz, Stereo, 32-bit float)
"""
import sys, os, subprocess
import numpy as np
import quer

SR = 44100
STEMS = {}
HERE = quer.HERE
LOOP = 32.0                                   # Länge eines Klangflächen-Loops (s)

# Grundton-Akkorde je Kapitel (Hz) + Charakter
NOTE = lambda n: 440.0 * 2 ** ((n - 69) / 12)
CHAP = {
    0: dict(chord=[45, 52, 57, 60, 64], bright=0.35, pulse=0, noise=0.05),     # A-Moll, offen
    1: dict(chord=[38, 45, 50, 53, 57], bright=0.30, pulse=1, noise=0.04),     # D-Moll, Puls (Anspannung)
    2: dict(chord=[40, 47, 52, 55, 58], bright=0.30, pulse=1, noise=0.06),     # E-Moll + b5 (Unruhe)
    3: dict(chord=[36, 43, 48, 51, 55], bright=0.25, pulse=2, noise=0.05),     # C-Moll, Uhr-Ticken (Verwaltung)
    4: dict(chord=[33, 40, 45, 48, 52], bright=0.20, pulse=1, noise=0.07),     # tiefes A-Moll (schwer)
    5: dict(chord=[41, 48, 53, 57, 60], bright=0.45, pulse=0, noise=0.03),     # F-Dur (neue Normalität)
    6: dict(chord=[43, 50, 55, 57, 62], bright=0.40, pulse=0, noise=0.03),     # G sus2 (nachdenklich)
    7: dict(chord=[36, 43, 48, 52, 55, 59], bright=0.55, pulse=0, noise=0.02),  # C maj7 (hoffnungsvoll)
}


def q(f):  # Frequenz so runden, dass der Loop nahtlos ist
    return round(f * LOOP) / LOOP


def bed(ch):
    cfg = CHAP[ch]
    n = int(SR * LOOP)
    t = np.arange(n) / SR
    out = np.zeros((n, 2))
    rng = np.random.default_rng(ch + 1)
    for k, m in enumerate(cfg['chord']):
        f0 = NOTE(m)
        lfo = 0.55 + 0.45 * np.sin(2 * np.pi * t / LOOP * (k % 3 + 1) + rng.uniform(0, 6))
        for side, det in ((0, -0.12), (1, 0.12)):
            sig = np.zeros(n)
            for h in range(1, 7):
                amp = (1 / h ** 1.6) * (cfg['bright'] if h > 2 else 1.0)
                sig += amp * np.sin(2 * np.pi * q(f0 * h + det * h) * t + rng.uniform(0, 6))
            out[:, side] += sig * lfo * (0.9 if k == 0 else 0.55)
    # leises gefiltertes Rauschen (Luft)
    for side in (0, 1):
        w = rng.standard_normal(n)
        F = np.fft.rfft(w); fr = np.fft.rfftfreq(n, 1 / SR)
        F *= 1 / (1 + (fr / 900) ** 2); F[fr < 60] = 0
        nz = np.fft.irfft(F, n); nz /= np.abs(nz).max()
        out[:, side] += cfg['noise'] * 6 * nz * (0.6 + 0.4 * np.sin(2 * np.pi * t / LOOP * 2 + side))
    if cfg['pulse'] == 1:      # Herzschlag-artiger Puls, 64 bpm
        beat = 60 / 64
        ph = (t % beat)
        env = np.exp(-ph * 18) + 0.6 * np.exp(-np.clip(ph - 0.22, 0, None) * 18) * (ph > 0.22)
        out += (0.5 * env * np.sin(2 * np.pi * 52 * t))[:, None]
    elif cfg['pulse'] == 2:    # Uhr-Ticken
        ph = t % 1.0
        tick = np.exp(-ph * 220) * np.sin(2 * np.pi * 2400 * t) * 0.12
        out[:, 0] += tick; out[:, 1] += tick * 0.7
    out /= np.abs(out).max()
    return out


def whoosh(dur=1.2, up=True, seed=0):
    n = int(SR * dur); t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    w = rng.standard_normal(n)
    # Bandpass-Sweep per Kurzzeit-Filterung in Blöcken
    out = np.zeros(n); blk = 1024
    for s in range(0, n, blk):
        seg = w[s:s + blk]
        F = np.fft.rfft(seg, blk); fr = np.fft.rfftfreq(blk, 1 / SR)
        p = s / n
        fc = 300 + (2500 if up else 1200) * (p if up else 1 - p)
        F *= np.exp(-((fr - fc) / (fc * 0.6)) ** 2)
        out[s:s + blk] = np.fft.irfft(F, blk)[:len(seg)]
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    out = out * env
    return out / (np.abs(out).max() + 1e-9)


def boom(dur=2.5):
    t = np.arange(int(SR * dur)) / SR
    f = 60 * np.exp(-t * 0.8) + 28
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 1.8)


def load_mp3(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)


def build():
    N = int(SR * (quer.TOTAL + 1))
    voice = np.zeros((N, 2))
    for i in range(len(quer.STORY)):
        v = load_mp3(os.path.join(HERE, 'voice', f'v_{i:03d}.mp3'))
        s = int(SR * (quer.START[i] + quer.VOFF[i]))
        voice[s:s + len(v)] += v[:max(0, N - s)]
    # Klangflächen: Kapitel-Bereiche mit 3-s-Überblendung
    music = np.zeros((N, 2))
    bounds = [0.0] + quer.CH_START + [quer.TOTAL + 1]
    for ch in range(len(bounds) - 1):
        lp = bed(ch)
        a, b = bounds[ch] - 1.5, bounds[ch + 1] + 1.5
        sa, sb = max(0, int(SR * a)), min(N, int(SR * b))
        idx = np.arange(sa, sb)
        seg = lp[idx % len(lp)]
        g = np.clip((idx / SR - a) / 3.0, 0, 1) * np.clip((b - idx / SR) / 3.0, 0, 1)
        music[sa:sb] += seg * g[:, None]
    # Ducking: Musik unter der Stimme leiser
    lvl = np.abs(voice).max(axis=1)
    win = int(SR * 0.05)
    env = np.convolve(lvl, np.ones(win) / win, mode='same')
    env = np.clip(env / (np.percentile(env[env > 0.001], 70) + 1e-9), 0, 1)
    # langsame Freigabe
    rel = np.exp(-1 / (SR * 0.5))
    sm = np.empty_like(env); acc = 0.0
    step = 64
    for s in range(0, N, step):
        x = env[s:s + step].max()
        acc = x if x > acc else acc * rel ** step
        sm[s:s + step] = acc
    duck = 1 - 0.6 * sm
    music *= (0.22 * duck)[:, None]
    # Geräusche
    sfx = np.zeros((N, 2))
    for i, sc in enumerate(quer.STORY):
        if i == 0: continue
        T = quer.START[i]
        if sc['kind'] == 'chapter':
            w = whoosh(1.4, True, i) * 0.08; s = int(SR * (T - 1.0))
            sfx[s:s + len(w), 0] += w; sfx[s:s + len(w), 1] += w
            bm = boom() * 0.22; s = int(SR * T)
            sfx[s:s + len(bm)] += bm[:, None]
        else:
            w = whoosh(0.8, i % 2 == 0, i) * 0.025; s = int(SR * (T - 0.45))
            sfx[s:s + len(w), 0] += w * (0.8 if i % 2 else 1.0); sfx[s:s + len(w), 1] += w * (1.0 if i % 2 else 0.8)
    for i, word in ((0, 'weg'), (23, 'ende')):
        bm = boom(3.0) * 0.25; s = int(SR * (quer.START[i] + quer.CUES[i](word)))
        sfx[s:s + len(bm)] += bm[:, None]
    # Ereignis-Geräusche (ElevenLabs-Bibliothek in sfx/, Liste in sfxlist.py), leicht unter der Stimme abgesenkt
    import sfxlist
    lib = {}
    ev = np.zeros((N, 2))
    for k, e in enumerate(sfxlist.EV):
        i, word, off, name = e
        if name not in lib:
            x = load_mp3(os.path.join(HERE, 'sfx', name + '.mp3'))
            x /= np.abs(x).max() + 1e-9
            fo = min(len(x), int(SR * 0.08))
            x[-fo:] *= np.linspace(1, 0, fo)[:, None]
            lib[name] = x
        x = lib[name] * sfxlist.G.get(name, sfxlist.DEF)
        pan = 0.15 * ((k * 7) % 5 - 2) / 2
        s = max(0, int(SR * (quer.START[i] + quer.CUES[i](word) + off)))
        n = min(len(x), N - s)
        ev[s:s + n, 0] += x[:n, 0] * (1 - pan); ev[s:s + n, 1] += x[:n, 1] * (1 + pan)
    ev *= (1 - 0.6 * sm)[:, None]
    STEMS.update(voice=voice, music=music, sfx=sfx, ev=ev)
    mix = voice * 1.0 + music + sfx + ev
    mix *= 0.89 / np.abs(mix).max()
    return mix.astype(np.float32)


if __name__ == '__main__':
    out = sys.argv[1]
    m = build()
    import wave
    pcm = (np.clip(m, -1, 1) * 32767).astype(np.int16)
    with wave.open(out, 'wb') as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(pcm.tobytes())
    print('ok', out, round(len(m) / SR, 1), 's')

import numpy as np, wave
sr = 44100; L = 60.0; n = int(sr * L)
t = np.arange(n, dtype=np.float64) / sr
def s(f, ph=0): return np.sin(2 * np.pi * f * t + ph)
lfo1 = 0.5 + 0.5 * np.sin(2 * np.pi * t / 20)
lfo2 = 0.5 + 0.5 * np.sin(2 * np.pi * t / 12 + 1)
lfo3 = 0.5 + 0.5 * np.sin(2 * np.pi * t / 30 + 2)
left = 0.30 * s(55) + 0.18 * s(82.5) * lfo1 + 0.12 * s(110, 0.3) * lfo2 + 0.06 * s(165) * lfo3 + 0.04 * s(220.5) * lfo1 * lfo2
right = 0.30 * s(55, 0.2) + 0.18 * s(82.5, 1) * lfo2 + 0.12 * s(110.5) * lfo1 + 0.06 * s(165, 0.5) * lfo3 + 0.04 * s(220) * lfo2
rng = np.random.default_rng(1)
for ch in (0, 1):
    w = rng.standard_normal(n)
    F = np.fft.rfft(w); fr = np.fft.rfftfreq(n, 1 / sr)
    F *= 1 / (1 + (fr / 300) ** 2)
    noise = np.fft.irfft(F, n); noise /= np.abs(noise).max()
    if ch == 0: left += 0.10 * noise * (0.4 + 0.6 * lfo3)
    else: right += 0.10 * noise * (0.4 + 0.6 * lfo1)
st = np.stack([left, right], 1)
st = st / np.abs(st).max() * 0.22
with wave.open('loop.wav', 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(sr)
    f.writeframes((st * 32767).astype(np.int16).tobytes())

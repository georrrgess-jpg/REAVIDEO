"""Soundtrack: the song section the reference uses (65.643 s in) plus quiet synthesized transition SFX."""
import os as _os, sys as _sys
_sys.path.insert(0, _os.getcwd())   # run from an edit folder: its config.py wins, engine modules come from edit/
import subprocess, math
import numpy as np, soundfile as sf, scipy.signal as sg
from config import *

SR = 48000
N = int(round(DUR * SR))
raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.4f' % SONG_OFFSET, '-i', SONG, '-t', '%.4f' % (DUR + 0.2),
                      '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], stdout=subprocess.PIPE).stdout
music = np.frombuffer(raw, np.float32).reshape(-1, 2)[:N].astype(np.float64)
music *= 0.84 / np.abs(music).max()
fx = np.zeros((N, 2))
rng = np.random.default_rng(4)


def put(sig, t, pan=0.0, gain=1.0):
    i = int(round(t * SR))
    if i < 0: sig = sig[-i:]; i = 0
    n = min(len(sig), N - i)
    if n <= 0: return
    if sig.ndim == 1:
        l = math.cos((pan + 1) * math.pi / 4); r = math.sin((pan + 1) * math.pi / 4)
        fx[i:i + n, 0] += sig[:n] * l * gain; fx[i:i + n, 1] += sig[:n] * r * gain
    else:
        fx[i:i + n] += sig[:n] * gain


def whoosh(dur, f0, f1, q=1.2, peak=0.55, sweep_pan=True):
    """Noise through a swept band-pass with a swell envelope; returns stereo."""
    n = int(dur * SR); x = rng.standard_normal(n)
    u = np.linspace(0, 1, n); fc = f0 * (f1 / f0) ** u
    lo = hp = bp = 0.0; y = np.empty(n); damp = 1 / q
    fcoef = 2 * np.sin(np.pi * np.minimum(fc, SR / 6.5) / SR)
    for i in range(n):                                   # state-variable filter
        lo += fcoef[i] * bp; hp = x[i] - lo - damp * bp; bp += fcoef[i] * hp; y[i] = bp
    env = np.where(u < peak, (u / peak) ** 2.2, ((1 - u) / (1 - peak)) ** 1.6)
    y *= env; y /= np.abs(y).max() + 1e-9
    pan = (u * 2 - 1) * 0.7 if sweep_pan else np.zeros(n)
    return np.stack([y * np.cos((pan + 1) * np.pi / 4), y * np.sin((pan + 1) * np.pi / 4)], 1)


def boom(dur=0.9, f0=95, f1=36):
    n = int(dur * SR); u = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-u * 9); ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.sin(ph) * np.exp(-u * 4.2)
    nz = sg.lfilter(*sg.butter(2, 500 / (SR / 2)), rng.standard_normal(n)) * np.exp(-u * 30) * 0.8
    y = y + nz; return y / np.abs(y).max()


def shutter():
    n = int(0.16 * SR); y = np.zeros(n)
    for t0, d, g in [(0.0, 0.006, 1.0), (0.052, 0.005, 0.7), (0.075, 0.012, 0.35)]:
        i = int(t0 * SR); m = int(d * SR)
        y[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / (m / 3)) * g
    y = sg.lfilter(*sg.butter(2, [1500 / (SR / 2), 9000 / (SR / 2)], 'band'), y)
    return y / np.abs(y).max()


def splat(dur=0.22):
    n = int(dur * SR); u = np.arange(n) / SR
    y = sg.lfilter(*sg.butter(2, 1100 / (SR / 2)), rng.standard_normal(n)) * np.exp(-u * 26)
    for _ in range(14):
        i = rng.integers(0, n - 300); y[i:i + 200] += rng.standard_normal(200) * np.exp(-np.arange(200) / 40) * rng.uniform(0.05, 0.25)
    return y / np.abs(y).max()


def bubbles(dur=0.7, count=34):
    n = int(dur * SR); y = np.zeros(n)
    for _ in range(count):
        d = rng.uniform(0.025, 0.07); m = int(d * SR); i = rng.integers(0, n - m)
        f0 = rng.uniform(280, 800); u = np.arange(m) / m
        y[i:i + m] += np.sin(2 * np.pi * np.cumsum(f0 * (1 + 0.9 * u)) / SR) * np.sin(np.pi * u) ** 2 * rng.uniform(0.3, 1.0)
    low = sg.lfilter(*sg.butter(2, 420 / (SR / 2)), rng.standard_normal(n)) * np.sin(np.pi * np.linspace(0, 1, n)) ** 1.5
    y = y + 1.6 * low; return y / np.abs(y).max()


def shimmer(dur=0.7):
    n = int(dur * SR); u = np.arange(n) / SR; y = np.zeros(n)
    for _ in range(16):
        t0 = rng.uniform(0, dur * 0.8); f = rng.uniform(3200, 8200)
        y += np.where(u > t0, np.sin(2 * np.pi * f * (u - t0)) * np.exp(-(u - t0) * 14), 0) * rng.uniform(0.3, 1)
    y *= np.linspace(0.2, 1, n); return y / np.abs(y).max()


def glass(dur=0.9):
    """Glass crash: bright noise burst plus scattered high tinkles."""
    n = int(dur * SR); u = np.arange(n) / SR
    y = sg.lfilter(*sg.butter(2, 2500 / (SR / 2), 'high'), rng.standard_normal(n)) * np.exp(-u * 9)
    for _ in range(26):
        t0 = rng.uniform(0.02, dur * 0.8); f = rng.uniform(3000, 9000); m = u >= t0
        y[m] += np.sin(2 * np.pi * f * (u[m] - t0)) * np.exp(-(u[m] - t0) * rng.uniform(25, 60)) * rng.uniform(0.2, 0.7)
    return y / np.abs(y).max()


def crinkle(dur=0.7):
    """Plastic sheet: band-passed noise gated by sparse crackles."""
    n = int(dur * SR)
    y = sg.lfilter(*sg.butter(2, [900 / (SR / 2), 6500 / (SR / 2)], 'band'), rng.standard_normal(n))
    gate = np.zeros(n)
    for _ in range(90):
        i = rng.integers(0, n - 400); gate[i:i + 400] += np.exp(-np.arange(400) / rng.uniform(30, 120)) * rng.uniform(0.3, 1)
    y = y * (0.15 + gate) * np.sin(np.pi * np.linspace(0, 1, n)) ** 0.7
    return y / np.abs(y).max()


def shing(dur=0.9):
    """Knife draw: rising metallic scrape into a ringing tail."""
    n = int(dur * SR); u = np.arange(n) / SR
    scrape = sg.lfilter(*sg.butter(2, [2500 / (SR / 2), 9000 / (SR / 2)], 'band'), rng.standard_normal(n)) * np.exp(-((u - 0.10) / 0.07) ** 2)
    ring = sum(np.sin(2 * np.pi * f * u + p) * a for f, a, p in ((2430, 1.0, 0), (3710, 0.6, 1), (5890, 0.4, 2), (8120, 0.25, 3)))
    ring = ring * np.where(u < 0.12, (u / 0.12) ** 2, np.exp(-(u - 0.12) * 5.5))
    y = 0.8 * scrape + 0.35 * ring
    return y / np.abs(y).max()


def zap(dur=0.35):
    """Electric crackle: dense clicks through a resonant band, fast decay."""
    n = int(dur * SR); u = np.arange(n) / SR; y = np.zeros(n)
    for _ in range(int(dur * 260)):
        i = rng.integers(0, n - 200); y[i:i + 200] += rng.standard_normal(200) * np.exp(-np.arange(200) / rng.uniform(8, 40)) * rng.uniform(0.2, 1)
    y = sg.lfilter(*sg.butter(2, [1200 / (SR / 2), 9500 / (SR / 2)], 'band'), y) * np.exp(-u * 5)
    y += 0.25 * np.sign(np.sin(2 * np.pi * 120 * u)) * np.exp(-u * 9)          # mains hum bite
    return y / np.abs(y).max()


def thunder(dur=1.2):
    """Lightning strike: sharp crack then low rumble."""
    n = int(dur * SR); u = np.arange(n) / SR
    crack = sg.lfilter(*sg.butter(2, 1500 / (SR / 2), 'high'), rng.standard_normal(n)) * np.exp(-u * 30)
    rumble = sg.lfilter(*sg.butter(2, 180 / (SR / 2)), rng.standard_normal(n)) * np.exp(-u * 2.8) * 6
    y = crack + rumble; return y / np.abs(y).max()


def buzz(dur=0.45):
    """Speed Force vibration: noise amplitude-modulated at ~55 Hz with a pitch wobble."""
    n = int(dur * SR); u = np.arange(n) / SR
    y = sg.lfilter(*sg.butter(2, [300 / (SR / 2), 4000 / (SR / 2)], 'band'), rng.standard_normal(n))
    y *= (0.5 + 0.5 * np.sin(2 * np.pi * 55 * u)) * np.sin(np.pi * u / dur) ** 0.8
    y += 0.4 * np.sin(2 * np.pi * np.cumsum(90 + 40 * np.sin(2 * np.pi * 7 * u)) / SR) * np.sin(np.pi * u / dur)
    return y / np.abs(y).max()


def tick(dur=0.08, f0=2400):
    """Soft glassy tick for text entrances."""
    n = int(dur * SR); u = np.arange(n) / SR
    y = np.sin(2 * np.pi * f0 * u) * np.exp(-u * 60) + 0.5 * np.sin(2 * np.pi * f0 * 1.5 * u) * np.exp(-u * 80)
    return y / np.abs(y).max()


def heartbeat():
    """Two low thumps (lub-dub)."""
    out = np.zeros(int(0.5 * SR))
    for t0, g in ((0.0, 1.0), (0.17, 0.7)):
        b = boom(0.25, 70, 38) * g; i = int(t0 * SR); out[i:i + len(b)] += b[:len(out) - i]
    return out / np.abs(out).max()


def squeak(dur=0.35):
    """Rubber plunger squeak: a wobbling resonant glide."""
    n = int(dur * SR); u = np.arange(n) / SR
    f = 900 + 500 * u / dur + 60 * np.sin(2 * np.pi * 23 * u)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * np.sin(2 * np.pi * 31 * u)) * np.sin(np.pi * u / dur)
    y = sg.lfilter(*sg.butter(2, [600 / (SR / 2), 3500 / (SR / 2)], 'band'), y)
    return y / np.abs(y).max()


def downer(dur=0.9):
    """Woozy pitch-down whoosh (sedation)."""
    n = int(dur * SR); u = np.arange(n) / SR
    f = 420 * np.exp(-u * 2.2) + 50
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * u / dur) ** 0.7
    y += 0.5 * sg.lfilter(*sg.butter(2, 700 / (SR / 2)), rng.standard_normal(n)) * np.sin(np.pi * u / dur)
    return y / np.abs(y).max()


def chime(dur=1.4, f0=880):
    """Clock chime: inharmonic bell partials with long decay."""
    n = int(dur * SR); u = np.arange(n) / SR
    y = sum(a * np.sin(2 * np.pi * f0 * r * u) * np.exp(-u * d) for r, a, d in ((1.0, 1.0, 2.5), (2.0, 0.5, 3.5), (2.76, 0.35, 5), (5.4, 0.2, 8)))
    return y / np.abs(y).max()


def wind(dur=0.7):
    """Soft rolling wind: low-passed noise with a slow swell."""
    n = int(dur * SR); u = np.linspace(0, 1, n)
    y = sg.lfilter(*sg.butter(2, 900 / (SR / 2)), rng.standard_normal(n)) * np.sin(np.pi * u) ** 1.2
    return y / np.abs(y).max()


def rewind_whine(dur=0.6):
    """Tape rewind: a rising, wobbling squeal with motor hiss."""
    n = int(dur * SR); u = np.arange(n) / SR
    f = 180 * (14 ** (u / dur)) * (1 + 0.03 * np.sin(2 * np.pi * 9 * u))
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.6 + 0.4 * sg.lfilter(*sg.butter(2, [2000 / (SR / 2), 8000 / (SR / 2)], 'band'), rng.standard_normal(n))
    y *= np.sin(np.pi * u / dur) ** 0.5
    return y / np.abs(y).max()


def pluck(f0=220, dur=0.5):
    """Taut string twang: decaying harmonics with a slight pitch drop."""
    n = int(dur * SR); u = np.arange(n) / SR; f = f0 * (1 + 0.02 * np.exp(-u * 30))
    y = sum(np.sin(2 * np.pi * np.cumsum(f * h) / SR) * np.exp(-u * (6 + 3 * h)) / h for h in (1, 2, 3, 5))
    return y / np.abs(y).max()


def zipper(dur=0.25):
    """Zip-lock seal: a fast run of clicks rising in rate."""
    n = int(dur * SR); y = np.zeros(n); k = 0.0
    while k < dur:
        i = int(k * SR); m = min(120, n - i); y[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / 20); k += 0.012 * (1 - 0.6 * k / dur)
    y = sg.lfilter(*sg.butter(2, [1500 / (SR / 2), 8000 / (SR / 2)], 'band'), y)
    return y / np.abs(y).max()


def rip(dur=0.3):
    """Tape tearing: band-passed noise chopped by a fast, ragged amplitude grain."""
    n = int(dur * SR); u = np.arange(n) / SR
    y = sg.lfilter(*sg.butter(2, [700 / (SR / 2), 7000 / (SR / 2)], 'band'), rng.standard_normal(n))
    grain = 0.35 + 0.65 * (np.sin(2 * np.pi * 52 * u + 3 * np.sin(2 * np.pi * 7 * u)) > 0.2)
    y *= grain * np.minimum(1, u / 0.008) * np.exp(-u * 3.5)
    return y / np.abs(y).max()


def hiss(dur=0.2):
    """Aerosol spray: high hiss with a soft start and stop."""
    n = int(dur * SR); u = np.linspace(0, 1, n)
    y = sg.lfilter(*sg.butter(3, 3500 / (SR / 2), 'high'), rng.standard_normal(n)) * np.minimum(1, np.minimum(u / 0.12, (1 - u) / 0.2))
    return y / np.abs(y).max()


def clank(dur=0.5):
    """Small steel part snapping shut: inharmonic partials over a click."""
    n = int(dur * SR); u = np.arange(n) / SR
    y = sum(np.sin(2 * np.pi * f0 * u) * np.exp(-u * d) * g for f0, d, g in ((1210, 14, 1.0), (2630, 20, 0.7), (3970, 26, 0.5), (5480, 34, 0.35)))
    y[:int(0.004 * SR)] += rng.standard_normal(int(0.004 * SR)) * 1.5
    return y / np.abs(y).max()


def pop_burst(dur=0.25):
    """Bulb pop: a sharp broadband crack with a short low thump."""
    n = int(dur * SR); u = np.arange(n) / SR
    y = sg.lfilter(*sg.butter(2, 1200 / (SR / 2), 'high'), rng.standard_normal(n)) * np.exp(-u * 45)
    y += np.sin(2 * np.pi * 70 * u) * np.exp(-u * 25) * 0.8
    return y / np.abs(y).max()


def crackle(dur=0.6):
    """Vinyl surface noise: sparse clicks over a soft hiss."""
    n = int(dur * SR); y = sg.lfilter(*sg.butter(2, 4000 / (SR / 2), 'high'), rng.standard_normal(n)) * 0.08
    for i in rng.integers(0, n - 200, int(dur * 40)): y[i:i + 60] += rng.standard_normal(60) * np.exp(-np.arange(60) / 10) * rng.uniform(0.3, 1)
    return y / np.abs(y).max()


def sawwhine(dur=0.6):
    """Bone saw: a screaming harmonic whine with grinding noise, rising into the cut."""
    n = int(dur * SR); u = np.arange(n) / SR; f0 = 1700 + 900 * (u / dur)
    ph = 2 * np.pi * np.cumsum(f0) / SR
    y = sum(np.sin(ph * h) / h for h in (1, 2, 3, 5)) * (0.6 + 0.4 * np.sin(2 * np.pi * 37 * u))
    y += sg.lfilter(*sg.butter(2, [2000 / (SR / 2), 9000 / (SR / 2)], 'band'), rng.standard_normal(n)) * 0.8
    y *= np.minimum(1, u / 0.05) * np.minimum(1, (dur - u) / 0.04)
    return y / np.abs(y).max()


def beep(f0=1000, dur=0.08):
    """Heart-monitor beep."""
    n = int(dur * SR); u = np.arange(n) / SR
    y = np.sin(2 * np.pi * f0 * u) * np.minimum(1, np.minimum(u / 0.004, (dur - u) / 0.01))
    return y


def motor(dur=0.3):
    """Power-window motor: a buzzy low hum gliding up."""
    n = int(dur * SR); u = np.arange(n) / SR; f0 = 95 + 30 * u / dur
    ph = np.cumsum(f0) / SR; y = 2 * (ph % 1.0) - 1
    y = sg.lfilter(*sg.butter(2, 1400 / (SR / 2)), y) * np.minimum(1, np.minimum(u / 0.03, (dur - u) / 0.05))
    return y / np.abs(y).max()


def rainpatter(dur=0.4):
    """Rain on glass: dense soft ticks."""
    n = int(dur * SR); y = np.zeros(n)
    for i in rng.integers(0, n - 100, int(dur * 220)): y[i:i + 80] += rng.standard_normal(80) * np.exp(-np.arange(80) / 12) * rng.uniform(0.2, 1)
    y = sg.lfilter(*sg.butter(2, [1800 / (SR / 2), 9000 / (SR / 2)], 'band'), y)
    return y / np.abs(y).max()


# ---- SFX follow the plan: each transition type has its sound, placed relative to its cut ----
def _bp(x, lo, hi, o=2): return sg.lfilter(*sg.butter(o, [lo / (SR / 2), hi / (SR / 2)], 'band'), x)
def _nrm(y): return y / (np.abs(y).max() + 1e-9)


def metalslam(dur=1.1):
    """Two steel doors: a low thud, a bright clang of inharmonic partials, and a rattle."""
    n = int(dur * SR); u = np.arange(n) / SR; y = np.zeros(n)
    for f, d, g in ((83, 5, 1.0), (211, 7, .55), (347, 8, .5), (529, 9, .42), (803, 11, .34), (1277, 14, .26), (2113, 19, .18), (3301, 26, .12)): y += g * np.sin(2 * np.pi * f * u + f) * np.exp(-u * d)
    y += 0.9 * _nrm(_bp(rng.standard_normal(n), 120, 5200)) * np.exp(-u * 38)
    for t0 in (0.045, 0.085, 0.14): i = int(t0 * SR); y[i:] += 0.22 * _nrm(_bp(rng.standard_normal(n - i), 900, 6000)) * np.exp(-u[:n - i] * 70)
    return _nrm(y)


def lampcreak(dur=0.8):
    n = int(dur * SR); u = np.arange(n) / SR; f = 420 + 170 * np.sin(2 * np.pi * 1.1 * u) + 30 * np.sin(2 * np.pi * 23 * u); y = sg.sawtooth(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * sg.square(2 * np.pi * (38 + 14 * u) * u, 0.3))
    return _nrm(_bp(y, 600, 3200)) * np.sin(np.pi * np.minimum(1, u / dur)) ** 0.7


def scanhum(dur=0.7):
    n = int(dur * SR); u = np.arange(n) / SR; v = u / dur; y = np.sin(2 * np.pi * np.cumsum(180 + 520 * v) / SR) * 0.6 + np.sin(2 * np.pi * np.cumsum(2 * (182 + 520 * v)) / SR) * 0.35 + 0.25 * _nrm(_bp(rng.standard_normal(n), 2500, 7000))
    return _nrm(y * (0.75 + 0.25 * np.sin(2 * np.pi * 31 * u))) * np.sin(np.pi * v) ** 0.6


def glitch(dur=0.35):
    n = int(dur * SR); y = np.zeros(n); i = 0
    while i < n:
        m = int(rng.uniform(.012, .045) * SR); e = min(n, i + m); k = rng.integers(4); u = np.arange(e - i) / SR
        y[i:e] = (sg.square(2 * np.pi * rng.uniform(120, 2400) * u) * .6, rng.standard_normal(e - i) * .5, 0 * u, np.round(np.sin(2 * np.pi * rng.uniform(300, 900) * u) * 3) / 3)[k]; i = e
    return _nrm(_bp(y, 180, 8000, 1))


def fanwhirr(dur=0.7):
    n = int(dur * SR); u = np.arange(n) / SR; v = u / dur; r = 9 + 26 * np.sin(np.pi * v); y = _nrm(_bp(rng.standard_normal(n), 160, 1500)); return y * (0.25 + 0.75 * (0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(r) / SR)) ** 3) * np.sin(np.pi * v)


def liquid(dur=0.7):
    n = int(dur * SR); u = np.arange(n) / SR; y = 0.4 * _nrm(_bp(rng.standard_normal(n), 220, 1300)) * np.sin(np.pi * u / dur)
    for _ in range(16): i = int(rng.uniform(0, .8) * n); m = min(n - i, int(.07 * SR)); w = np.arange(m) / SR; f = rng.uniform(260, 760); y[i:i + m] += .5 * np.sin(2 * np.pi * (f * w + f * 5 * w ** 2)) * np.exp(-w * 45)
    return _nrm(y)


def ratchet(dur=0.5, k=11):
    n = int(dur * SR); y = np.zeros(n)
    for j in range(k): i = int(n * (j / k) ** 1.35); m = min(n - i, int(.03 * SR)); w = np.arange(m) / SR; y[i:i + m] += (np.sin(2 * np.pi * 2300 * w) + .8 * rng.standard_normal(m)) * np.exp(-w * 190)
    return _nrm(_bp(y, 500, 8000))


def sfx_for(name, c, o, up):
    if name == 'leaf': put(whoosh(0.34, 700, 5200) if up else whoosh(0.34, 5200, 800), c - 0.20, gain=0.085)
    elif name == 'blur': put(whoosh(0.36, 300, 1500, q=0.8), c - 0.18, gain=0.06)
    elif name == 'glass': put(whoosh(0.26, 1500, 6500), c - 0.14, gain=0.075)
    elif name == 'smoke': put(whoosh(0.60, 160, 900, q=0.7, peak=0.4), c - 0.228, gain=0.11)
    elif name == 'slidewipe': put(whoosh(0.52, 400, 3800, peak=0.8), c - 0.48, gain=0.085)
    elif name == 'blood':
        put(whoosh(0.70, 220, 700, q=0.7, peak=0.4), c - 0.32, gain=0.12); put(bubbles(0.55, 18), c - 0.26, gain=0.05)
    elif name == 'spin': put(whoosh(0.42, 500, 4200, peak=0.5), c - 0.21, gain=0.095)
    elif name == 'polaroid':
        put(shutter(), c - 0.012, gain=0.16); put(whoosh(0.30, 2500, 600, peak=0.3), c + 0.30, gain=0.05)
    elif name == 'drops':
        put(splat(), c - 0.22, pan=-0.2, gain=0.13); put(splat(0.16), c - 0.10, pan=0.3, gain=0.09)
    elif name == 'whip':
        d = o.get('dur', 0.20); big = o.get('amount', 0.9) > 0.7
        f0, f1 = (900, 5200) if o.get('d', 1) > 0 else (5200, 900)
        if o.get('vertical'): f0, f1 = 1500, 5000
        put(whoosh(d + 0.04, f0, f1), c - d / 2 - 0.02, gain=0.09 if big else 0.06)
    elif name == 'red':
        put(whoosh(0.34, 250, 2600, peak=0.92), c - 0.33, gain=0.09); put(boom(), c, gain=0.26)
    elif name == 'speedlines':
        put(whoosh(0.40, 900, 7000, peak=0.45), c - 0.20, pan=0.5 * o.get('d', 1), gain=0.10); put(zap(0.2), c - 0.05, gain=0.04)
    elif name == 'phase':
        put(buzz(0.45), c - 0.22, gain=0.08); put(zap(0.25), c - 0.02, gain=0.05)
    elif name == 'emblem':
        put(whoosh(0.26, 2500, 7000, peak=0.6), c - 0.60, gain=0.05); put(shimmer(0.3), c - 0.55, gain=0.03)
        put(boom(0.3, 140, 60), c - 0.24, gain=0.09); put(zap(0.25), c - 0.24, gain=0.07)
        put(shimmer(0.25), c - 0.20, pan=0.3, gain=0.03); put(whoosh(0.36, 600, 5200, peak=0.2), c, gain=0.08)
    elif name == 'emblem_real':
        put(buzz(0.8), c - 0.80, gain=0.05); put(whoosh(0.5, 400, 4200, peak=0.9), c - 0.50, gain=0.07)
        put(zap(0.4), c - 0.06, gain=0.08); put(boom(0.45, 120, 45), c, gain=0.12)
    elif name == 'strike':
        put(zap(0.25), c - 0.22, gain=0.05); put(thunder(), c, gain=0.17)
    elif name == 'boltsplit':
        put(zap(0.3), c - 0.40, gain=0.06); put(whoosh(0.35, 800, 6000, peak=0.6), c - 0.15, gain=0.09); put(boom(0.4, 130, 50), c - 0.12, gain=0.10)
    elif name == 'tunnel':
        put(whoosh(0.62, 250, 6500, q=0.8, peak=0.9), c - 0.55, gain=0.10); put(zap(0.3), c - 0.05, gain=0.06)
    elif name == 'knife':
        put(whoosh(0.30, 600, 4200, peak=0.85), c - 0.30, pan=0.4, gain=0.07); put(shing(), c - 0.12, pan=0.2, gain=0.11)
        put(boom(0.35, 110, 50), c, gain=0.08)
    elif name == 'newspaper':
        put(whoosh(0.50, 300, 3000, q=0.6, peak=0.9), c - 0.62, gain=0.08); put(crinkle(0.25), c - 0.30, gain=0.05)
        put(boom(0.25, 140, 60), c - 0.12, gain=0.10); put(splat(0.05), c - 0.12, gain=0.07); put(whoosh(0.40, 400, 3500, peak=0.85), c, gain=0.06)
    elif name == 'badge':
        put(whoosh(0.30, 2500, 600, peak=0.5), c - 0.55, gain=0.05); put(tick(0.07, 1300), c - 0.27, gain=0.06); put(tick(0.05, 1900), c - 0.22, gain=0.04)
        put(shimmer(0.4), c - 0.30, pan=0.3, gain=0.03); put(whoosh(0.45, 300, 3500, peak=0.85), c - 0.15, gain=0.07)
    elif name == 'slidebox':
        put(whoosh(0.30, 3000, 600, peak=0.2), c - 0.85, gain=0.06)
        for k in range(14): put(tick(0.04, 3800 - 120 * k), c - 0.60 + 0.026 * k, pan=0.2, gain=0.03)
        put(whoosh(0.30, 500, 4500, peak=0.9), c - 0.25, gain=0.07); put(tick(0.15, 4400), c + 0.05, gain=0.05)
    elif name == 'photo':
        put(tick(0.05, 3200), c - 0.50, gain=0.04); put(tick(0.05, 3600), c - 0.42, gain=0.04)
        put(shutter(), c - 0.06, gain=0.17); put(whoosh(0.3, 5000, 900, peak=0.15), c, gain=0.05)
    elif name == 'casefile':
        put(whoosh(0.38, 900, 200, q=0.7, peak=0.8), c - 0.38, gain=0.08); put(boom(0.3, 140, 60), c, gain=0.09); put(splat(0.05), c, gain=0.05)
        put(whoosh(0.35, 200, 900, q=0.7, peak=0.2), c + 0.02, gain=0.06)
    elif name == 'strings':
        for k in range(9):
            put(splat(0.06), c - 0.55 + (0.03 + 0.32 * k / 8) * 0.55, pan=-0.6 + 0.15 * k, gain=0.045)
            put(pluck(196 * (1 + 0.06 * k)), c - 0.55 + (0.39 + 0.32 * k / 8) * 0.55, pan=-0.6 + 0.15 * k, gain=0.035)
        put(boom(0.35, 120, 50), c, gain=0.08); put(whoosh(0.35, 400, 4000, peak=0.2), c, gain=0.06)
    elif name == 'bag':
        put(whoosh(0.30, 2500, 500, peak=0.3), c - 0.45, gain=0.05); put(crinkle(0.35), c - 0.30, gain=0.07)
        put(zipper(0.20), c - 0.10, gain=0.07); put(whoosh(0.35, 1500, 250, peak=0.3), c, gain=0.07)
    elif name == 'crown':
        put(whoosh(0.30, 1200, 300, peak=0.85), c - 0.38, gain=0.04); put(splat(0.25), c - 0.08, gain=0.14); put(boom(0.3, 100, 45), c - 0.08, gain=0.07)
    elif name == 'bloodwater':
        put(wind(0.9), c - 0.45, gain=0.07); put(bubbles(0.8, 30), c - 0.40, gain=0.07); put(boom(0.6, 60, 35), c - 0.45, gain=0.06)
    elif name == 'blinds':
        for k in range(8): put(tick(0.04, 1500 + 120 * k), c - 0.36 + 0.035 * k, pan=-0.4 + 0.1 * k, gain=0.04)
        put(whoosh(0.30, 600, 2500, peak=0.7), c - 0.30, gain=0.05)
        for k in range(8): put(tick(0.04, 2400 - 120 * k), c + 0.02 + 0.035 * k, pan=0.4 - 0.1 * k, gain=0.04)
    elif name == 'rewind':
        put(rewind_whine(0.62), c - 0.52, gain=0.07); put(tick(0.06, 1200), c - 0.53, gain=0.08); put(tick(0.06, 1000), c + 0.09, gain=0.08)
    elif name == 'kaleido':
        put(shimmer(0.8), c - 0.45, pan=-0.3, gain=0.04); put(whoosh(0.85, 300, 4000, q=0.7, peak=0.5), c - 0.45, gain=0.07)
    elif name == 'tape':
        put(whoosh(0.30, 800, 5000, peak=0.6), c - 0.34, pan=0.5, gain=0.07); put(crinkle(0.35), c - 0.25, gain=0.06)
        put(crinkle(0.25), c + 0.02, pan=-0.4, gain=0.08); put(whoosh(0.25, 4000, 900, peak=0.2), c, gain=0.06)
    elif name == 'rorschach':
        put(splat(0.18), c - 0.30, gain=0.09); put(whoosh(0.7, 200, 900, q=0.6, peak=0.6), c - 0.28, gain=0.07)
    elif name == 'mirror':
        put(shimmer(0.5), c - 0.45, gain=0.04); put(tick(0.10, 3000), c - 0.02, gain=0.06)
        put(whoosh(0.40, 1800, 300, q=0.8, peak=0.25), c, pan=-0.5, gain=0.06); put(whoosh(0.40, 1800, 300, q=0.8, peak=0.25), c, pan=0.5, gain=0.06)
    elif name == 'sunburst':
        put(shimmer(0.7), c - 0.32, pan=0.5, gain=0.04); put(whoosh(0.45, 300, 6000, q=0.7, peak=0.85), c - 0.40, gain=0.07); put(boom(0.4, 110, 50), c, gain=0.06)
    elif name == 'clouds':
        put(wind(0.75), c - 0.38, pan=-0.3, gain=0.10); put(whoosh(0.6, 250, 1200, q=0.6, peak=0.5), c - 0.30, gain=0.05)
    elif name == 'runby':
        put(whoosh(0.40, 600, 7000, peak=0.6), c - 0.24, gain=0.11); put(zap(0.35), c - 0.10, pan=0.4, gain=0.06)
    elif name == 'clock':
        for k in range(10): put(tick(0.05, 2600), c - 0.80 + 0.5 * (k / 10) ** 0.6, pan=0.2, gain=0.05)
        put(whoosh(0.5, 4000, 300, q=0.7, peak=0.3), c - 0.30, gain=0.08); put(chime(1.2, 880), c - 0.05, gain=0.035)
    elif name == 'ink':
        put(whoosh(0.40, 180, 1200, q=0.7, peak=0.7), c - 0.36, gain=0.09); put(splat(0.14), c - 0.30, pan=-0.3, gain=0.07)
        put(splat(0.12), c - 0.20, pan=0.4, gain=0.06); put(whoosh(0.30, 1200, 300, peak=0.2), c, gain=0.06)
    elif name == 'orange':
        put(whoosh(0.30, 500, 3200, peak=0.8), c - 0.42, pan=0.5, gain=0.08); put(splat(0.20), c - 0.18, gain=0.12)
        put(whoosh(0.25, 4000, 9000, q=0.6, peak=0.2), c - 0.17, gain=0.04); put(whoosh(0.40, 3000, 600, peak=0.15), c, gain=0.07)
    elif name == 'slices':
        for k in range(5): put(shing(0.35), c - 0.14 + 0.018 * k, pan=-0.6 + 0.3 * k, gain=0.035)
        put(whoosh(0.30, 2000, 400, peak=0.2), c, gain=0.08); put(boom(0.3, 120, 50), c, gain=0.07)
    elif name == 'syringe':
        put(whoosh(0.30, 600, 3000, peak=0.85), c - 0.78, pan=0.5, gain=0.06); put(tick(0.12, 3200), c - 0.48, gain=0.06)
        put(squeak(0.30), c - 0.45, gain=0.035); put(heartbeat(), c - 0.40, gain=0.16); put(downer(0.9), c - 0.40, gain=0.08)
        put(heartbeat(), c + 0.05, gain=0.13); put(whoosh(0.35, 300, 1800, q=0.7, peak=0.6), c + 0.12, gain=0.05)
    elif name == 'shatter':
        for k in range(3): put(splat(0.03), c - 0.11 + 0.035 * k, pan=0.2 * k - 0.2, gain=0.05)
        put(glass(), c, gain=0.16); put(boom(0.35, 120, 50), c, gain=0.10)
    elif name == 'scope':
        put(whoosh(0.42, 400, 3200, peak=0.9), c - 0.42, gain=0.08); put(shutter(), c - 0.01, gain=0.07)
        put(whoosh(0.40, 3200, 500, peak=0.15), c, gain=0.07)
    elif name == 'plastic':
        put(crinkle(0.72), c - 0.30, pan=0.3, gain=0.10); put(whoosh(0.7, 300, 1400, q=0.7, peak=0.5), c - 0.30, gain=0.05)
    elif name == 'confetti':
        put(splat(0.09), c - 0.24, pan=0.1, gain=0.10); put(boom(0.25, 150, 70), c - 0.24, gain=0.07)
        put(whoosh(0.62, 2500, 7500, q=0.6, peak=0.3), c - 0.20, gain=0.05)
    elif name == 'water': put(bubbles(0.75), c - 0.30, gain=0.10)
    elif name == 'iris': put(whoosh(0.50, 300, 4200, peak=0.9), c - 0.35, gain=0.09)
    # Dexter kit IV (X Gon' Give It To Ya)
    elif name == 'sub':
        put(whoosh(0.35, 200, 2500, peak=0.9), c - 0.50, gain=0.05)
        put(boom(0.45, 62, 34), c - HALF, gain=0.10); put(boom(0.7, 58, 30), c, gain=0.15); put(splat(0.06), c, gain=0.05)
    elif name == 'ducttape':
        for k_, (dl, pn) in enumerate(((0.0, -0.5), (0.05, 0.5), (0.025, -0.2))): put(rip(0.33), c - 0.40 + dl + 0.02, pan=pn, gain=0.025)
        for k_, od in enumerate((0, 2, 1)): put(rip(0.18), c + 0.035 * od, pan=(-0.5, 0.5, -0.2)[k_], gain=0.07)
    elif name == 'mugshot':
        put(whoosh(0.22, 2000, 9000, q=4, peak=0.95, sweep_pan=False), c - 0.26, gain=0.025); put(tick(0.03, 4200), c - 0.21, gain=0.05)
        put(shutter(), c - 0.05, gain=0.15); put(boom(0.3, 120, 50), c - 0.04, gain=0.08)
    elif name == 'xslash':
        put(shing(0.6), c - 0.31, pan=-0.4, gain=0.09); put(shing(0.6), c - 0.17, pan=0.4, gain=0.09)
        put(boom(0.45, 100, 45), c, gain=0.11); put(splat(0.08), c, gain=0.05)
    elif name == 'cuffs':
        put(whoosh(0.25, 1500, 400, peak=0.4), c - 0.42, gain=0.05)
        for k_ in range(6): put(tick(0.02, 3300 - 100 * k_), c - 0.20 + 0.017 * k_, gain=0.045)
        put(clank(), c - 0.10, gain=0.08); put(boom(0.35, 90, 45), c, gain=0.09)
    elif name == 'luminol':
        put(tick(0.04, 1500), c - 0.45, gain=0.07); put(tick(0.03, 2600), c - 0.33, gain=0.05); put(buzz(0.30), c - 0.32, gain=0.02)
        put(shimmer(0.4), c - 0.06, gain=0.04); put(boom(0.4, 90, 40), c, gain=0.10)
    elif name == 'rollup':
        put(crinkle(0.45), c - 0.40, gain=0.05); put(whoosh(0.5, 300, 2500, q=0.7, peak=0.8), c - 0.40, gain=0.06)
    elif name == 'bulb':
        put(buzz(0.30), c - 0.32, gain=0.025); put(pop_burst(), c - 0.02, gain=0.14); put(glass(0.6), c - 0.01, gain=0.06)
        put(boom(0.4, 80, 40), c - 0.02, gain=0.08)
    # Dexter kit VI (Miami night drive)
    elif name == 'pass': put(whoosh(0.40, 200, 1200, q=0.7, peak=0.5), c - 0.20, gain=0.06)
    elif name == 'outrun':
        put(whoosh(0.35, 3000, 300, peak=0.8), c - 0.32, gain=0.05); put(boom(0.8, 60, 30), c, gain=0.12)
        put(whoosh(0.30, 300, 3000, peak=0.3), c + 0.12, gain=0.05)
    elif name == 'window':
        put(motor(0.32), c - 0.38, gain=0.04); put(tick(0.05, 600), c - 0.06, gain=0.06); put(motor(0.28), c, gain=0.04)
    elif name == 'streetlights':
        for tp in (c - HALF, c - HALF / 2, c): put(whoosh(0.30, 500, 2500, q=0.9, peak=0.5), tp - 0.15, gain=0.035)
    elif name == 'wiper':
        put(rainpatter(0.32), c - 0.42, gain=0.03); put(squeak(0.25), c - 0.10, gain=0.05)
        put(whoosh(0.30, 800, 300, peak=0.4), c - 0.10, gain=0.04); put(boom(0.4, 90, 40), c, gain=0.07)
    elif name == 'mirror':
        put(tick(0.04, 1500), c - 0.57, gain=0.05); put(whoosh(0.40, 300, 3500, peak=0.9), c - 0.40, gain=0.05)
    elif name == 'sunwindow':
        put(whoosh(0.30, 3000, 300, peak=0.8), c - 0.42, gain=0.045); put(whoosh(0.55, 200, 2600, q=0.7, peak=0.85), c - 0.26, gain=0.06)
        put(boom(0.8, 60, 30), c, gain=0.12); put(shimmer(0.5), c - 0.20, gain=0.03)
    elif name == 'mirror2':
        put(whoosh(0.25, 1800, 500, peak=0.4), c - 0.40, gain=0.04); put(tick(0.04, 1500), c - 0.18, gain=0.05)
        put(whoosh(0.45, 300, 3500, peak=0.85), c - 0.14, gain=0.05)
    elif name == 'flaps':
        for r_ in range(12): put(tick(0.03, 1700 + 60 * (r_ % 3)), c - 0.18 + r_ * 0.022 + 0.07, pan=-0.3 + 0.05 * r_, gain=0.04)
        put(boom(0.4, 90, 40), c, gain=0.08)
    elif name == 'shades':
        put(shimmer(0.5), c - 0.80, gain=0.035); put(whoosh(0.45, 300, 4000, peak=0.9), c - 0.40, gain=0.06)
    elif name == 'neontrace':
        put(buzz(0.45), c - 0.50, gain=0.03); put(tick(0.03, 2400), c - 0.16, gain=0.04); put(tick(0.03, 2600), c - 0.09, gain=0.04)
        put(boom(0.8, 60, 30), c, gain=0.12); put(shimmer(0.5), c, gain=0.03)
    elif name == 'rackfocus':
        put(whoosh(0.50, 900, 200, q=0.6, peak=0.7), c - 0.40, gain=0.04); put(whoosh(0.40, 200, 900, q=0.6, peak=0.3), c, gain=0.04)
    elif name == 'tear':
        put(rip(0.14), c - 0.14, gain=0.09); put(rip(0.25), c, gain=0.07); put(boom(0.4, 90, 40), c, gain=0.08)
    elif name == 'tee':
        put(whoosh(0.36, 900, 250, q=0.6, peak=0.6), c - 0.40, gain=0.05); put(crinkle(0.2), c - 0.10, gain=0.025)
        put(whoosh(0.32, 250, 1200, q=0.6, peak=0.4), c, gain=0.05)
    elif name == 'drain':
        put(bubbles(0.8, 24), c - 0.46, gain=0.05); put(whoosh(0.5, 900, 150, q=0.7, peak=0.85), c - 0.46, gain=0.05)
        put(boom(0.4, 70, 35), c, gain=0.08); put(whoosh(0.4, 150, 1100, q=0.7, peak=0.2), c, gain=0.05)
    elif name == 'lensdrop':
        put(whoosh(0.40, 400, 120, q=0.6, peak=0.9), c - 0.50, gain=0.04); put(splat(0.22), c - 0.09, gain=0.14)
        put(boom(0.8, 60, 30), c, gain=0.12)
    elif name == 'castoff':
        put(whoosh(0.26, 600, 4500, peak=0.7), c - 0.30, pan=-0.5, gain=0.07)
        for k_ in range(5): put(splat(0.05), c - 0.20 + 0.035 * k_, pan=-0.4 + 0.2 * k_, gain=0.04)
        put(boom(0.4, 100, 45), c, gain=0.09)
    elif name == 'bleed':
        put(bubbles(0.5, 14), c - 0.42, gain=0.04); put(whoosh(0.45, 300, 120, q=0.6, peak=0.8), c - 0.40, gain=0.05)
        put(boom(0.4, 80, 40), c, gain=0.08); put(whoosh(0.35, 900, 200, q=0.7, peak=0.3), c, gain=0.05)
    elif name == 'splatburst':
        put(splat(0.25), c - 0.06, gain=0.15); put(boom(0.5, 90, 40), c - 0.06, gain=0.10)
    elif name == 'trophy':
        put(whoosh(0.20, 2500, 900, peak=0.6), c - 0.62, gain=0.04); put(shing(0.35), c - 0.52, gain=0.05)
        put(shimmer(0.35), c - 0.40, gain=0.03); put(whoosh(0.32, 200, 1600, q=0.7, peak=0.9), c - 0.30, gain=0.06)
        put(tick(0.05, 3600), c, gain=0.07); put(boom(0.8, 60, 30), c, gain=0.12)
    elif name == 'filmstrip':
        for k_ in range(9): put(tick(0.025, 1300 + 80 * (k_ % 2)), c - 0.10 + 0.022 * k_, gain=0.05)
        put(whoosh(0.30, 400, 2000, peak=0.5), c - 0.34, gain=0.04); put(boom(0.4, 90, 40), c, gain=0.07)
    elif name == 'lighttrails':
        put(whoosh(0.40, 300, 3500, peak=0.6), c - 0.34, pan=-0.6, gain=0.05); put(whoosh(0.35, 400, 4000, peak=0.6), c - 0.18, pan=0.6, gain=0.05)
        put(boom(0.6, 70, 32), c, gain=0.10); put(shimmer(0.4), c, gain=0.03)
    elif name == 'panes':
        for j_ in range(3): put(whoosh(0.16, 600, 3000, peak=0.6), c - 0.12 + 0.04 * j_, pan=-0.5 + 0.5 * j_, gain=0.04)
        put(boom(0.5, 85, 38), c, gain=0.10)
    elif name == 'codepage':
        put(crinkle(0.30), c - 0.38, gain=0.05); put(whoosh(0.55, 700, 2500, q=0.7, peak=0.5), c - 0.36, gain=0.06)
        put(crinkle(0.18), c + 0.05, gain=0.04)
    elif name == 'eyedive':
        put(whoosh(0.62, 120, 900, q=0.6, peak=0.9), c - 0.62, gain=0.06); put(heartbeat(), c - 0.30, gain=0.06)
        put(shimmer(0.4), c - 0.22, gain=0.03); put(boom(0.8, 55, 28), c, gain=0.12)
    elif name == 'glove':
        put(squeak(0.40), c - 0.55, gain=0.05); put(whoosh(0.55, 150, 700, q=0.6, peak=0.9), c - 0.56, gain=0.05)
        put(squeak(0.25), c - 0.20, gain=0.04); put(rip(0.18), c, gain=0.09); put(boom(0.6, 60, 30), c, gain=0.11)
    elif name == 'carve':
        put(whoosh(0.50, 300, 1400, q=0.7, peak=0.7), c - 0.62, pan=-0.6, gain=0.05); put(shing(0.6), c - 0.40, pan=-0.2, gain=0.06)
        put(whoosh(0.16, 900, 6000, peak=0.6), c - 0.13, pan=0.3, gain=0.08); put(shing(0.4), c - 0.06, pan=0.4, gain=0.07)
        put(boom(0.8, 60, 30), c, gain=0.13); put(splat(0.05), c, gain=0.04)
    # Flash kit VII
    elif name == 'accel':
        put(whoosh(0.70, 120, 2200, q=0.8, peak=0.95), c - 0.72, gain=0.05); put(zap(0.5), c - 0.50, gain=0.025)
        put(boom(1.0, 55, 26), c, gain=0.15); put(thunder(1.0), c, gain=0.05)
    elif name == 'tornado':
        put(wind(0.8), c - 0.40, gain=0.08); put(zap(0.35), c - 0.20, gain=0.03); put(boom(0.4, 80, 40), c, gain=0.08)
    elif name == 'flashtime':
        put(whoosh(0.45, 1800, 200, q=0.7, peak=0.3), c - 0.48, gain=0.05); put(shimmer(0.5), c - 0.40, gain=0.03)
        put(zap(0.35), c - 0.30, gain=0.04); put(whoosh(0.25, 400, 5000, peak=0.8), c - 0.20, pan=0.5, gain=0.07); put(boom(0.4, 80, 40), c, gain=0.08)
    elif name == 'ringpop':
        put(tick(0.05, 2200), c - 0.46, gain=0.06); put(shimmer(0.35), c - 0.34, gain=0.03); put(tick(0.06, 1400), c - 0.16, gain=0.06)
        put(zap(0.3), c - 0.10, gain=0.04); put(whoosh(0.45, 300, 4000, peak=0.85), c - 0.10, gain=0.06); put(boom(0.6, 60, 30), c, gain=0.12)
    elif name == 'breach':
        put(wind(0.9), c - 0.85, gain=0.06); put(zap(0.6), c - 0.70, gain=0.035); put(whoosh(0.5, 200, 3000, peak=0.9), c - 0.45, gain=0.06)
    # Flash kit VIII
    elif name == 'mirage':
        put(buzz(0.7), c - 0.72, gain=0.03); put(whoosh(0.7, 150, 2400, q=0.8, peak=0.95), c - 0.72, gain=0.05)
        put(boom(1.0, 55, 26), c, gain=0.15); put(whoosh(0.4, 500, 6000, peak=0.2), c, pan=-0.6, gain=0.06); put(whoosh(0.4, 500, 6000, peak=0.2), c, pan=0.6, gain=0.06)
    elif name == 'trailbolt':
        put(whoosh(0.50, 400, 4000, peak=0.6), c - 0.56, pan=-0.4, gain=0.06); put(zap(0.45), c - 0.50, gain=0.04)
        put(boom(0.6, 70, 32), c - 0.06, gain=0.10)
    elif name == 'disperse':
        put(whoosh(0.50, 1200, 7000, q=0.7, peak=0.5), c - 0.48, pan=0.6, gain=0.06); put(shimmer(0.6), c - 0.40, gain=0.03)
        put(whoosh(0.45, 7000, 1200, q=0.7, peak=0.6), c - 0.05, pan=-0.6, gain=0.05); put(boom(0.4, 80, 40), c, gain=0.08)
    elif name == 'remnants':
        for k_ in range(5): put(whoosh(0.22, 800, 4000, peak=0.8), c - 0.30 + 0.06 * k_, pan=(-0.8, 0.8, -0.5, 0.5, 0.0)[k_], gain=0.04)
        put(boom(0.6, 60, 30), c, gain=0.12)
    elif name == 'struck':
        put(zap(0.4), c - 0.85, gain=0.03); put(thunder(1.2), c - 0.47, gain=0.10); put(boom(0.9, 50, 25), c - 0.47, gain=0.12)
    elif name == 'phaseslice':
        put(buzz(0.6), c - 0.34, gain=0.04); put(zap(0.3), c - 0.12, gain=0.03); put(boom(0.6, 60, 30), c, gain=0.11)
    elif name == 'whiploop':
        put(zap(0.4), c - 0.70, gain=0.035); put(whoosh(0.70, 300, 6000, q=0.8, peak=0.55), c - 0.42, pan=0.0, gain=0.09)
    elif name == 'emblemmatch':
        put(zap(0.5), c - 0.78, gain=0.035); put(shimmer(0.4), c - 0.40, gain=0.03); put(tick(0.06, 1800), c - 0.30, gain=0.05)
        put(thunder(0.6), c - 0.10, gain=0.05); put(boom(1.0, 55, 26), c, gain=0.15); put(tick(0.05, 2600), c + 0.30, gain=0.05)
    elif name == 'warp':
        put(whoosh(0.42, 200, 5000, q=0.9, peak=0.95), c - 0.40, gain=0.07); put(boom(0.7, 60, 30), c, gain=0.12)
        put(whoosh(0.36, 5000, 300, q=0.9, peak=0.1), c, gain=0.05)
    elif name == 'flashpaper':
        put(whoosh(0.50, 300, 3000, q=0.6, peak=0.9), c - 0.62, gain=0.08); put(crinkle(0.25), c - 0.30, gain=0.05)
        put(boom(0.25, 140, 60), c - 0.12, gain=0.10); put(splat(0.05), c - 0.12, gain=0.07); put(whoosh(0.40, 400, 3500, peak=0.85), c, gain=0.06)
    elif name == 'memories':
        put(whoosh(0.30, 3000, 600, peak=0.2), c - 0.85, gain=0.06); put(shimmer(0.8), c - 0.62, gain=0.035)
        put(whoosh(0.45, 300, 4000, peak=0.5), c - 0.62, pan=-0.5, gain=0.06); put(whoosh(0.30, 500, 4500, peak=0.9), c - 0.20, gain=0.06)
    elif name == 'emblempull':
        put(whoosh(0.50, 150, 1500, q=0.7, peak=0.95), c - 0.50, gain=0.05); put(shimmer(0.4), c - 0.32, gain=0.03)
        put(boom(1.0, 55, 26), c, gain=0.15); put(zap(0.5), c, gain=0.05); put(whoosh(0.5, 2500, 300, peak=0.15), c, gain=0.05)
    elif name == 'redmatch':
        put(whoosh(0.34, 200, 3000, q=0.8, peak=0.95), c - 0.34, gain=0.07); put(boom(0.6, 60, 30), c, gain=0.12)
        put(whoosh(0.40, 3000, 200, q=0.8, peak=0.1), c, gain=0.05)
    elif name == 'futurepaper':
        put(whoosh(0.30, 2000, 400, peak=0.6), c - 1.20, gain=0.06); put(boom(0.25, 140, 60), c - 0.96, gain=0.09); put(crinkle(0.25), c - 0.96, gain=0.05)
        put(whoosh(0.45, 300, 900, q=0.6, peak=0.5), c - 0.96, gain=0.04); put(shimmer(0.4), c - 0.50, gain=0.025)
        put(whoosh(0.40, 400, 3500, peak=0.85), c - 0.22, gain=0.06)
    elif name == 'boltiris':
        put(zap(0.40), c - 0.36, gain=0.05); put(whoosh(0.36, 2000, 300, peak=0.9), c - 0.36, gain=0.05)
        put(boom(0.5, 70, 35), c, gain=0.10); put(zap(0.3), c, gain=0.04)
    elif name == 'memories3d':
        put(whoosh(0.30, 3000, 600, peak=0.2), c - 0.80, gain=0.06); put(shimmer(0.8), c - 0.58, gain=0.035)
        put(whoosh(0.50, 300, 4000, peak=0.5), c - 0.58, pan=-0.5, gain=0.06); put(whoosh(0.30, 500, 4500, peak=0.9), c - 0.20, gain=0.06)
    elif name == 'speedpass':
        put(whoosh(0.72, 300, 6000, q=0.9, peak=0.5), c - 0.36, pan=0.0, gain=0.10); put(zap(0.4), c - 0.15, gain=0.04)
        put(boom(0.6, 60, 30), c, gain=0.11)
    elif name == 'emblemflare':
        put(whoosh(0.50, 150, 1500, q=0.7, peak=0.95), c - 0.50, gain=0.05); put(shimmer(0.4), c - 0.34, gain=0.035)
        put(boom(1.0, 55, 26), c, gain=0.15); put(zap(0.5), c, gain=0.05); put(whoosh(0.5, 2500, 300, peak=0.15), c, gain=0.05)
    elif name == 'memories5':
        put(shimmer(0.4), c - 0.80, gain=0.035); put(whoosh(0.30, 3000, 600, peak=0.2), c - 0.80, gain=0.05)
        put(whoosh(0.60, 300, 4000, peak=0.5), c - 0.68, pan=-0.5, gain=0.07); put(zap(0.5), c - 0.55, gain=0.03)
        put(whoosh(0.30, 500, 4500, peak=0.9), c - 0.20, gain=0.06)
    elif name == 'zoomthru':
        put(whoosh(0.50, 120, 2400, q=0.8, peak=0.97), c - 0.48, gain=0.07); put(boom(1.0, 55, 26), c, gain=0.15)
        put(zap(0.4), c, gain=0.04); put(whoosh(0.46, 2400, 150, q=0.8, peak=0.05), c, gain=0.05)
    elif name == 'speedramp':
        put(whoosh(0.40, 1500, 300, q=0.7, peak=0.3), c - 0.60, gain=0.04); put(whoosh(0.30, 300, 6000, q=0.9, peak=0.95), c - 0.28, pan=0.6, gain=0.09)
        put(zap(0.3), c, gain=0.05); put(boom(0.6, 60, 30), c, gain=0.11)
    elif name == 'memtunnel':
        put(whoosh(0.40, 300, 2500, peak=0.6), c - 1.20, gain=0.05); put(wind(1.0), c - 1.00, gain=0.05); put(shimmer(0.8), c - 0.90, gain=0.03)
        for k_ in range(6): put(whoosh(0.18, 600, 4000, peak=0.5), c - 0.95 + 0.13 * k_, pan=(-0.7, 0.7)[k_ % 2], gain=0.03)
        put(zap(0.5), c - 0.70, gain=0.03); put(whoosh(0.30, 500, 4500, peak=0.9), c - 0.20, gain=0.06)
    # Flash kit XIII (Remedy)
    elif name == 'prism':
        put(whoosh(0.34, 400, 5000, q=0.9, peak=0.8), c - 0.30, pan=0.6, gain=0.07); put(shimmer(0.4), c - 0.20, gain=0.03)
        put(whoosh(0.30, 3500, 500, peak=0.2), c, pan=-0.5, gain=0.05); put(boom(0.4, 90, 40), c, gain=0.07)
    elif name == 'slab':
        put(whoosh(0.26, 600, 6000, q=0.9, peak=0.6), c - 0.12, pan=0.5, gain=0.06); put(zap(0.2), c, gain=0.025)
    elif name == 'triptych':
        for k_, tc_ in enumerate((c - 0.48, c - 0.30, c - 0.12)):
            put(whoosh(0.10, 800, 6000, q=0.9, peak=0.9), tc_ - 0.07, pan=(0.6, -0.6, 0.6)[k_], gain=0.05); put(clank(0.25), tc_, gain=0.04)
        put(boom(1.0, 55, 26), c, gain=0.15); put(zap(0.4), c, gain=0.04)
    elif name == 'chromasnap':
        put(rewind_whine(0.40), c - 0.42, gain=0.025); put(whoosh(0.12, 300, 6000, q=1.0, peak=0.95), c - 0.10, gain=0.07)
        put(boom(0.5, 80, 34), c, gain=0.10)
    elif name == 'title':
        for k_ in range(5): put(tick(0.06, 1800), c - 1.40 + 0.075 * k_, gain=0.05)
        put(boom(0.4, 110, 50), c - 1.30, gain=0.06); put(shimmer(0.5), c - 0.84, gain=0.035)
        put(whoosh(0.34, 200, 5000, q=0.8, peak=0.95), c - 0.32, gain=0.08); put(boom(0.6, 60, 30), c, gain=0.10)
    elif name == 'cortex':
        put(whoosh(0.50, 2500, 300, peak=0.3), c - 1.25, gain=0.05); put(buzz(0.45), c - 1.10, gain=0.015)
        for k_ in range(6): put(tick(0.05, 1200 + 300 * k_), c - 1.10 + 0.07 * k_, pan=(-0.6, 0.6)[k_ % 2], gain=0.03)
        put(shimmer(0.4), c - 0.70, gain=0.03); put(whoosh(0.40, 400, 4500, peak=0.9), c - 0.30, gain=0.06)
    elif name == 'stutter':
        for tc_ in (c - 0.24, c - 0.12, c - 0.06): put(tick(0.04, 3000), tc_, gain=0.05)
        put(boom(0.4, 80, 36), c, gain=0.08)
    elif name == 'shear':
        for k_ in range(3): put(whoosh(0.16, 600, 5000, q=0.9, peak=0.8), c - 0.14 + 0.06 * k_, pan=(-0.6, 0.6, -0.6)[k_], gain=0.045)
        put(shing(0.3), c - 0.12, gain=0.02)
    elif name == 'flare':
        put(whoosh(0.45, 2500, 600, q=0.6, peak=0.5), c - 0.22, gain=0.05); put(shimmer(0.5), c - 0.10, gain=0.035)
    elif name == 'collage':
        for k_ in range(5): put(clank(0.12), c - 0.30 + (0, 0.06, 0.12, 0.18, 0.24)[k_], pan=(-0.5, 0.5, 0.5, -0.5, 0.5)[k_], gain=0.03)
        put(whoosh(0.20, 400, 4500, peak=0.9), c - 0.12, gain=0.05); put(boom(0.6, 60, 30), c, gain=0.10)
    elif name == 'cortex2':
        put(whoosh(0.55, 2500, 250, peak=0.3), c - 1.30, gain=0.06); put(buzz(0.5), c - 1.10, gain=0.015)
        put(crackle(0.15), c - 0.94, gain=0.04); put(zap(0.5), c - 0.80, gain=0.07); put(thunder(1.2), c - 0.80, gain=0.08)
        put(boom(0.8, 50, 24), c - 0.80, gain=0.10)
        for k_ in range(6): put(tick(0.05, 1500 + 250 * k_), c - 0.76 + 0.05 * k_, pan=(-0.6, 0.6)[k_ % 2], gain=0.03)
        put(whoosh(0.50, 300, 5000, peak=0.9), c - 0.45, gain=0.07)
    elif name == 'echowhip':
        put(whoosh(0.44, 400, 5000, q=0.9, peak=0.5), c - 0.22, pan=-0.6, gain=0.08); put(zap(0.2), c, gain=0.025)
    elif name == 'burn':
        put(crackle(0.4), c - 0.30, gain=0.04); put(whoosh(0.40, 200, 1800, q=0.7, peak=0.7), c - 0.28, gain=0.06)
        put(boom(0.4, 80, 36), c, gain=0.07)
    elif name == 'flip':
        put(whoosh(0.40, 1200, 3000, q=1.0, peak=0.5), c - 0.20, gain=0.06); put(tick(0.04, 2500), c, gain=0.05)
    elif name == 'greyshock':
        put(downer(0.45), c - 0.46, gain=0.03); put(boom(0.6, 70, 30), c, gain=0.11); put(whoosh(0.3, 3000, 400, peak=0.1), c, gain=0.04)
    elif name == 'strips':
        for k_ in range(8): put(whoosh(0.10, 1500, 500, peak=0.3), c - 0.14 + 0.03 * k_, pan=(-0.7 + 0.2 * k_), gain=0.02)
        put(boom(0.4, 90, 40), c, gain=0.07)
    elif name == 'emblemlock':
        put(shimmer(0.3), c - 0.30, gain=0.03); put(whoosh(0.30, 300, 3000, peak=0.9), c - 0.30, gain=0.05)
        put(boom(0.5, 70, 32), c, gain=0.09); put(zap(0.3), c, gain=0.03)
    elif name == 'prismglass':
        put(whoosh(0.40, 2500, 900, q=0.8, peak=0.3), c - 0.48, pan=0.6, gain=0.05); put(chime(0.9, 1320), c - 0.30, gain=0.02)
        put(shimmer(0.4), c - 0.20, gain=0.03); put(whoosh(0.25, 400, 4500, peak=0.9), c - 0.12, gain=0.06); put(boom(0.4, 80, 36), c, gain=0.06)
    elif name == 'emblemtrace':
        put(whoosh(0.45, 300, 1500, q=0.7, peak=0.6), c - 0.48, gain=0.04); put(shimmer(0.35), c - 0.45, gain=0.03)
        put(zap(0.25), c - 0.44, gain=0.03); put(zap(0.20), c - 0.30, gain=0.03); put(crackle(0.30), c - 0.18, gain=0.04)
        put(whoosh(0.20, 400, 5000, peak=0.9), c - 0.16, gain=0.05); put(boom(0.7, 60, 28), c, gain=0.12); put(zap(0.4), c, gain=0.05)
    elif name == 'eyematch':
        put(shimmer(0.5), c - 0.30, gain=0.025); put(whoosh(0.45, 1200, 400, q=0.6, peak=0.5), c - 0.30, gain=0.03)
    elif name == 'eyeportal':
        put(rewind_whine(0.45), c - 0.55, gain=0.02); put(crackle(0.35), c - 0.40, gain=0.04); put(whoosh(0.30, 200, 5000, peak=0.95), c - 0.30, gain=0.07)
        put(boom(1.0, 55, 26), c, gain=0.14); put(zap(0.4), c, gain=0.05)
    elif name == 'flowwhip':
        put(whoosh(0.34, 500, 5500, q=0.9, peak=0.5), c - 0.17, gain=0.08)
    elif name == 'boltfollow':
        put(zap(0.35), c - 0.30, gain=0.06); put(crackle(0.3), c - 0.20, gain=0.04); put(whoosh(0.25, 300, 4000, peak=0.8), c - 0.08, gain=0.05)
        put(boom(0.5, 70, 32), c, gain=0.09)
    elif name == 'timestop':
        put(downer(0.40), c - 0.38, gain=0.03); put(boom(0.7, 60, 28), c, gain=0.12)
    elif name == 'timerewind':
        put(rewind_whine(0.80), c - 0.80, gain=0.04); put(whoosh(0.8, 4000, 300, peak=0.4), c - 0.80, gain=0.05); put(shimmer(0.5), c - 0.30, gain=0.03)
    # Kit XIII (Phantom v5)
    elif name == 'headlights': put(whoosh(0.9, 160, 1100, q=0.7, peak=0.46), c - 0.42, pan=-0.2, gain=0.17); put(motor(0.5), c - 0.35, gain=0.06); put(boom(0.4, 70, 34), c, gain=0.10)
    elif name == 'slats': put(ratchet(0.32, 9), c - 0.32, pan=-0.3, gain=0.10); put(clank(0.25), c - 0.01, gain=0.06); put(ratchet(0.34, 9), c + 0.05, pan=0.3, gain=0.07)
    elif name == 'knifeshadow': put(whoosh(0.42, 700, 4200, q=1.4, peak=0.75), c - 0.30, gain=0.13); put(shing(0.8), c - 0.02, pan=-0.2, gain=0.09); put(boom(0.7, 75, 32), c, gain=0.17)
    elif name == 'doorlight': put(lampcreak(0.6), c - 0.28, gain=0.12); put(whoosh(0.6, 200, 1300, q=0.7, peak=0.6), c - 0.10, gain=0.09); put(boom(0.5, 62, 30), c + 0.02, gain=0.12)
    elif name == 'dustprint': [put(whoosh(0.18, 2600, 5200, q=0.9, peak=0.5), c - 0.47 + 0.11 * k_, pan=(-0.4, 0.4)[k_ % 2], gain=0.07) for k_ in range(4)]; put(boom(0.4, 80, 38), c, gain=0.08)
    elif name == 'darkroom': put(liquid(0.7), c - 0.32, gain=0.08); put(whoosh(0.35, 500, 1500, q=0.8, peak=0.6), c - 0.32, gain=0.06); put(tick(0.06, 1500), c + 0.29, gain=0.14); put(buzz(0.3), c + 0.29, gain=0.03)
    # Kit XII (Phantom v4)
    elif name == 'trackwall': put(whoosh(0.60, 180, 1500, q=0.7, peak=0.5), c - 0.29, pan=0.0, gain=0.16); put(boom(0.45, 70, 32), c, gain=0.12)
    elif name == 'roomturn': put(whoosh(0.62, 300, 2300, q=0.8, peak=0.5), c - 0.30, gain=0.14); put(boom(0.45, 80, 36), c, gain=0.11)
    # Kit XI (Phantom v3)
    elif name == 'evflash': put(shutter(), c - 0.01, gain=0.20); put(whoosh(0.5, 5200, 7800, q=3, peak=0.05), c + 0.03, gain=0.035); put(boom(0.4, 90, 40), c, gain=0.12)
    elif name == 'incision': put(shing(0.6), c - 0.46, pan=0.3, gain=0.09); put(whoosh(0.44, 2600, 4600, q=1.6, peak=0.6), c - 0.44, gain=0.06); put(liquid(0.35), c - 0.04, gain=0.12); put(boom(0.6, 75, 34), c, gain=0.16)
    elif name == 'sheeting': put(crinkle(0.70), c - 0.36, gain=0.16); put(whoosh(0.6, 500, 2600, peak=0.5), c - 0.34, gain=0.08); put(boom(0.4, 80, 36), c, gain=0.10)
    elif name == 'bloodbloom': put(liquid(0.85), c - 0.44, gain=0.12); put(downer(0.8), c - 0.42, gain=0.05); put(heartbeat(), c - 0.02, gain=0.16)
    elif name == 'lightsout': put(tick(0.08, 700), c - 0.25, gain=0.16); put(buzz(0.5), c - 0.12, gain=0.05); put(tick(0.08, 900), c + 0.09, gain=0.14); put(boom(0.5, 60, 30), c + 0.10, gain=0.12)
    elif name == 'evidencewall': put(whoosh(1.1, 900, 220, q=0.7, peak=0.35), c - 1.85, gain=0.09); put(heartbeat(), c - 1.50, gain=0.13); put(shutter(), c - 1.05, pan=0.3, gain=0.07); put(heartbeat(), c - 0.70, gain=0.15); put(whoosh(0.7, 220, 1500, q=0.7, peak=0.9), c - 0.60, gain=0.09)
    # Kit X (Phantom v2)
    elif name == 'xrayscan': put(scanhum(0.72), c - 0.42, pan=-0.2, gain=0.10); put(tick(0.06, 1900), c - 0.42, gain=0.08); put(shutter(), c + 0.26, gain=0.10)
    elif name == 'lampdrop':
        put(lampcreak(0.95), c - 1.02, pan=-0.35, gain=0.055); put(buzz(0.9), c - 0.98, gain=0.03); put(whoosh(0.75, 250, 1900, q=0.7, peak=0.92), c - 0.70, gain=0.12)
        put(shutter(), c, gain=0.16); put(boom(1.1, 60, 28), c, gain=0.22); put(lampcreak(0.5), c + 0.10, pan=0.45, gain=0.04)
    elif name == 'celluloid': put(crackle(0.52), c - 0.30, gain=0.14); put(hiss(0.45), c - 0.18, gain=0.07); put(whoosh(0.4, 300, 1500, q=0.6, peak=0.7), c - 0.24, gain=0.08)
    elif name == 'halftone': put(ratchet(0.24, 7), c - 0.24, gain=0.10); put(clank(0.25), c, gain=0.10); put(boom(0.35, 120, 55), c, gain=0.13)
    elif name == 'tileflip': put(ratchet(0.50, 14), c - 0.22, pan=0.2, gain=0.13); put(whoosh(0.5, 900, 3500, peak=0.5), c - 0.22, gain=0.08)
    elif name == 'bloodrun': put(liquid(0.66), c - 0.34, gain=0.17); put(splat(0.24), c - 0.32, gain=0.13); put(boom(0.4, 85, 38), c, gain=0.10)
    elif name == 'fanblades': put(fanwhirr(0.66), c - 0.35, gain=0.24); put(clank(0.3), c, gain=0.05)
    elif name == 'datamosh': put(glitch(0.40), c - 0.17, gain=0.095); put(boom(0.3, 130, 60), c, gain=0.10)
    elif name == 'steeldoors': put(whoosh(0.18, 200, 1200, q=0.7, peak=0.95), c - 0.17, gain=0.10); put(metalslam(), c, gain=0.30); put(zap(0.2), c + 0.01, gain=0.05); put(whoosh(0.34, 140, 700, q=0.6, peak=0.4), c + 0.10, gain=0.12)
    elif name == 'thermal': put(beep(1450, 0.06), c - 0.25, gain=0.055); put(beep(1450, 0.06), c - 0.15, gain=0.055); put(whoosh(0.45, 200, 1700, q=0.7, peak=0.55), c - 0.22, gain=0.10); put(beep(2100, 0.10), c + 0.10, gain=0.05)
    elif name == 'drum': put(ratchet(0.52, 12), c - 0.27, gain=0.14); put(whoosh(0.5, 500, 4200, peak=0.5), c - 0.26, gain=0.11); put(clank(0.35), c + 0.22, gain=0.09)
    elif name == 'droste': put(whoosh(0.60, 180, 4200, q=0.8, peak=0.6), c - 0.32, gain=0.14); [put(shutter(), c - 0.24 + 0.13 * k_, gain=0.10) for k_ in range(3)]
    elif name == 'mercury': put(liquid(0.55), c - 0.28, gain=0.10); put(chime(0.9, 620), c - 0.08, gain=0.05); put(shing(0.6), c, gain=0.06)
    elif name == 'twist': put(whoosh(0.26, 300, 4500, q=1.0, peak=0.95), c - 0.25, gain=0.13); put(whoosh(0.30, 4500, 300, q=1.0, peak=0.05), c, gain=0.12); put(boom(0.4, 90, 40), c, gain=0.12)
    elif name == 'caseboard2':
        put(whoosh(0.5, 2600, 350, peak=0.3), c - 1.25, gain=0.10); put(tick(0.06, 700), c - 0.90, gain=0.12); put(tick(0.06, 900), c - 0.78, pan=0.4, gain=0.10)
        put(whoosh(0.26, 2400, 3800, q=2.2, peak=0.5), c - 0.70, gain=0.06); put(whoosh(0.45, 300, 3200, peak=0.9), c - 0.30, gain=0.11); put(shutter(), c + 0.12, gain=0.12)
    # Dexter kit IX (Phantom)
    elif name == 'lampswing':
        put(buzz(0.6), c - 1.00, gain=0.02); put(whoosh(0.9, 300, 1200, q=0.6, peak=0.9), c - 0.90, pan=-0.4, gain=0.05)
        put(tick(0.05, 900), c - 0.95, gain=0.04); put(boom(1.0, 55, 26), c, gain=0.14); put(whoosh(0.6, 1200, 300, peak=0.1), c, pan=0.4, gain=0.04)
    elif name == 'lenswipe':
        put(splat(0.18), c - 0.43, gain=0.10); put(whoosh(0.36, 2500, 700, q=0.6, peak=0.4), c - 0.14, pan=0.5, gain=0.06); put(boom(0.4, 80, 36), c, gain=0.07)
    elif name == 'bodybag':
        put(zipper(0.32), c - 0.30, gain=0.10); put(crinkle(0.3), c, gain=0.04); put(boom(0.5, 70, 32), c, gain=0.09)
    elif name == 'phantom':
        put(downer(0.40), c - 0.40, gain=0.03); put(wind(0.6), c - 0.30, gain=0.04); put(shing(0.6), c + 0.02, gain=0.04); put(boom(0.7, 55, 26), c, gain=0.12)
    elif name == 'caseboard':
        put(whoosh(0.40, 2500, 400, peak=0.3), c - 0.92, gain=0.05); put(clank(0.15), c - 0.70, gain=0.03)
        put(whoosh(0.45, 400, 3000, peak=0.8), c - 0.40, pan=0.3, gain=0.05); put(tick(0.05, 1500), c - 0.10, gain=0.03)
    # Dexter kit V (the kill ritual)
    elif name == 'saw':
        put(sawwhine(0.44), c - 0.42, gain=0.05); put(crackle(0.4), c - 0.30, gain=0.03)
        put(boom(0.9, 70, 30), c, gain=0.16); put(splat(0.1), c, gain=0.06)
    elif name == 'ziptie':
        for tc_ in (c - 0.30, c - 0.20, c - 0.10): put(zipper(0.06), tc_, gain=0.08)
        put(shing(0.3), c - 0.02, gain=0.04); put(boom(0.3, 110, 50), c, gain=0.08)
    elif name == 'toolroll':
        put(whoosh(0.35, 400, 2500, peak=0.4), c - 0.46, gain=0.06); put(clank(0.4), c - 0.18, gain=0.05)
        put(shimmer(0.3), c - 0.24, gain=0.03); put(whoosh(0.4, 300, 4000, peak=0.9), c - 0.06, gain=0.06)
    elif name == 'fingerprint':
        put(boom(0.25, 150, 60), c - 0.26, gain=0.08); put(whoosh(0.5, 200, 3000, q=0.7, peak=0.9), c - 0.10, gain=0.06)
    elif name == 'bag2':
        put(crinkle(0.45), c - 0.45, gain=0.07); put(rip(0.25), c, gain=0.09); put(boom(0.35, 90, 40), c, gain=0.09)
    elif name == 'projector':
        put(tick(0.04, 1200), c - 0.30, gain=0.06); put(buzz(0.3), c - 0.05, gain=0.03); put(tick(0.06, 900), c - 0.05, gain=0.07)
    elif name == 'click':
        put(tick(0.05, 800), c - 0.06, gain=0.09); put(tick(0.04, 1400), c, gain=0.07)
    elif name == 'lightsup':
        put(boom(0.4, 100, 45), c, gain=0.10); put(tick(0.04, 1800), c, gain=0.06)
    elif name == 'flatline':
        put(beep(1000, 0.55), c - 0.30, gain=0.035); put(boom(0.5, 80, 35), c, gain=0.12)
    elif name == 'frost':
        put(crinkle(0.6), c - 0.90, gain=0.04); put(shimmer(0.6), c - 0.60, gain=0.04); put(squeak(0.3), c - 0.14, gain=0.05)
    elif name == 'target':
        put(whoosh(0.25, 300, 2200, peak=0.85), c - 0.52, gain=0.05)
        for tp in (c - HALF, c - HALF / 2, c):
            put(pop_burst(0.2), tp, gain=0.12); put(boom(0.25, 140, 55), tp, gain=0.07); put(rip(0.07), tp + 0.01, gain=0.03)
        put(whoosh(0.35, 2500, 300, peak=0.2), c + 0.05, gain=0.05)
    elif name == 'spray':
        put(hiss(0.16), c - 0.40, pan=-0.3, gain=0.05); put(hiss(0.16), c - 0.22, pan=0.3, gain=0.05); put(boom(0.35, 100, 45), c, gain=0.09)
    elif name == 'vinyl':
        a_ = c - 0.85; put(crackle(0.5), a_ + 0.26, gain=0.03); put(boom(0.15, 120, 60), a_ + 0.48, gain=0.06)
        put(whoosh(0.09, 2500, 500, q=3, peak=0.5, sweep_pan=False), a_ + 0.48, gain=0.08); put(whoosh(0.11, 500, 3000, q=3, peak=0.5, sweep_pan=False), a_ + 0.57, gain=0.08)
        put(whoosh(0.25, 400, 4000, peak=0.9), c - 0.15, gain=0.06)


for s in SHOTS:                                                   # Kit XIII lead-ins
    if 'setup2' not in s.get('fx', ()): continue
    c, o_ = s['end'], s.get('out')
    if o_ == 'headlights': put(whoosh(0.4, 200, 700, q=0.8, peak=0.5), 0.10, gain=0.05)
    elif o_ == 'slats': put(ratchet(0.3, 6), c - 0.85, gain=0.03)
    elif o_ == 'lampdrop': put(crackle(1.2), c - 1.7, gain=0.05)
    elif o_ == 'knifeshadow': put(shing(0.9), c - 1.05, pan=0.5, gain=0.04)
    elif o_ == 'doorlight': put(lampcreak(0.5), c - 0.80, pan=0.5, gain=0.05)
    elif o_ == 'roomturn': put(tick(0.06, 1700), c - 0.88, gain=0.09)
    elif o_ == 'trackwall': [put(whoosh(0.22, 160, 420, q=0.9, peak=0.5), c - 1.1 + 0.2 * k_, gain=0.05) for k_ in range(5)]
    elif o_ == 'evflash': put(shutter(), c - 0.59, pan=-0.4, gain=0.08); put(shutter(), c - 0.31, pan=0.4, gain=0.10)
    elif o_ == 'dustprint': put(shimmer(0.5), c - 0.75, gain=0.025)
    elif o_ == 'darkroom': put(tick(0.07, 1100), c - 0.99, gain=0.14); put(buzz(0.6), c - 0.97, gain=0.035)

for s in SHOTS:                                                   # the set-up graphics have their own small sounds
    if 'setup' not in s.get('fx', ()) and not ('setup2' in s.get('fx', ()) and s.get('out') not in ('evflash', 'incision')): continue
    c, o_ = s['end'], s.get('out')
    if o_ == 'evflash': put(tick(0.05, 2600), c - 0.27, gain=0.09); put(tick(0.05, 2600), c - 0.19, gain=0.09); put(whoosh(0.4, 900, 1500, q=4, peak=0.5, sweep_pan=False), c - 0.80, gain=0.02)
    elif o_ == 'incision': [put(tick(0.03, 1300), c - 1.03 + 0.075 * k_, pan=0.2, gain=0.045) for k_ in range(7)]
    elif o_ == 'bodybag': put(zipper(0.45), c - 0.93, gain=0.07)
    elif o_ == 'bloodrun': put(liquid(0.7), c - 0.95, gain=0.05)
    elif o_ == 'sheeting': put(crinkle(0.55), c - 0.95, pan=0.6, gain=0.06)
    elif o_ == 'bloodbloom': put(pluck(330, 0.4), c - 0.62, gain=0.10); put(splat(0.1), c - 0.62, gain=0.05)
    elif o_ == 'phantom': put(wind(0.9), c - 1.05, gain=0.05)
    elif o_ == 'lightsout': put(buzz(0.65), c - 0.68, gain=0.06)
    elif o_ == 'evidencewall': put(whoosh(0.40, 2100, 3600, q=2.2, peak=0.5), c - 2.40, gain=0.07)

for i, s in enumerate(SHOTS):
    o = s.get('out_opts', {}); name = s.get('out', 'cut'); c = CUTS[i + 1]
    sfx_for(name, c, o, up=math.cos(math.radians(o.get('ang', -38))) > 0)
    _hs = sorted(GRID0 + k_ * HALF for k_ in globals().get('KICKS', []) + globals().get('SNARES', []))
    _hits_in = [x for x in _hs if s['start'] + 0.12 <= x <= s['end'] - 0.15]
    for fxn in s.get('fx', ()):
        if fxn.startswith('stamp:'):
            t0 = _hits_in[0] if _hits_in else s['start'] + 0.25
            put(boom(0.25, 160, 60), t0, gain=0.10); put(splat(0.05), t0, gain=0.06)
        elif fxn == 'markers':
            for k_, t0 in enumerate((_hits_in or [s['start'] + 0.2])[:3]): put(tick(0.06, 1700 + 200 * k_), t0, pan=-0.5 + 0.5 * k_, gain=0.05)
        elif fxn == 'ekg':
            for t0 in _hits_in:
                if s.get('out') != 'flatline' or t0 < s['end'] - 0.30: put(beep(1000, 0.07), t0, gain=0.03)
        elif fxn == 'idbox':
            t0 = (_hits_in or [s['start'] + 0.1])[0]; put(tick(0.08, 2900), t0, gain=0.05)
            for k_ in range(8): put(tick(0.02, 4200), t0 + 0.13 + 0.03 * k_, gain=0.015)
    if 'crackle_blue' in s.get('fx', ()): put(zap(s['end'] - s['start']), s['start'], gain=0.03)
    if 'crackle_build' in s.get('fx', ()): put(zap(s['end'] - s['start']), s['start'], gain=0.035)
    if 'streaks' in s.get('fx', ()): put(shimmer(0.62), s['end'] - 0.62, pan=0.3, gain=0.030)
    if 'punch' in s and i > 0:
        big = s['punch'].get('z', 1.22) > 1.18
        put(boom(0.5, 80, 42) if big else boom(0.4, 70, 40), s['start'], gain=0.14 if big else 0.10)

for line in globals().get('TEXT', []):
    for w in line['words']:
        tin, kind = w[0], w[2]
        if kind in ('pop', 'slide'): put(tick(0.07, 2200 if kind == 'pop' else 1800), tin, pan=0.1, gain=0.035)
        elif kind == 'forever': put(shimmer(0.9), tin, pan=0.2, gain=0.03)
        elif kind == 'glitch': put(zap(0.2), tin, gain=0.04)
        elif kind == 'impact': put(boom(0.6, 90, 40), tin, gain=0.045)   # usually stacks with a transition hit on the drop

for st in globals().get('SLASH', []): put(shing(0.35), GRID0 + st * HALF, pan=0.3 if st % 4 else -0.3, gain=0.075); put(whoosh(0.12, 1500, 6000, peak=0.4), GRID0 + st * HALF - 0.03, gain=0.06)
for tb in globals().get('HEARTBEAT', []): put(heartbeat(), tb, gain=0.16)
fx *= globals().get('SFX_GAIN', 1.0)
if globals().get('DUCK', 0):                                      # the music dips a little under the loud effects
    n_ = int(0.02 * SR); e_ = np.sqrt(sg.lfilter(np.ones(n_) / n_, 1, (fx ** 2).mean(1))); e_ = sg.lfilter([0.0004], [1, -0.9996], np.minimum(1, e_ / 0.10))
    music = music * (1 - DUCK * np.minimum(1, e_ * 1.6))[:, None]
mix = music + fx
fade = int(0.008 * SR); ramp = np.linspace(0, 1, fade)[:, None]
mix[:fade] *= ramp; mix[-fade:] *= ramp[::-1]
pk = np.abs(mix).max()
if pk > 0.97: mix *= 0.97 / pk
import os; os.makedirs('out', exist_ok=True)
sf.write('out/audio.wav', mix.astype(np.float32), SR)
sf.write('out/sfx_only.wav', fx.astype(np.float32), SR)
print('music peak %.2f  sfx peak %.3f  mix peak %.2f  sfx rms/music rms %.3f' % (np.abs(music).max(), np.abs(fx).max(), np.abs(mix).max(), np.sqrt((fx ** 2).mean()) / np.sqrt((music ** 2).mean())))

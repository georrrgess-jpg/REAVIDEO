"""Dexter x "Phantom" v5. The user on v4: dislikes the surgeon's lines and the camera focus brackets; add more graphics and
transitions. Both are gone (and the scalpel line with them); 17 shots, every cut now has a different transition and its own
lead-in graphic. New: headlights, slats, knifeshadow, doorlight, dustprint, darkroom. No upscaling.
Build: bash ../../edit/build.sh .
"""
W, H, FPS = 1080, 1920, 60
PK = '../../media/scenepacks/'
S1, A2, B2, C4, D = (PK + n + '.mp4' for n in ('dexter_s1', 'dexter_s2_a', 'dexter_s2_b', 'dexter_s4', 'dexter_mix_1440p'))
SCENEPACK = D
SONG = '../../media/phantom.mp3'
SONG_OFFSET = 10.906
GRID0, HALF = 0.0, 0.214286
FIRST_CUT = 4
TAIL = 20.572 - (95 * 0.214286 + 0.077)         # exactly 96 eighths
PRE, POST = 0.60, 0.50
KICKS = [16, 26, 32, 42, 48, 58, 64, 74, 80, 90]
SNARES = []
SLASH, GHOST = [], []
SILENT, SILENT_LEN = [30, 46, 62, 78], 2        # the 808's silences: the light flickers
HEARTBEAT = [0.0, 0.857, 1.714, 2.571]
SFX_GAIN, DUCK = 1.35, 0.26
MBLUR, MBLUR_N = True, 4
BUMP, BUMP_KICKS, BUMP_DECAY = 0.022, [16, 26, 32, 42, 48, 58, 64, 74, 80, 90], 0.12
LETTERBOX = dict(h=0.075, open=[(98, 99)], close=[])
LOOK = True                                     # shared split-tone and halation

NOIR = dict(con=1.14, tint=(1.03, 0.98, 0.98))
def g(sat, gain, **kw): return dict(NOIR, sat=sat, rk=1.0, gain=gain, **kw)
X = ['cam', 'motes', 'bump', 'setup2', 'flicker']

SHOTS = [
 dict(name='night_drive', out='headlights', out_opts={}, fx=X, pack=S1, src=316.60, x=0.50, push=(1.00, 1.03), cam=(-3, 0, 1.1, -1.2, 3, -1, 1.2, 0.6), **g(0.48, 1.55)),
 dict(name='night_close', beats=4, hold=4, out='slats', out_opts={}, fx=X, pack=A2, src=190.60, x=0.50, push=(1.00, 1.03), cam=(3, 0, 1.08, 1.0, -3, 0, 1.12, 0), **g(0.48, 1.45)),
 dict(name='flame', beats=8, hold=8, out='lampdrop', out_opts={}, fx=X, pack=S1, src=222.40, x=0.50, push=(1.00, 1.03), cam=(3, 2, 1.08, 0, -1, -1, 1.18, 1.0), **g(0.48, 1.20)),
 dict(name='upside', beats=6, hold=6, out='knifeshadow', out_opts={}, fx=X, pack=S1, src=329.20, x=0.50, push=(1.00, 1.03), cam=(0, -3, 1.16, -3, 0, 2, 1.08, 2), **g(0.48, 1.35)),
 dict(name='shadow_look', beats=4, hold=4, out='doorlight', out_opts={}, fx=X, pack=D, src=212.15, x=0.50, push=(1.00, 1.03), cam=(-2, 1, 1.08, 0, 3, 0, 1.12, 0), **g(0.50, 1.05)),
 dict(name='turn', beats=6, hold=6, out='bodybag', out_opts={}, fx=X, pack=S1, src=355.50, x=0.50, push=(1.00, 1.03), cam=(-4, 0, 1.12, 0, 3, 0, 1.12, 0.8), **g(0.48, 1.15)),
 dict(name='red_face', beats=4, hold=4, out='roomturn', out_opts={}, fx=X + ['passenger'], pack=B2, src=205.80, x=0.50, push=(1.00, 1.03), cam=(-1, 1, 1.16, -1.5, 3, 0, 1.08, 0), **g(0.52, 1.25)),
 dict(name='ring', beats=6, hold=6, out='bloodrun', out_opts={}, fx=X, pack=C4, src=24.65, x=0.50, push=(1.00, 1.03), cam=(-4, 2, 1.12, 0, 2, -2, 1.16, 0), **g(0.48, 1.10)),
 dict(name='night_face', beats=6, hold=6, out='phantom', out_opts={}, fx=X, pack=D, src=103.00, x=0.50, push=(1.00, 1.03), cam=(3, 0, 1.08, 1.5, -2, 0, 1.2, -1), **g(0.48, 1.40)),
 dict(name='hood', beats=6, hold=6, out='trackwall', out_opts={'ax': 1}, fx=X, pack=B2, src=188.05, x=0.50, push=(1.00, 1.03), cam=(0, -3, 1.12, 0, 0, 3, 1.14, 0), **g(0.45, 0.88)),
 dict(name='stare', beats=4, hold=4, out='evflash', out_opts={}, fx=X, pack=D, src=57.30, x=0.50, push=(1.00, 1.03), cam=(0, -3, 1.08, 0, 0, 1, 1.18, 0), **g(0.48, 1.05)),
 dict(name='aim', beats=6, hold=6, out='sheeting', out_opts={}, fx=X, pack=B2, src=375.40, frame='wide', x=0.36, push=(1.00, 1.03), cam=(-4, 0, 1.12, -1, 3, 0, 1.12, 0.5), **g(0.48, 1.00)),
 dict(name='amber', beats=4, hold=4, out='dustprint', out_opts={}, fx=X, pack=A2, src=236.40, x=0.50, push=(1.00, 1.03), cam=(3, 0, 1.1, 0, -3, 0, 1.12, 0), **g(0.48, 1.10)),
 dict(name='goggles', beats=6, hold=6, out='bloodbloom', out_opts={}, fx=X, pack=D, src=106.30, x=0.50, push=(1.00, 1.03), cam=(-3, 1, 1.1, 0, 0, 0, 1.18, -1.5), **g(0.52, 0.90)),
 dict(name='low_key', beats=6, hold=6, out='darkroom', out_opts={}, fx=X, pack=B2, src=323.80, x=0.50, push=(1.00, 1.03), cam=(0, 3, 1.08, 2, -3, -1, 1.18, 0), **g(0.48, 1.30)),
 dict(name='blue_stare', beats=4, hold=4, out='lightsout', out_opts={}, fx=X, pack=S1, src=290.95, x=0.50, push=(1.00, 1.03), cam=(-3, 0, 1.1, 0, 1, 0, 1.18, 0), **g(0.46, 1.00)),
 dict(name='last_look', beats=11, hold=11, out='evidencewall', out_opts={}, fx=X, pack=D, src=391.10, x=0.50, push=(1.00, 1.03), cam=(0, 1, 1.06, 0, 0, 0, 1.06, 0), **g(0.50, 1.25)),
]
for s in SHOTS: s.setdefault('z', 1.0); s.setdefault('frame', 'auto')
TEXT = []

from timing import build_cuts
CUTS, DUR = build_cuts(SHOTS, GRID0, HALF, FIRST_CUT, TAIL)
for i, s in enumerate(SHOTS):
    s['start'], s['end'] = CUTS[i], CUTS[i + 1]

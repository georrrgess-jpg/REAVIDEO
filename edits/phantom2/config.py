"""Dexter x "Phantom" (EsDeeKid & Rico Ace) v2: the remake. 0:10.906-0:31.478, 20.57 s.

The user on v1: "remake the edit but with more transitions and graphics and just better overall", plus sound effects.
Cut on the eighth-note grid (0.2143 s) from the drum pattern: every bar has a kick on 1, a second kick on eighth 10, and
the 808 drops out on eighths 14-15. 17 shots (v1: 11), a different transition on every one of the 16 cuts and no plain
cuts; knife-cut hits on the second kick, red outline hits on snares, lamp flicker on the silences; four-sample motion
blur; louder, purpose-made sound effects with the music ducked slightly under them. Plain 720p extract, no upscaling.
Build: bash ../../edit/build.sh .
"""
W, H, FPS = 1080, 1920, 60
PK = '../../media/scenepacks/'
S1, B2, C4, D = (PK + n + '.mp4' for n in ('dexter_s1', 'dexter_s2_b', 'dexter_s4', 'dexter_mix_1440p'))
SCENEPACK = D
SONG = '../../media/phantom.mp3'
SONG_OFFSET = 10.906
GRID0, HALF = 0.0, 0.214286
FIRST_CUT = 8
TAIL = 20.572 - (95 * 0.214286 + 0.077)         # exactly 96 eighths
PRE, POST = 0.60, 0.50
KICKS = [16, 26, 32, 42, 48, 58, 64, 74, 80, 90]
SNARES = []
SLASH = [29, 39, 61, 71, 87]                    # knife-cut hits
GHOST = [19, 35, 51, 67, 77, 83]            # red outline hits
SILENT, SILENT_LEN = [30, 46, 62, 78], 2        # the 808's silences: the light flickers
HEARTBEAT = [0.0, 0.857, 1.714]
SFX_GAIN, DUCK = 1.35, 0.26
MBLUR, MBLUR_N = True, 4
BUMP, BUMP_KICKS, BUMP_DECAY = 0.035, [16, 26, 32, 42, 48, 58, 64, 74, 80, 90], 0.12
LETTERBOX = dict(h=0.09, open=[(3.30, 3.58)], close=[(20.20, 20.57)])

NOIR = dict(con=1.14, tint=(1.03, 0.98, 0.98))
def g(sat, gain, **kw): return dict(NOIR, sat=sat, rk=1.0, gain=gain, **kw)
X = ['bump', 'ghosthit', 'slash', 'flicker']

SHOTS = [
 dict(name='dark_smirk', out='xrayscan', fx=['bump'], pack=D, src=32.80, x=0.50, push=(1.00, 1.05), **g(0.55, 2.00)),
 dict(name='flame', beats=8, hold=8, out='lampdrop', fx=['bump'], pack=D, src=60.90, x=0.50, push=(1.00, 1.07), **g(0.60, 1.25)),
 dict(name='upside', beats=6, out='celluloid', fx=X, pack=S1, src=329.20, x=0.50, push=(1.06, 1.00), **g(0.50, 1.35)),              # the drop
 dict(name='grin', beats=4, out='halftone', fx=X, pack=D, src=38.10, x=0.50, push=(1.00, 1.05), **g(0.55, 0.95)),
 dict(name='turn', beats=6, out='bodybag', fx=X, pack=S1, src=355.50, x=0.50, push=(1.00, 1.05), **g(0.55, 1.15)),
 dict(name='red_face', beats=4, out='tileflip', fx=X, pack=B2, src=205.80, x=0.50, push=(1.05, 1.00), **g(0.62, 1.25)),
 dict(name='ring', beats=6, out='bloodrun', fx=X, pack=C4, src=24.65, x=0.50, push=(1.00, 1.06), **g(0.55, 1.10)),
 dict(name='night_face', beats=6, out='phantom', fx=X, pack=D, src=103.00, x=0.50, push=(1.00, 1.05), **g(0.55, 1.40)),
 dict(name='hood', beats=6, out='fanblades', fx=X, pack=B2, src=188.05, x=0.50, push=(1.00, 1.06), **g(0.45, 0.88)),
 dict(name='stare', beats=4, out='datamosh', fx=X, pack=D, src=57.30, x=0.50, push=(1.05, 1.00), **g(0.55, 1.05)),
 dict(name='aim', beats=6, out='steeldoors', fx=X, pack=B2, src=375.40, x=0.42, push=(1.00, 1.05), **g(0.55, 1.00)),
 dict(name='look_up', beats=4, out='thermal', fx=X, pack=S1, src=386.55, x=0.50, push=(1.00, 1.05), **g(0.50, 1.50)),
 dict(name='goggles', beats=6, out='drum', fx=X, pack=D, src=106.30, x=0.50, push=(1.00, 1.05), **g(0.60, 0.92)),
 dict(name='low_key', beats=6, out='droste', fx=X, pack=B2, src=323.80, x=0.50, push=(1.00, 1.05), **g(0.55, 1.30)),
 dict(name='close', beats=4, out='mercury', fx=X, pack=D, src=247.95, x=0.50, push=(1.00, 1.05), **g(0.55, 1.45)),
 dict(name='chain', beats=4, out='twist', fx=X, pack=D, src=272.80, x=0.50, push=(1.05, 1.00), **g(0.55, 1.10)),
 dict(name='dark_look', beats=7, hold=7, out='caseboard2', fx=X, pack=D, src=159.60, x=0.50, push=(1.00, 1.04), **g(0.55, 1.15)),
]
for s in SHOTS: s.setdefault('z', 1.0); s.setdefault('frame', 'auto')
TEXT = []

from timing import build_cuts
CUTS, DUR = build_cuts(SHOTS, GRID0, HALF, FIRST_CUT, TAIL)
for i, s in enumerate(SHOTS):
    s['start'], s['end'] = CUTS[i], CUTS[i + 1]

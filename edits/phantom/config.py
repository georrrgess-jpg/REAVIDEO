"""Dexter x "Phantom" (EsDeeKid & Rico Ace): THE KILL ROOM. The hush into the drop, 0:10.906-0:31.478.

A 140 BPM drill beat (sections.py counts it half-time at 70): 6 of its bars = 48 steps of 0.4286 s = 20.57 s. One
bar of hush (no 808), the drop on step 8 (3.43 s), then each bar the 808 runs four steps, dips, hits twice and goes
SILENT for a step (15, 23, 31, 39, 47) -- the edit is cut on that pattern (5-3 slots) and the silences belong to the
kill room's light. The vocals are ad-libs (Whisper finds only "Okay" on the drop), so no lyric text.
Built from the Dexter standard (edits/perfect_girl) with an all-new kit (kit IX, Dexter as the phantom):
the drop is the kill-room lamp swinging through the dark (its pool of light lights him and opens onto the next shot);
on every silent step the lamp flickers; blood hits the camera lens on a silence and a white cloth wipes it clean
(his clean-up) onto the next shot; a body-bag zipper runs down the frame and the picture parts like the bag; the
phantom (the shadows swallow the frame, the next shot returns highlights first, the blood slide catching the light before his face);
a red Dark Passenger outline on the red-lit shot; and the loop: his case board, every shot of the edit pinned on cork
and joined by red string, the camera rolling along the string from the last photo to the first.
Look: dark noir grade, reds kept, letterbox over the hush that opens on the drop and closes for the loop seam, soft
bumps on the bar kicks, motion blur in every transition. Plain 720p extract (no AI upscaling).
Build: bash ../../edit/build.sh .
"""
W, H, FPS = 1080, 1920, 60
PK = '../../media/scenepacks/'
S1, B2, C4, D = (PK + n + '.mp4' for n in ('dexter_s1', 'dexter_s2_b', 'dexter_s4', 'dexter_mix_1440p'))
SCENEPACK = D
SONG = '../../media/phantom.mp3'
SONG_OFFSET = 10.906
GRID0, HALF = 0.0, 0.42857
FIRST_CUT = 8
TAIL = 20.572 - (47 * 0.42857 + 0.077)          # exactly 48 steps
PRE, POST = 0.60, 0.50
KICKS = [8, 13, 16, 21, 24, 29, 32, 37, 40, 45]
SNARES = [11, 19, 27, 35, 43]
SILENT = [15, 23, 31, 39, 47]                    # the 808's silent steps: the lamp flickers
MBLUR = True
BUMP, BUMP_KICKS, BUMP_DECAY = 0.025, [8, 16, 24, 32, 40], 0.13
LETTERBOX = dict(h=0.09, open=[(3.30, 3.58)], close=[(20.15, 20.57)])

NOIR = dict(con=1.16, tint=(1.03, 0.98, 0.98))                 # dark noir, a little cold in the shadows; reds kept
def g(sat, gain, **kw): return dict(NOIR, sat=sat, rk=1.0, gain=gain, **kw)

SHOTS = [
 dict(name='dark_smirk', out='lampswing', fx=['bump'],                          pack=D,  src=32.70,  x=0.50, push=(1.00, 1.06), **g(0.55, 2.00)),   # smirk in the dark (the lamp swings in)
 dict(name='upside_lamp', beats=5, out='cut', fx=['bump'],                       pack=B2, src=101.50, x=0.50, push=(1.00, 1.05), **g(0.50, 1.10)),   # upside down under a cold lamp
 dict(name='blood_smile', beats=3, out='lenswipe', punch={'z': 1.12, 'flash': 0.06}, fx=['bump'], pack=D, src=38.00, x=0.50, push=(1.00, 1.04), **g(0.55, 1.00)),   # the bloodied smile
 dict(name='light_strip', beats=5, out='cut', fx=['bump'],                       pack=D,  src=100.00, x=0.50, push=(1.00, 1.05), **g(0.55, 1.30)),   # in the dark by a strip of light
 dict(name='intense', beats=3, out='bodybag', fx=['bump', 'flicker'],             pack=D,  src=57.30,  x=0.50, push=(1.00, 1.04), **g(0.55, 1.05)),
 dict(name='red_face', beats=5, out='cut', fx=['bump', 'passenger'],             pack=B2, src=205.80, x=0.50, push=(1.00, 1.05), **g(0.60, 1.30)),   # red-lit: the Dark Passenger
 dict(name='intense2', beats=3, out='phantom', punch={'z': 1.12, 'flash': 0.06}, fx=['bump', 'flicker'], pack=D, src=272.80, x=0.50, push=(1.00, 1.04), **g(0.55, 1.10)),
 dict(name='slide', beats=5, out='cut', fx=['bump'],                             pack=C4, src=226.85, x=0.50, push=(1.00, 1.05), **g(0.55, 1.60)),   # a blood slide held up to the light
 dict(name='night_face', beats=3, out='cut', fx=['bump', 'flicker'],             pack=D,  src=103.00, x=0.50, push=(1.00, 1.04), **g(0.55, 1.35)),   # night, cold light on his face
 dict(name='low_key', beats=5, out='cut', fx=['bump'],                           pack=B2, src=323.70, x=0.50, push=(1.00, 1.05), **g(0.55, 1.25)),
 dict(name='dark_look', beats=2, out='caseboard', fx=['bump', 'flicker'],        pack=D,  src=159.60, x=0.50, push=(1.00, 1.04), **g(0.55, 1.15)),   # into the case board
]
for s in SHOTS: s.setdefault('z', 1.0); s.setdefault('frame', 'auto')
TEXT = []

from timing import build_cuts
CUTS, DUR = build_cuts(SHOTS, GRID0, HALF, FIRST_CUT, TAIL)
for i, s in enumerate(SHOTS):
    s['start'], s['end'] = CUTS[i], CUTS[i + 1]

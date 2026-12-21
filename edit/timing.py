"""Turns the half-beat plan into cut times.

Hard cuts, blurs, whips and punch-ins sit exactly on the grid point. Wipes are placed slightly
late (SHIFT) so the motion starts on the beat and lands just after it, as in the reference.
"""
SHIFT = {'newspaper': 0.0, 'badge': 0.0, 'slidebox': 0.077, 'photo': 0.0, 'casefile': 0.0, 'strings': 0.0, 'bag': 0.0, 'crown': 0.0, 'bloodwater': 0.0, 'blinds': 0.0, 'rewind': 0.077, 'kaleido': 0.0, 'tape': 0.0, 'rorschach': 0.0, 'mirror': 0.0, 'clock': 0.077, 'sunburst': 0.0, 'clouds': 0.0, 'runby': 0.0, 'ink': 0.0, 'orange': 0.0, 'slices': 0.0, 'syringe': 0.0, 'glass': 0.13, 'slidewipe': 0.035, 'blood': -0.038, 'iris': 0.077, 'confetti': 0.05, 'plastic': 0.05, 'emblem': 0.0, 'strike': 0.0, 'tunnel': 0.077, 'boltsplit': 0.077, 'vinyl': 0.077, 'sub': 0.0, 'ducttape': 0.0, 'mugshot': 0.0, 'xslash': 0.0, 'cuffs': 0.0, 'luminol': 0.0, 'rollup': 0.0, 'bulb': 0.0, 'spray': 0.0, 'target': 0.0, 'frost': 0.077, 'saw': 0.0, 'ziptie': 0.0, 'toolroll': 0.0, 'fingerprint': 0.0, 'bag2': 0.0, 'projector': 0.0, 'click': 0.0, 'lightsup': 0.0, 'flatline': 0.0, 'mirror': 0.077, 'pass': 0.0, 'outrun': 0.0, 'window': 0.0, 'streetlights': 0.0, 'wiper': 0.0, 'sunwindow': 0.0, 'mirror2': 0.0, 'flaps': 0.0, 'shades': 0.077, 'neontrace': 0.0, 'rackfocus': 0.0, 'tear': 0.0, 'tee': 0.0, 'drain': 0.0, 'lensdrop': 0.0, 'castoff': 0.0, 'bleed': 0.0, 'splatburst': 0.0, 'trophy': 0.0, 'filmstrip': 0.0, 'lighttrails': 0.0, 'panes': 0.0, 'codepage': 0.0, 'eyedive': 0.0, 'glove': 0.0, 'carve': 0.0, 'accel': 0.0, 'tornado': 0.0, 'flashtime': 0.0, 'ringpop': 0.0, 'breach': 0.077, 'mirage': 0.0, 'trailbolt': 0.0, 'disperse': 0.0, 'remnants': 0.0, 'struck': 0.077, 'phaseslice': 0.0, 'whiploop': 0.0, 'emblemmatch': 0.0, 'warp': 0.0, 'flashpaper': 0.0, 'memories': 0.077, 'memories3d': 0.077, 'memories5': 0.077, 'memtunnel': 0.077, 'zoomthru': 0.0, 'speedramp': 0.0, 'speedpass': 0.0, 'emblemflare': 0.0, 'emblempull': 0.0, 'redmatch': 0.0, 'futurepaper': 0.0, 'boltiris': 0.0, 'prism': 0.0, 'slab': 0.0, 'triptych': 0.0, 'chromasnap': 0.0, 'title': 0.0, 'cortex': 0.077, 'cortex2': 0.077, 'stutter': 0.0, 'shear': 0.0, 'flare': 0.0, 'collage': 0.0, 'echowhip': 0.0, 'burn': 0.0, 'flip': 0.0, 'greyshock': 0.0, 'strips': 0.0, 'emblemlock': 0.0, 'prismglass': 0.0, 'emblemtrace': 0.0, 'eyematch': 0.0, 'eyeportal': 0.0, 'flowwhip': 0.0, 'boltfollow': 0.0, 'timestop': 0.0, 'timerewind': 0.077, 'lampswing': 0.0, 'lenswipe': 0.0, 'bodybag': 0.0, 'phantom': 0.0, 'caseboard': 0.077, 'caseboard2': 0.077, 'evidencewall': 0.077, 'trackwall': 0.0, 'roomturn': 0.0, 'headlights': 0.0, 'slats': 0.0, 'knifeshadow': 0.0, 'doorlight': 0.0, 'dustprint': 0.0, 'darkroom': 0.0}
LONG_HOLD = 6


def build_cuts(shots, grid0, half, first_cut, tail):
    empty = [('%d (%s)' % (i, s['name'])) for i, s in enumerate(shots) if s.get('src') is None]
    if empty: raise ValueError('choose a clip (src=...) for slot ' + ', '.join(empty))
    k = first_cut; cuts = [0.0]
    for i, s in enumerate(shots):
        if i > 0:
            b = s.get('beats')
            if b is None: raise ValueError('shot %d (%s) needs beats=' % (i, s['name']))
            if not 2 <= b <= s.get('hold', LONG_HOLD): raise ValueError('shot %d (%s): beats=%d, use 2-4 (one 5-6 hold)' % (i, s['name'], b))
            k += b
        cuts.append(grid0 + k * half + SHIFT.get(s.get('out'), 0.0))
    holds = [s['name'] for s in shots[1:] if s.get('beats', 0) > 4]
    if len(holds) > 1: print('warning: more than one long hold:', holds)
    return cuts, cuts[-1] + tail

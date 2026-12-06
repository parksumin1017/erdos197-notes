"""Effective (rounded) cell bounds, exactly as the prover builds its rays (fanprove3.run):
every bound z enters a ray as round(2*scale*z), so the proved open region uses eff(z) = round(2*scale*z)/(2*scale).
Python's round (banker's rounding) is used, identical to the prover's.
Scales used: fanadapt.py used scale 1000 and left bound max(a, 0.001) when a < 0.05, else 200; every later
generator (holefill, tilefill, patchfill, bandfill, lastcell, asymfill, stallpatch, adaptfill) used 200.
State files do not record the generator, so for a cell with a < 0.05 and unknown scale we take the
INTERSECTION of both possible effective boxes (sound: a subset of what was proved, whichever scale was used).
All coverage decisions must go through eff_cell(); check_report() is the self-check (warns on nominal != eff)."""
import sys
def eff(z, s): return round(round(2 * s * z) / (2 * s), 9)
STATS = {'cells': 0, 'changed': 0, 'dropped': 0, 'max_shift': 0.0}
def eff_cell(cell, scale=None):
    a, b, c, d, fr = cell
    cands = [scale] if scale else ([200] if a >= 0.05 else [200, 1000])
    boxes = []
    for s in cands:
        aa = max(a, 0.001) if (s == 1000 and not scale) else a
        boxes.append((eff(aa, s), eff(b, s), eff(c, s), eff(d, s)))
    A = max(bx[0] for bx in boxes); B = min(bx[1] for bx in boxes)
    C = max(bx[2] for bx in boxes); D = min(bx[3] for bx in boxes)
    if fr == 'q': A = 0.0          # free q: 0 <= x < B
    if fr is True: C = 0.0         # free g: 0 <= y < D
    STATS['cells'] += 1
    shift = max(abs(A - (0.0 if fr == 'q' else a)), abs(B - b), abs(C - (0.0 if fr is True else c)), abs(D - d))
    if shift > 1e-12: STATS['changed'] += 1; STATS['max_shift'] = max(STATS['max_shift'], shift)
    if A >= B or (fr is not True and C >= D): STATS['dropped'] += 1; return None
    return [A, B, C, D, fr]
def check_report(stream=sys.stderr):
    print(f"[effround self-check] cells {STATS['cells']}, nominal!=eff {STATS['changed']} "
          f"(max shift {STATS['max_shift']:.6f}), dropped as empty {STATS['dropped']}", file=stream)
    if STATS['changed']: print('[effround self-check] WARNING: nominal and effective bounds differ; coverage uses effective bounds', file=stream)

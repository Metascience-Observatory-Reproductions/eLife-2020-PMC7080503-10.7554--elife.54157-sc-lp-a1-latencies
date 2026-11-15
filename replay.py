"""Regenerate the 'Response latency to 60 dB noise (ms)' columns (SC, LP, A1) of
elife-54157-fig4-data1.xlsx (sheet 'Figure 4', cells I3:K16) of eLife 2020;9:e54157 with NumPy only.

The stream is NumPy's legacy Mersenne Twister seeded with 5489 (np.random.RandomState(5489)),
whose random_sample() doubles are MATLAB's default rand stream (rng('default')).

  SC (I3:I16)  = 8.3 + 1.5 * u[37 + i]            (+ 1 for the last cell, I16)
  LP (J3:J16)  = (L_i - 0.5) + u[3 + i]           L_i = whole milliseconds, listed below
  A1 (K3:K10)  = (L_i - 0.5) + u[34 + i]          L_i = whole milliseconds, listed below

u is the stream (0-based index).  SC needs no input other than the two constants (and the +1);
for LP and A1 the generator supplies the digits after the whole-millisecond part, the whole
part L_i is read off the published value (L_i = round(value)) and listed here, so the
test for those two columns is the 5 printed decimals, not the integer.

The sheet's values carry 7 significant digits (the precision of a single-precision float).
A generated cell counts as reproduced when its single-precision value, written with 7
significant digits, equals the published number.  The script also reports how many cells agree
when the double-precision value is simply rounded to the printed decimals.

Writes compare.csv; exits non-zero unless every cell reproduces.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NAME = HERE.name
SEED = 5489

# whole-millisecond parts (round of the published value); the generator supplies the rest
LP_MS = [12, 13, 12, 12, 12, 12, 13, 13, 13, 13, 13, 13, 14, 13]
A1_MS = [16, 13, 15, 12, 11, 15, 14, 13]
SC_SHIFT = [0] * 13 + [1]          # I16 equals 8.3 + 1.5*u + 1

COLS = {
    'SC': dict(col='Response latency to 60 dB noise (ms): SC', start=37, n=14, decimals=6),
    'LP': dict(col='Response latency to 60 dB noise (ms): LP', start=3, n=14, decimals=5),
    'A1': dict(col='Response latency to 60 dB noise (ms): A1', start=34, n=8, decimals=5),
}

u = np.random.RandomState(SEED).random_sample(51)   # stream positions 0..50 (MATLAB: rand(51,1))

GEN = {}
GEN['SC'] = [8.3 + 1.5 * u[37 + i] + SC_SHIFT[i] for i in range(14)]
GEN['LP'] = [(LP_MS[i] - 0.5) + u[3 + i] for i in range(14)]
GEN['A1'] = [(A1_MS[i] - 0.5) + u[34 + i] for i in range(8)]

rows = list(csv.DictReader(open(HERE / (NAME + '.csv'), encoding='utf-8')))
out = []
tally = {k: [0, 0, 0] for k in COLS}          # reproduced (single, 7 sig), n, plain-rounded
for i, r in enumerate(rows):
    rec = {'sheet_row': r['sheet_row']}
    for k, c in COLS.items():
        txt = r[c['col']]
        if i >= c['n'] or txt == '':
            continue
        pub = float(txt)
        g = GEN[k][i]
        d = pub - g
        rec[f'{k}_published'] = txt
        rec[f'{k}_generated'] = repr(float(g))
        rec[f'{k}_diff'] = '0' if d == 0 else f'{d:.2e}'
        t = tally[k]
        t[1] += 1
        t[0] += float(f'{float(np.float32(g)):.7g}') == pub
        t[2] += round(g, c['decimals']) == pub
    out.append(rec)

fields = ['sheet_row']
for k in COLS:
    fields += [f'{k}_published', f'{k}_generated', f'{k}_diff']
with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fields, restval='')
    w.writeheader()
    w.writerows(out)

ok = n = plain = 0
for k, (a, m, p) in tally.items():
    print(f'{k}: {a} of {m} cells reproduced (single precision, 7 significant digits); '
          f'{p} of {m} when the double is rounded to {COLS[k]["decimals"]} decimals')
    ok += a
    n += m
    plain += p
print(f'\n{ok} of {n} published cells reproduced ({plain} of {n} by rounding the double-precision value).')
sys.exit(0 if ok == n else 1)

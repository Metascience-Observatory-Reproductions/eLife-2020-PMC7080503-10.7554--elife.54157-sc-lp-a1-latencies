"""Consistency checks on the published values; none of them uses the paper's text beyond the
numbers quoted in the comments.  Needs numpy and scipy.  Run: python checks.py"""
import csv
from pathlib import Path

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as sw
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / (HERE.name + '.csv'), encoding='utf-8')))
PFX = 'Response latency to 60 dB noise (ms): '


def col(name, n):
    return np.array([float(r[PFX + name]) for r in rows[:n] if r[PFX + name] != ''])


SC, LP, A1 = col('SC', 14), col('LP', 14), col('A1', 8)
f32 = np.float32
STREAM = np.random.RandomState(5489).random_sample(300_000)
u = STREAM

print('1. Number of values per column against the Figure 4 legend (SC n = 17, LP n = 17, A1 n = 8)')
for nm, v, leg in (('SC', SC, 17), ('LP', LP, 17), ('A1', A1, 8)):
    print(f'   {nm}: {len(v)} values in the sheet, legend n = {leg}')

print('\n2. Printed precision: significant digits of each value')
for nm, v in (('SC', SC), ('LP', LP), ('A1', A1)):
    digs = [len(f'{x:.7g}'.replace('.', '').lstrip('0')) for x in v]
    print(f'   {nm}: max {max(digs)} significant digits; {sum(d == 7 for d in digs)} of {len(v)} use all 7 '
          f'(the rest end in a zero that is not shown)')

print('\n3. Single precision matters for SC (6 printed decimals)')
sc_gen = 8.3 + 1.5 * u[37:51]
sc_gen[13] += 1
d = sum(float(f'{x:.7g}') == p for x, p in zip(sc_gen, SC))
s = sum(float(f'{float(f32(x)):.7g}') == p for x, p in zip(sc_gen, SC))
print(f'   SC cells equal to the published value: {d} of 14 from the double value written with 7 significant '
      f'digits, {s} of 14 from the same value held as single precision')
print(f'   largest |published - generated|: {np.max(np.abs(SC - sc_gen)):.2e}')

print('\n4. LP and A1: value = (whole ms) - 0.5 + u')
for nm, v, p0 in (('LP', LP, 3), ('A1', A1, 34)):
    L = np.round(v)
    resid = (L - 0.5 + u[p0:p0 + len(v)]) - v
    print(f'   {nm}: whole ms = round(value) = {L.astype(int).tolist()}')
    print(f'   {nm}: max |round(value) - 0.5 + u[{p0}:{p0 + len(v)}] - value| = {np.max(np.abs(resid)):.2e} '
          f'(printed step 1e-5, half step 5e-6)')

print('\n5. SC last cell (I16): published - (8.3 + 1.5*u[50]) = %.7f' % (SC[13] - (8.3 + 1.5 * u[50])))
print('   range of the first 13 SC cells: %.6f to %.6f (8.3 + 1.5*u is in [8.3, 9.8))' % (SC[:13].min(), SC[:13].max()))
print('   I16 = %.6f is inside the same range, but u[50] gives 8.714038 without the +1' % SC[13])

print('\n6. Where else in the first 300000 draws of seed 5489 does each column match?')
tolSC, tolL = 1.0e-6, 6.0e-6
Wsc = sw(u, 13)
pos = np.where(np.all(np.abs((8.3 + 1.5 * Wsc) - SC[:13]) < tolSC, axis=1))[0]
print(f'   SC (first 13 cells, 8.3 + 1.5u within {tolSC:g}): positions {pos.tolist()}')
for nm, v in (('LP', LP), ('A1', A1)):
    W = sw(u, len(v))
    dd = v - W - 0.5                              # value = L - 0.5 + u  with L a whole number
    frac = dd - np.round(dd)
    pos = np.where(np.all(np.abs(frac) < tolL, axis=1))[0]
    chance = (2 * tolL) ** len(v) * len(W)
    print(f'   {nm} ({len(v)} cells, value - u within {tolL:g} of a half-integer): positions {pos.tolist()}; '
          f'expected number of chance positions {chance:.1e}')
chance = (2 * tolSC) ** 13 * len(Wsc)
print(f'   SC expected number of chance positions: {chance:.1e}')

print('\n7. Stream positions used (0-based) and overlap')
used = {'LP': set(range(3, 17)), 'A1': set(range(34, 42)), 'SC': set(range(37, 51))}
print('   LP 3-16, A1 34-41, SC 37-50; draws shared by A1 and SC:',
      sorted(used['A1'] & used['SC']))
print('   positions 0-2 and 17-33 are not used by these columns')

print('\n8. Other columns of the sheet: the 30-80 dB responses are multiples of 1/6')
for c in ['30 (dB)', '40 (dB)', '50 (dB)', '60 (dB)', '70 (dB)', '80 (dB)']:
    v = np.array([float(r[c]) for r in rows if r[c] != ''])
    print(f'   {c}: {int(np.sum(np.abs(v * 6 - np.round(v * 6)) < 1e-4))} of {len(v)} with value*6 within 1e-4 of an integer (printed to 7 significant digits)')

print('\n9. Figure 4B statistics from the sheet values (legend: one-way ANOVA, Bonferroni)')
groups = {'SC': SC, 'LP': LP, 'A1': A1}
for nm, v in groups.items():
    print(f'   {nm}: n={len(v)} mean={v.mean():.3f} SD={v.std(ddof=1):.3f}')
F, p = stats.f_oneway(SC, LP, A1)
print(f'   one-way ANOVA: F = {F:.2f}, p = {p:.2e}')
N = sum(len(v) for v in groups.values())
mse = sum(((v - v.mean()) ** 2).sum() for v in groups.values()) / (N - 3)
for a, b in (('SC', 'LP'), ('SC', 'A1'), ('LP', 'A1')):
    va, vb = groups[a], groups[b]
    t = (va.mean() - vb.mean()) / np.sqrt(mse * (1 / len(va) + 1 / len(vb)))
    pb = min(1.0, 3 * 2 * stats.t.sf(abs(t), N - 3))
    print(f'   {a} vs {b}: Bonferroni p = {pb:.2e}')
print('   (caption: SC vs LP ***, SC vs A1 ***, LP vs A1 N.S.)')

print('\n10. Figure 4C block ("SC silencing, LP evoked response", rows 23-36)')
sil = list(csv.DictReader(open(HERE / 'figure4_sc_silencing.csv', encoding='utf-8')))
starred = [r['sheet_row'] for r in sil if '*' in r['Before'] or '*' in r['After']]
after = np.array([float(r['After'].rstrip('*')) for r in sil if '*' not in r['After']])
print(f'   {len(sil)} rows, starred rows {starred}; {len(after)} unstarred rows (legend: n = 12 cells)')
t, p = stats.ttest_1samp(after, 1.0)
print(f'   unstarred "After" values against 1: mean {after.mean():.3f}, t = {t:.2f}, p = {p:.1e} (caption: ***p<0.001)')

# Reproducing data in "Contextual and cross-modality modulation of auditory cortical processing through pulvinar mediated suppression" with a random number generator

**Summary**

- Three columns of the source-data spreadsheet for Figure 4 (`elife-54157-fig4-data1.xlsx`, sheet `Figure 4`, "Response latency to 60 dB noise (ms)": SC `I3:I16`, LP `J3:J16`, A1 `K3:K10`) are reproduced cell by cell: 36 of 36 cells, from one stream, the default MATLAB / NumPy `RandomState(5489)` uniform stream.
- Recipe: SC = 8.3 + 1.5 × u. LP and A1 = (whole milliseconds − 0.5) + u, i.e. a whole-millisecond latency plus a uniform jitter of ±0.5 ms. The whole-millisecond part is read off the published value; the digits after it come from the generator.
- The paper presents these columns as measured data: "onset latency of noise (at 60 dB SPL) evoked responses in SC (n = 17 cells), LP (n = 17) and A1 L4 (n = 8) neurons" (Figure 4 legend, panel B). It does not mention simulation, jitter or a random generator for these values.
- Most important supporting observation: the match is at the full printed precision (7 significant digits). For SC it needs the values to be held in single precision; the 13-cell, 8.3 + 1.5u fit alone has a chance probability of about 10^-69 over the first 300,000 draws (`checks.py`, item 6).

## Paper

Xiao-lin Chou, Qi Fang, Linqing Yan, Wen Zhong, Bo Peng, Haifu Li, Jinxing Wei, Huizhong W Tao, Li I Zhang. "Contextual and cross-modality modulation of auditory cortical processing through pulvinar mediated suppression". *eLife* 2020;9:e54157.
DOI: [10.7554/eLife.54157](https://doi.org/10.7554/eLife.54157) · Europe PMC: [PMC7080503](https://europepmc.org/article/PMC/PMC7080503)

## Table or Dataset

The values are in the source data of Figure 4 (sheet `Figure 4`, columns I, J, K, headed "SC", "LP", "A1" under "Response latency to 60 dB noise (ms)"). The paper says what they are:

- Figure 4 legend, panel B: "Left, onset latency of noise (at 60 dB SPL) evoked responses in SC (n = 17 cells), LP (n = 17) and A1 L4 (n = 8) neurons. ***p<0.001, One-way ANOVA with Bonferroni's multiple comparisons test. N.S., not significant."
- Methods: "Onset latency of spike responses was determined based on the generated peristimulus spike-time histogram (PSTH) as the interval between the stimulus onset and the time point where spike rate exceeded the average baseline by 2 standard deviations of baseline fluctuations."
- Data availability: "All data generated or analysed during this study are included in the manuscript and supporting files. Source data files have been provided for all figures."
- The sentences about randomness concern other things: "The 322 testing stimuli were presented in a pseudorandom sequence." and "Randomization methods were used to allocate experimental groups." Methods also state "Statistical analysis was conducted with Matlab."

Figure 4B (PDF page 8) shows SC, LP and A1 points around 9, 13 and 13–14 ms, consistent in size with these columns; the points were not digitised. The sheet has 14 SC, 14 LP and 8 A1 values; the legend gives n = 17, 17 and 8.

## Finding

Recipe (MATLAB default stream; `replay.py` is the same in NumPy):

```matlab
rng('default');                      % Mersenne Twister, seed 5489
u  = rand(51, 1);                    % u(1) = 0.8147, u(2) = 0.9058
SC = 8.3 + 1.5*u(38:51);  SC(14) = SC(14) + 1;
LP = (LPms - 0.5) + u(4:17);         % LPms = [12 13 12 12 12 12 13 13 13 13 13 13 14 13]
A1 = (A1ms - 0.5) + u(35:42);        % A1ms = [16 13 15 12 11 15 14 13]
% each value written with 7 significant digits of its single-precision value
```

- **SC** (14 cells): uniform on [8.3, 9.8). The first 13 cells need only the two constants. The last cell (`I16`, 9.714038) equals 8.3 + 1.5u + 1.
- **LP** (14 cells) and **A1** (8 cells): published value = whole ms − 0.5 + u. The whole milliseconds (12–14 for LP, 11–16 for A1) are not produced by the generator: they are the rounded published values, listed in `replay.py`. What the generator reproduces is every digit after them, 5 decimals in each of 22 cells. Read as latencies, they are whole-millisecond values with a uniform ±0.5 ms jitter. The paper does not mention such jitter.
- The paper does not say any of these values were simulated, jittered or generated.
- Stream positions (0-based): LP 3–16, A1 34–41, SC 37–50. SC and A1 share draws 37–41.
- No other position of the first 300,000 draws of seed 5489 matches any of the three columns (`checks.py` item 6).

Run `python replay.py`; it ends with:

```
36 of 36 published cells reproduced (33 of 36 by rounding the double-precision value).
```

`octave --no-gui --quiet replay.m` ends with `36 of 36 published cells reproduced in MATLAB/Octave.`

## Published vs generated values

Generated values are written as printed (single precision, 7 significant digits). The exact double-precision values and differences are in `compare.csv`.

<table>
<tr><th rowspan="2">sheet row</th><th colspan="2">SC</th><th colspan="2">LP</th><th colspan="2">A1</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>3</td><td>8.775649</td><td>8.775649</td><td>12.41338</td><td>12.41338</td><td>15.59713</td><td>15.59713</td></tr>
<tr><td>4</td><td>9.725333</td><td>9.725333</td><td>13.13236</td><td>13.13236</td><td>13.32346</td><td>13.32346</td></tr>
<tr><td>5</td><td>8.351669</td><td>8.351669</td><td>11.59754</td><td>11.59754</td><td>15.19483</td><td>15.19483</td></tr>
<tr><td>6</td><td>8.958117</td><td>8.958117</td><td>11.7785</td><td>11.7785</td><td>11.8171</td><td>11.8171</td></tr>
<tr><td>7</td><td>8.872337</td><td>8.872337</td><td>12.04688</td><td>12.04688</td><td>11.45022</td><td>11.45022</td></tr>
<tr><td>8</td><td>9.448276</td><td>9.448276</td><td>12.45751</td><td>12.45751</td><td>14.53445</td><td>14.53445</td></tr>
<tr><td>9</td><td>9.4928</td><td>9.4928</td><td>13.46489</td><td>13.46489</td><td>13.93874</td><td>13.93874</td></tr>
<tr><td>10</td><td>8.580309</td><td>8.580309</td><td>12.65761</td><td>12.65761</td><td>12.88156</td><td>12.88156</td></tr>
<tr><td>11</td><td>9.034647</td><td>9.034647</td><td>13.47059</td><td>13.47059</td><td></td><td></td></tr>
<tr><td>12</td><td>8.968379</td><td>8.968379</td><td>13.45717</td><td>13.45717</td><td></td><td></td></tr>
<tr><td>13</td><td>9.269469</td><td>9.269469</td><td>12.98538</td><td>12.98538</td><td></td><td></td></tr>
<tr><td>14</td><td>9.364047</td><td>9.364047</td><td>13.30028</td><td>13.30028</td><td></td><td></td></tr>
<tr><td>15</td><td>9.43203</td><td>9.43203</td><td>13.64189</td><td>13.64189</td><td></td><td></td></tr>
<tr><td>16</td><td>9.714038</td><td>9.714038</td><td>12.92176</td><td>12.92176</td><td></td><td></td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Counts.** SC 14 and LP 14 values in the sheet against legend n = 17 for each; A1 8 against n = 8.
2. **Precision.** All values have at most 7 significant digits; the generated numbers match when held as single precision (see Technical notes).
3. **SC and single precision.** Written from the double-precision value, 11 of 14 SC cells equal the published number; from the single-precision value, 14 of 14. Largest |published − generated| is 8.2e-07.
4. **LP and A1 digits.** Largest |round(value) − 0.5 + u − value| is 4.4e-06 for both columns, below the half printed step (5e-06).
5. **SC last cell.** `I16` − (8.3 + 1.5u[50]) = 1.0000004; the other 13 cells lie in 8.351669–9.725333.
6. **Uniqueness.** In the first 300,000 draws, the SC fit matches at position 37 only; LP at position 3 only; A1 at position 34 only. The expected number of chance positions is 2.5e-69 (SC), 3.9e-64 (LP) and 1.3e-34 (A1), from the printed tolerances.
7. **Figure 4B statistics.** From the sheet values: SC 9.142 ± 0.417 (n = 14), LP 12.809 ± 0.667 (n = 14), A1 13.592 ± 1.508 (n = 8) (mean ± SD); ANOVA F = 94.19, p = 2.3e-14; Bonferroni p = 1.7e-12 (SC vs LP), 6.8e-13 (SC vs A1), 0.138 (LP vs A1). That agrees with the caption's ***, *** and N.S. The paper reports no means or test statistics for panel B.
8. **Other columns of the sheet.** The 30–80 dB responses (`B3:G12`) are all multiples of 1/6 (60 of 60). They were not matched by any generator.
9. **Figure 4C block.** 14 rows with two starred; the 12 unstarred "After" values give t = −15.16, p = 1.0e-08 against 1, in line with the caption ("n = 12 cells", ***p<0.001). The `rngdetect` whole-file screen found no generator match in this block.

## Not explained

- **Why 14 values, not 17**, for SC and LP, when the legend gives n = 17.
- **Whole-millisecond parts.** For LP and A1 the generator supplies only the digits after the whole number; why those integers are what they are is not explained. The jitter reading is a description of the arithmetic, not a finding about how the cells were made.
- **The +1 in `I16`.** Without it the cell would be 8.714038.
- **Constants for SC.** 8.3 and 1.5 do not fit the whole-millisecond ± 0.5 pattern of LP and A1.
- **Stream layout.** The columns start at positions 3, 34 and 37 of the same seed, SC and A1 overlap, and positions 0–2 and 17–33 are not found in any column. One program that draws a 17 × 3 array would put LP at positions 0–16 and the third column at 34–50 (SC and A1 together), but that is a guess and does not explain the overlap.
- **Rest of Figure 4's sheet** (30–80 dB columns, Figure 4C block) and the source data of Figures 1, 2, 3, 5 and 6 (`screen/other_files`): no generator match was found. This is a screen result with the shipped index, not a proof.

## Open checks

- Compare with a bioRxiv preprint or thesis version of the work, if one has source data.
- Ask whether the SC, LP and A1 values in the Figure 4B plot are those in the sheet (the points were not digitised).
- Check the original recordings for the 17 SC and 17 LP cells in the legend.

## Technical notes

- `numpy.random.RandomState(5489).random_sample()` returns 53-bit doubles, identical to MATLAB's `rand` after `rng('default')`. Positions are 0-based in Python, 1-based in MATLAB.
- A cell counts as reproduced when `float(f"{float(np.float32(g)):.7g}")` equals the published number. For LP and A1 (5 printed decimals) this makes no difference against rounding the double value; for SC (6 printed decimals) it does (11 vs 14 cells).
- The screen itself matched SC (13 cells) and LP (7 cells); the 14-cell LP, the A1 column and the +1 in SC were found afterwards by testing the integer-shifted model.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-14).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | elife-54157-fig4-data1.xlsx [Figure 4], column 'Response latency to 60 dB noise (ms)' | `np.random.seed(5489)`, then `8.299999379526314 + 1.5000010933024468 * np.random.random_sample(50)` | `rng('default')`, then `8.299999379526314 + 1.5000010933024468 * rand(50, 1)` | 37–49 | 9 of 13 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `eLife-2020-PMC7080503-10.7554--elife.54157-sc-lp-a1-latencies.csv` | the published values (rows 3–16 of the sheet, with the paper's column names) |
| `figure4_sc_silencing.csv` | the Figure 4C block of the sheet (rows 23–36) |
| `replay.py` | NumPy replay; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same in MATLAB or GNU Octave |
| `checks.py` | consistency checks (needs scipy) |
| `compare.csv` | published, generated (exact) and difference for each cell |
| `screen/other_files/` | saved `rngdetect screen` output for the Figure 1–6 source-data files |
| `requirements.txt`, `.gitignore` | dependencies; `sources/` (downloaded article files) is not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "This work was supported by grants from the US National Institutes of Health to LIZ (R01DC008983; RF1MH114112) and HWT (EY019049 and EY022478)."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

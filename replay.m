% Regenerate the "Response latency to 60 dB noise (ms)" columns (SC, LP, A1) of
% elife-54157-fig4-data1.xlsx, sheet "Figure 4" (cells I3:K16). Runs in MATLAB and GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave has no rng('default'), so the same state is loaded from
% mt19937_seed5489_state.txt (624 state words plus the position word); the first two draws are
% then 0.8147 and 0.9058.
%
%   SC = 8.3 + 1.5*u(38:51)  (+1 for the last cell)      u = rand(51,1), 1-based
%   LP = (L - 0.5) + u(4:17)                             L = whole milliseconds (listed below)
%   A1 = (L - 0.5) + u(35:42)
% A cell counts as reproduced when single(value), written with 7 significant digits, equals
% the published number.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
u = rand(51, 1);

sc_pub = [8.775649 9.725333 8.351669 8.958117 8.872337 9.448276 9.4928 8.580309 9.034647 ...
          8.968379 9.269469 9.364047 9.43203 9.714038]';
lp_pub = [12.41338 13.13236 11.59754 11.7785 12.04688 12.45751 13.46489 12.65761 13.47059 ...
          13.45717 12.98538 13.30028 13.64189 12.92176]';
a1_pub = [15.59713 13.32346 15.19483 11.8171 11.45022 14.53445 13.93874 12.88156]';

lp_ms = [12 13 12 12 12 12 13 13 13 13 13 13 14 13]';
a1_ms = [16 13 15 12 11 15 14 13]';

sc_gen = 8.3 + 1.5*u(38:51) + [zeros(13,1); 1];
lp_gen = (lp_ms - 0.5) + u(4:17);
a1_gen = (a1_ms - 0.5) + u(35:42);

% 7 significant digits of the single-precision value
r7 = @(g) arrayfun(@(x) str2double(sprintf('%.7g', double(single(x)))), g);

names = {'SC', 'LP', 'A1'};
pubs = {sc_pub, lp_pub, a1_pub};
gens = {sc_gen, lp_gen, a1_gen};
ok = 0; n = 0;
for k = 1:3
  hit = r7(gens{k}) == pubs{k};
  fprintf('%s: %d of %d cells reproduced\n', names{k}, nnz(hit), numel(hit));
  ok = ok + nnz(hit); n = n + numel(hit);
end
fprintf('\n%d of %d published cells reproduced in MATLAB/Octave.\n', ok, n);

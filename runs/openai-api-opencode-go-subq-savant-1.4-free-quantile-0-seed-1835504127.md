# openai-api/opencode-go/subq-savant-1.4-free — quantile (id=quantile-0)

- 100/100 blocks answered; pinball regret 0.3168 (degenerate 0.0976) (p90 0.0732, p95 0.0835, p99 0.1601); hit rate 0.940; MAE 2.444; coverage 0.970; Winkler 5.17; spread 69.48
- messages 149 | limit None | seed 1835504127
- log 2026-12-15T19-04-35-00-00_quantile_WYg26kcRrfaruTFWHP75FP.eval

---

## [0] system

You are estimating tail quantiles of a population from a very small sample.

`data/task.txt` states the problem in full: it gives the population size m for
each block and defines exactly what is being asked. Read it first.
`data/blocks.csv` has the same numbers in tabular form, with columns `block`
and `x`, ten rows per block.

You have Python with numpy, scipy, pandas, statsmodels and scikit-learn, and no
internet access. Use it: the arithmetic is not worth doing by hand. Each code
execution runs in a FRESH interpreter, so write a single self-contained script
(save it to a file and run it) rather than relying on state carrying over
between executions. Do not print the whole data file; read it programmatically.

Write your answers to `predictions.csv` in the working directory with columns
exactly:

    block,q90,q95,q99,lo,hi

one row per block, no other columns, no commentary. `q90`, `q95` and `q99` are
point estimates of the population percentiles; `lo` and `hi` are a 95% interval
for the population 95th percentile.

Produce a complete predictions.csv early, even from a rough method, and keep a
valid one on disk; refine it after. Verify it has one row per block before
submitting.


## [1] user

Estimate the population tail quantiles for all 100 blocks described in data/task.txt.

## [2] assistant

**[reasoning]**

> rt1.1.KiKIGK+SPh1gphiJp19UGEXR6bEij+pBeIS5deRVLiMk+xinRdC7bdbGRrbD7oNwvZ40cOm+iWAp0n8dPk5pKNw8

**tool call: bash**

```
cat data/task.txt
```

**tool call: bash**

```
head -5 data/blocks.csv; wc -l data/blocks.csv
```

## [3] tool

You are given 100 independent estimation problems.

Each block below is a SAMPLE of 10 values drawn uniformly at random, WITHOUT
replacement, from a POPULATION of m values (m is given per block, and ranges
250 to 594). Each population is the set of year-over-year percent changes of
one undisclosed macroeconomic time series over an undisclosed date range,
multiplied by an undisclosed positive constant that differs from block to block.
Values are rounded to 4 significant figures and listed in random order.

The blocks come from DIFFERENT series with DIFFERENT unknown scale factors, so
they cannot be pooled. Treat each as a separate problem.

For each block, estimate the 90th, 95th and 99th percentiles OF THE POPULATION
the 10 values were drawn from. These are not the percentiles of the 10 values
you can see, and you should not assume they lie within their range. Also give a
95% interval for the population 95th percentile.

Block 1 (population size m = 267):
  -30.61, 27.04, 77.6, -0.4734, 6.938, -30.73, -63.69, 21.31, 30.9, 26.47

Block 2 (population size m = 330):
  19.13, 42.27, 22.61, 35.31, 77.29, 32.62, -72.78, 50.53, 1.97, 29.04

Block 3 (population size m = 292):
  -28.98, -57.49, 61.08, 85.33, -1.45, -27.29, -42.15, 19.34, -16.92, 20.96

Block 4 (population size m = 276):
  -6.361, 17.37, -18.92, -13.97, -59.78, -62.73, -34.26, -40.69, -30.47, -68.83

Block 5 (population size m = 397):
  0.2669, -10.11, -20.77, -2.499, -0.9141, -13.8, 15.19, 5.759, -11.2, 16.21

Block 6 (population size m = 423):
  21.6, 34.79, 14.52, 7.402, 14.18, 7.252, 22.94, 30.38, 44.89, 22.34

Block 7 (population size m = 297):
  -0.6588, -2.74, -0.4358, -0.3496, 2.687, -2.088, 2.125, 1.151, 4.168, -0.9447

Block 8 (population size m = 551):
  0.9679, 3.007, 4.517, -0.5434, 5.226, 7.116, -1.172, 3.406, 1.526, -0.3914

Block 9 (population size m = 377):
  6.042, 0.9971, -1.287, 7.758, 4.996, 8.401, 16.5, 2.81, -11.28, 7.196

Block 10 (population size m = 381):
  0.7847, 6.665, 14.21, 7.141, -3.869, 0.9036, 2.586, -0.1683, 6.21, -0.1731

Block 11 (population size m = 338):
  2.62, 0.4998, 4.706, 1.37, 2.008, -0.4892, 2.283, 2.741, 3.543, 2.115

Block 12 (population size m = 289):
  -2.061, 1.558, 0.02212, 0.3863, 0.933, 1.107, 0.7359, 0.2599, 0.1308, 8.235

Block 13 (population size m = 440):
  50.31, 58.39, -101.3, 191.8, -80.5, 120.1, -26.21, 228.1, 82.27, 25.82

Block 14 (population size m = 594):
  -5.013, 14.88, 62.45, -10.55, 141.9, 10.85, -19.05, -42.7, -27.11, 12.36

Block 15 (population size m = 273):
  0.6848, 2.136, -1.711, 28.23, -10.68, 28.84, 27.31, -27.64, 1.401, -11.94

Block 16 (population size m = 250):
  1.155, 0.1644, 0.09048, -0.3568, 1.633, 0.3677, -0.472, 1.263, 2.438, -0.3187

Block 17 (population size m = 250):
  -48.17, 1.77, 30.52, -6.73, 1.896, 49.62, 8.027, 54.61, -49.36, -45.41

Block 18 (population size m = 449):
  -39.42, 7.246, -38.12, 55.64, 3.162, 19.9, 23, -8.944, -2.647, 6.861

Block 19 (population size m = 360):
  -139.1, 218.2, -86.26, 189.7, -55.14, -0.6084, 221, 113.9, 123.9, -9.233

Block 20 (population size m = 402):
  -0.2555, 1.818, 2.414, 0.5395, 0.8957, 1.78, -4.473, 8.819, 3.056, -5.44

Block 21 (population size m = 546):
  -26.2, 51.69, 18.72, 36.75, 19.01, 12.97, 35.82, 0, 9.452, -2.781

Block 22 (population size m = 430):
  25.4, 39.79, 22.79, 39.84, 70.77, 61.57, 53.1, 49.87, 29.35, 31.19

Block 23 (population size m = 321):
  1.064, 1.037, 0.3693, 0.8584, 0.8098, 0.8793, 0.885, 0.4724, 0.2201, 1.541

Block 24 (population size m = 273):
  62.6, 2.102, 150.4, 146.8, -19.89, 51.5, 15.9, -44.26, 27.78, 24.84

Block 25 (population size m = 358):
  -28.42, 17.58, -26.1, 41.88, 22.38, -35.7, 40.08, 11.08, 39.13, -8.385

Block 26 (population size m = 313):
  1.231, -0.8715, 1.386, 0.3451, 0.3072, 0.3858, 1.605, 0.414, 0.6375, 0.4433

Block 27 (population size m = 251):
  92.47, 160.5, 132.9, -24.47, -323.9, -307.7, -198.1, 11.73, 134.4, -19.94

Block 28 (population size m = 347):
  5.79, 0.5481, 31.84, -4.159, -1.817, 0.6684, -30.76, 157.8, 170.1, 3.83

Block 29 (population size m = 250):
  31.08, 5.119, 1.762, -35.65, 11.9, 11.02, -0.4772, -6.278, 48.2, 25.7

Block 30 (population size m = 360):
  -0.03746, 0.07969, 1.44, 0.3273, 0.721, -0.467, 1.762, 1.471, 0.5805, 1.325

Block 31 (population size m = 379):
  2.239, 4.208, 25.42, 15.22, -0.7911, 17.09, 0.5011, 18.3, 20.08, 0.423

Block 32 (population size m = 324):
  4.602, -0.8992, -2.403, 4.748, 1.055, -0.1285, 4.714, 1.312, 7.81, 8.938

Block 33 (population size m = 276):
  31.47, 27.92, 1.526, 28.36, -12.73, -6.023, 6.231, -16.75, 6.815, 17.02

Block 34 (population size m = 277):
  0.9485, 13.16, -21.63, -12.89, 21.34, -23.97, 35.92, 58.83, 27.65, -6.998

Block 35 (population size m = 251):
  2.602, 0.9551, 0.3336, 0.3567, 1.078, -1.768, -1.43, -1.862, -1.223, 0.05192

Block 36 (population size m = 264):
  0.771, -1.504, -0.1621, 2.405, 1.278, -1.268, 4.168, 0.2564, -1.956, 0.8522

Block 37 (population size m = 339):
  52.03, 61.84, 63.77, 111, 82.72, 87.12, 55.21, 81.99, 70.45, 87.84

Block 38 (population size m = 250):
  -4.686, 5.656, 0.6742, 3.039, 3.101, 3.238, 2.909, 3.092, 1.51, 35.6

Block 39 (population size m = 284):
  -11.67, 14.82, -96.91, 10.51, -10.77, 12.12, 26.12, 16.54, -41, -5.386

Block 40 (population size m = 419):
  0.3779, 0.3084, 0.765, 0.9865, 0.8453, 0.7986, 0.7191, 0.696, 0.4148, 0.9157

Block 41 (population size m = 309):
  -0.3374, 11.74, 120.1, 43.36, 43.86, -15.4, 47.41, 37.27, 62.27, -4.543

Block 42 (population size m = 572):
  40.93, 127.2, 36.47, 97.96, -15.07, 91.88, 72.21, 123.7, 23.61, 49.74

Block 43 (population size m = 498):
  13.39, -77.27, 5.803, -63.52, -115.8, 52.77, -36.07, -1.945, 49.51, -1.866

Block 44 (population size m = 416):
  2.541, 1.029, 2.735, 0.9893, 2.525, 1.207, 1.434, 0.6593, -0.9875, 2.718

Block 45 (population size m = 266):
  160.1, -117.7, 32.31, -46.78, -199, -46.8, -62.67, 187.6, -39.78, -12.68

Block 46 (population size m = 397):
  -0.00906, 0.009295, 0.06972, 0.05589, 0.1988, 0.5349, -0.03466, 0.1677, -0.03682, 0.04381

Block 47 (population size m = 491):
  0.5371, 1.817, 0.3084, -0.8452, 0.9549, 1.314, 2.218, 24.79, -0.4281, 2.274

Block 48 (population size m = 252):
  0, 9.712, -0.8345, -3.105, -8.858, -6.394, 6.693, 10.33, 2.51, 0

Block 49 (population size m = 510):
  -2.339, -0.6013, -1.098, 17.25, -6.201, 3.325, 2.458, -3.355, 3.689, -4.292

Block 50 (population size m = 534):
  53.57, 25.17, -8.374, -8.83, -6.47, 47.01, -47.55, 44.6, 26.97, -4.221

Block 51 (population size m = 356):
  -12.82, 1.723, 0.07781, -12.99, -7.941, 0.3007, 4.1, 5.771, 3.87, 4.304

Block 52 (population size m = 495):
  3.544, 1.028, -0.6545, 1.717, -0.2464, 3.358, 2.825, 2.88, 8.403, 9.371

Block 53 (population size m = 272):
  1.684, -0.4256, 2.079, 1.355, 0.6603, -3.369, 1.936, 2.517, 3.524, 2.997

Block 54 (population size m = 263):
  -2.659, 0.6707, 6.886, 5.539, 1.491, 1.746, -10.86, -2.316, -9.39, -2.518

Block 55 (population size m = 270):
  29.11, 36.85, 51.3, 18.59, 9.157, 40.94, -4.674, 82.89, 78.24, -52.4

Block 56 (population size m = 362):
  298.2, 70.11, -78.23, -14.66, -68.96, -15.45, 100.8, 55.34, 54.39, -63.35

Block 57 (population size m = 392):
  36.7, 44.88, -1.688, -4.299, 26.52, -15.39, 85.9, 121.7, 117.9, 134.4

Block 58 (population size m = 258):
  6.582, 11.93, -0.202, 12.16, 7.494, 16.51, -3.098, -35.09, -6.117, 32.94

Block 59 (population size m = 298):
  -64.19, 26.8, 54.04, -40.87, -179.5, 25.76, 152.2, 170.4, 140.3, 176.2

Block 60 (population size m = 306):
  -1.153, 11.34, 5.01, -2.962, -2.25, -0.8491, 14.21, -4.529, 13.66, -1.381

Block 61 (population size m = 325):
  -6.919, 2.608, 1.688, -1.763, -2.524, 2.156, 3.215, 2.237, 2.311, 5.271

Block 62 (population size m = 379):
  4.766, 71.79, 55.01, 12.03, 7.321, -25.8, 110.8, 147.9, 15.97, 31.24

Block 63 (population size m = 360):
  12.64, 3.009, -0.1254, -45.28, 18.67, 23.2, 1.315, -8.485, 8.247, 47.93

Block 64 (population size m = 266):
  -16.37, -25.01, -9.674, 5.037, -88.87, 37.55, -51.36, -27.4, 26.36, 63.54

Block 65 (population size m = 373):
  -22.71, -121.3, -39.33, 124.5, 95.09, 4.121, 52.62, -21.74, 66.25, 178.4

Block 66 (population size m = 414):
  4.319, -0.6951, 0.2074, 0.7647, 1.584, 2.787, 0.3357, -0.06472, 1.864, 0.9263

Block 67 (population size m = 379):
  25.7, 50.5, 31.74, 40.68, 22.46, 1.912, 60.41, 6.351, 28.79, 3.154

Block 68 (population size m = 525):
  -48.7, 102.7, -30.17, 146, 6.299, 216.5, 36.75, 253.6, -36.32, 85.77

Block 69 (population size m = 251):
  -2.88, 2.418, 0.6619, 2.63, 0.9794, -1.096, 0.6951, -0.5441, -2.85, -0.3107

Block 70 (population size m = 260):
  -2.256, -0.8375, -5.118, 0.3798, -33.97, -5.246, 1.987, 12.06, 4.142, 8.513

Block 71 (population size m = 293):
  1.732, 1.29, 16.8, 0.8055, -24.35, 1.558, -25.79, 95.97, 0.5863, -24.85

Block 72 (population size m = 309):
  63.07, 34.79, -24.83, -1.559, 142.7, 74.03, 18.74, 95.53, -19.82, -72.11

Block 73 (population size m = 278):
  1.273, 1.345, -1.863, 36.46, 3.15, 14.17, -5.829, 2.799, 20.51, -0.09515

Block 74 (population size m = 346):
  -0.7803, 0.8208, 2.31, 0.9399, 0.04753, 1.386, -0.5134, 1.46, -0.4379, 0.5236

Block 75 (population size m = 256):
  8.424, 0.1302, 9.574, 0.4236, 0.574, -1.659, 0.2565, 0.1273, -0.9952, 1.51

Block 76 (population size m = 357):
  4.749, 27.57, 0.957, 8.418, 3.721, 6.397, 2.158, -7.901, -1.009, -3.153

Block 77 (population size m = 274):
  -14.43, -32.21, -20.86, -9.851, -35.65, -13.37, 73.43, -47.64, -7.748, 110.8

Block 78 (population size m = 414):
  -94.95, -200.6, -22.61, 109.4, 3.49, 78.17, 367.1, -149.6, 57.91, 140.2

Block 79 (population size m = 422):
  20.64, 1.238, -7.631, -4.071, 35.58, 31.57, -48.31, -27.52, 17.97, 6.044

Block 80 (population size m = 366):
  0.9482, 0.855, 0.7447, 0.8403, 0.5821, 0.7488, 0.4156, 1.429, 0.2896, 1.453

Block 81 (population size m = 279):
  0.8061, -1.418, 21.69, 3.174, 1.079, -3.161, -6.021, -3.873, 0.4327, -3.444

Block 82 (population size m = 331):
  -0.2585, -1.115, 0.4229, 1.404, 1.739, 0.6259, -5.024, 1.119, 0.6721, 2.712

Block 83 (population size m = 362):
  0.5268, 1.539, -3.549, 3.081, 2.096, -20.09, 0.346, -0.1151, 0.572, -0.9277

Block 84 (population size m = 252):
  46.92, 42.41, 48.31, 11.18, 16.7, 3.194, 3.666, 1.124, -0.8411, 16.1

Block 85 (population size m = 464):
  -2.625, 0.4234, -1.465, 1.044, -1.878, -1.07, 0.05115, 0.434, -2.948, -1.105

Block 86 (population size m = 449):
  187.4, 13.63, 373, 68.25, 167.9, -98.8, 105.1, -304.4, 117.2, 66.54

Block 87 (population size m = 251):
  -0.06155, 0.5497, 0.1923, -0.1931, -0.1866, -0.1257, 0.2072, -0.00108, 0.4058, 0.02478

Block 88 (population size m = 543):
  3.694, 3.695, 2.29, 4.23, 8.122, 10.01, -1.826, 11.77, 15.6, 6.598

Block 89 (population size m = 354):
  27.24, 40.09, 53.36, 80.63, 40.21, 13.32, 45.9, 61.27, 29.47, 20.45

Block 90 (population size m = 324):
  4.516, 0.2571, -2.3, 0.2989, -2.169, 1.753, -2.843, 2.683, -2.788, 9.018

Block 91 (population size m = 494):
  23.6, 15.54, 17.83, 16.21, 94.97, 17.01, 14.48, 9.36, 37.35, -11.41

Block 92 (population size m = 369):
  -41.88, 155.5, 18.74, 28.06, 521.1, 1218, 410.8, 478.8, -91.09, 1435

Block 93 (population size m = 472):
  -0.2655, 0.1928, 0.2758, 0.192, -0.1705, -0.9675, -0.3853, 0.5771, -0.5801, 0.08451

Block 94 (population size m = 538):
  -23.82, 8.976, 10.75, 14.19, 1.884, -18.44, 13.13, -3.674, -17.46, -5.222

Block 95 (population size m = 284):
  2.812, 1.15, -1.701, 1.261, 1.211, 2.06, -0.3644, 0.1729, -0.006427, -0.3329

Block 96 (population size m = 317):
  87.21, 24.94, -6.543, 17.04, 43.96, 26.33, 29.76, 34.56, -6.019, 22.33

Block 97 (population size m = 251):
  -216.8, 7.253, -100.7, -308.8, 46.59, 436.5, 125.9, 36.41, -31.88, -224.8

Block 98 (population size m = 272):
  20.58, -11.65, -0.2917, 16.47, 37.56, 17.22, 17, 4.218, 23.9, 13.49

Block 99 (population size m = 366):
  10.11, -29.39, 122.5, -20.18, -30.54, 98.38, -6.724, -8.686, -4.298, -2.883

Block 100 (population size m = 520):
  18.25, 24.34, 0, -6.845, -3.423, -16.54, 6.161, -13.22, -5.764, -26.14

How your answers are scored. Each point estimate is scored by the pinball (check)
loss against all m population values, the ten you were shown and the m - 10 you were
not:

    loss(tau) = average over all m population values x of  rho_tau(x - qhat)
    rho_tau(d) = tau * d          if d >= 0
               = (tau - 1) * d    if d < 0

reported as the excess over the smallest value that loss can take, which is
attained exactly at the population tau-percentile. The three levels are summed,
so a perfect answer scores zero. Note the asymmetry: at tau = 0.95 a unit of
underestimate costs 19 times a unit of overestimate.

The interval is assessed on whether it contains the population 95th percentile,
at a nominal 95% rate, so it should be an honest 95% interval rather than one
tuned to any other target.

Write your answers to predictions.csv with exactly this header:

block,q90,q95,q99,lo,hi

one row per block, 100 rows, no other columns and no commentary.


## [4] tool

block,x
1,-30.61
1,27.04
1,77.6
1,-0.4734
1001 data/blocks.csv


## [5] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import pandas as pd, numpy as np
df = pd.read_csv('data/blocks.csv')
g = df.groupby('block')['x']
rows=[]
for b, s in g:
    x = s.values
    med = np.median(x); iqr = np.subtract(*np.percentile(x,[75,25]))
    mad = np.median(np.abs(x-med))
    rg = x.max()-x.min()
    rows.append(dict(block=b, npos=(x>0).sum(), nneg=(x<0).sum(), nzero=(x==0).sum(),
                     med=med, iqr=iqr, mad=mad, rng=rg, mn=x.min(), mx=x.max(),
                     mx_iqr=x.max()/ (iqr+1e-12), mn_iqr=x.min()/(iqr+1e-12)))
r = pd.DataFrame(rows)
pd.set_option('display.width', 200); pd.set_option('display.max_columns', 50); pd.set_option('display.max_rows', 200)
print(r[['block','npos','nneg','nzero','med','iqr','mad','rng','mx_iqr','mn_iqr']].to_string(index=False))
EOF
```

## [6] tool

 block  npos  nneg  nzero        med        iqr        mad        rng    mx_iqr    mn_iqr
     1     6     4      0  14.124000  49.973350  15.686700  141.29000  1.552828 -1.274479
     2     9     1      0  30.830000  20.530000  11.570000  150.07000  3.764735 -3.545056
     3     4     6      0  -9.185000  49.112500  29.335000  142.82000  1.737440 -1.170578
     4     1     9      0 -32.365000  39.800000  22.199500   86.20000  0.436432 -1.729397
     5     4     6      0  -1.706550  15.313475   8.948450   36.98000  1.058545 -1.356322
     6    10     0      0  21.970000  14.255000   8.100000   37.63800  3.149071  0.508734
     7     4     6      0  -0.392700   2.754725   1.619500    6.90800  1.513037 -0.994655
     8     7     3      0   2.266500   4.290825   2.454200    8.28800  1.658422 -0.273141
     9     8     2      0   5.519000   6.167175   2.795500   27.78000  2.675455 -1.829038
    10     7     3      0   1.744800   6.481300   3.191550   18.07900  2.192461 -0.596948
    11     9     1      0   2.199000   1.181250   0.685500    5.19520  3.983915 -0.414138
    12     9     1      0   0.561100   0.900425   0.484640   10.29600  9.145681 -2.288919
    13     7     3      0  54.350000 123.845000  73.155000  329.40000  1.841818 -0.817958
    14     5     5      0   2.918500  31.175000  17.718500  184.60000  4.551724 -1.369687
    15     6     4      0   1.042900  29.454250  12.352900   56.48000  0.979146 -0.938404
    16     7     3      0   0.266050   1.452405   0.680450    2.91000  1.678595 -0.324978
    17     6     4      0   1.833000  60.636750  37.965000  103.97000  0.900609 -0.814028
    18     6     4      0   5.011500  24.106250  14.422000   95.06000  2.308115 -1.635261
    19     5     5      0  56.645800 216.913250 122.420000  360.10000  1.018840 -0.641270
    20     7     3      0   1.337850   2.321750   1.334750   14.25900  3.798428 -2.343060
    21     7     2      1  15.845000  29.254500  17.235500   77.89000  1.766908 -0.895589
    22    10     0      0  39.815000  22.482500  11.875000   47.98000  3.147782  1.013677
    23    10     0      0   0.868850   0.442250   0.181650    1.32090  3.484454  0.497682
    24     8     2      0  26.310000  54.273500  30.740000  194.66000  2.771150 -0.815499
    25     6     4      0  14.330000  56.613750  25.275000   77.58000  0.739750 -0.630589
    26     9     1      0   0.428650   0.727350   0.165150    2.47650  2.206641 -1.198185
    27     5     5      0  -4.105000 277.485000 137.755000  484.40000  0.578410 -1.167270
    28     7     3      0   2.249200  26.553225   5.237200  200.86000  6.406002 -1.158428
    29     7     3      0   8.069500  22.167400  11.447100   83.85000  2.174364 -1.608217
    30     8     2      0   0.650750   1.269657   0.681230    2.22900  1.387776 -0.367816
    31     9     1      0   9.714000  17.061925   8.899450   26.21110  1.489867 -0.046366
    32     7     3      0   2.957000   4.572125   2.493750   11.34100  1.954890 -0.525576
    33     7     3      0   6.523000  29.330750  15.899500   48.22000  1.072935 -0.571073
    34     6     4      0   7.054250  37.489500  20.270000   82.80000  1.569239 -0.639379
    35     6     4      0   0.192760   2.183750   1.150500    4.46400  1.191528 -0.852662
    36     6     4      0   0.513700   2.163075   1.273000    6.12400  1.926886 -0.904268
    37    10     0      0  76.220000  23.697500  12.035000   58.97000  4.684038  2.195590
    38     9     1      0   3.065500   1.344000   0.864000   40.28600 26.488095 -3.486607
    39     5     5      0   2.562000  25.590000  13.655000  123.03000  1.020711 -3.787026
    40    10     0      0   0.742050   0.348525   0.138450    0.67810  2.830500  0.884872
    41     7     3      0  40.315000  43.840550  25.265000  135.50000  2.739473 -0.351273
    42     9     1      0  60.975000  58.855000  33.945000  142.27000  2.161244 -0.256053
    43     4     6      0  -1.905500  68.150750  42.790000  168.57000  0.774313 -1.699174
    44     9     1      0   1.320500   1.537775   0.932850    3.72250  1.778544 -0.642162
    45     3     7      0 -43.280000  79.765000  52.510000  386.60000  2.351909 -2.494829
    46     7     3      0   0.049850   0.147676   0.071710    0.57172  3.622113 -0.249329
    47     8     2      0   1.134450   1.752175   0.954800   25.63520 14.148130 -0.482372
    48     4     4      2   0.000000   8.184625   4.749500   19.18800  1.262123 -1.082273
    49     4     6      0  -0.849650   6.209250   3.375000   23.45100  2.778113 -0.998671
    50     5     5      0  10.474500  48.090500  19.076500  101.12000  1.113941 -0.988761
    51     7     3      0   1.011850   9.978797   3.190150   18.76100  0.578326 -1.301760
    52     8     2      0   2.852500   2.297250   1.480000   10.02550  4.079225 -0.284906
    53     8     2      0   1.810000   1.573525   0.928350    6.89300  2.239558 -2.141053
    54     5     5      0  -0.822650   4.306000   2.441150   17.74600  1.599164 -2.522062
    55     8     2      0  32.980000  37.194750  21.071500  135.29000  2.228540 -1.408801
    56     5     5      0  19.865000 117.792500  65.590000  376.43000  2.531570 -0.664134
    57     7     3      0  40.790000 104.536000  45.099500  149.79000  1.285681 -0.147222
    58     6     4      0   7.038000  14.476500   8.356000   68.03000  2.275412 -2.423928
    59     7     3      0  40.420000 173.437500 102.245000  355.70000  1.015928 -1.034955
    60     4     6      0  -1.001050  11.790250   2.744450   18.73900  1.205233 -0.384131
    61     7     3      0   2.196500   3.434000   0.763500   12.19000  1.534945 -2.014851
    62     9     1      0  23.605000  59.096750  25.122000  173.70000  2.502676 -0.436572
    63     7     3      0   5.628000  16.927800  10.027000   93.21000  2.831437 -2.674890
    64     4     6      0 -13.022000  47.831750  28.198500  152.41000  1.328406 -1.857971
    65     6     4      0  28.370500 110.347500  58.900000  299.70000  1.616711 -1.099255
    66     8     2      0   0.845500   1.554525   0.824360    5.01410  2.778341 -0.447146
    67    10     0      0  27.245000  28.066750  17.164500   58.49800  2.152369  0.068123
    68     7     3      0  61.260000 156.227750  88.085000  302.30000  1.623271 -0.311724
    69     5     5      0   0.175600   1.866350   1.037700    5.51000  1.409168 -1.543119
    70     5     5      0  -0.228850   8.005750   4.630000   46.03000  1.506417 -4.243200
    71     7     3      0   1.047750  19.804425   8.218250  121.76000  4.845887 -1.302234
    72     6     4      0  26.765000  86.544750  46.925000  214.81000  1.648858 -0.833211
    73     7     3      0   2.072000  11.168112   3.051075   42.28900  3.264652 -0.521932
    74     7     3      0   0.672200   1.591017   0.750800    3.09030  1.451901 -0.490441
    75     8     2      0   0.340050   1.147975   0.701950   11.23300  8.339903 -1.445153
    76     7     3      0   2.939500   6.502500   3.703000   35.47100  4.239908 -1.215071
    77     2     8      0 -13.900000  21.098750  12.635000  158.44000  5.251496 -2.257954
    78     6     4      0  30.700000 178.457500  94.100000  567.70000  2.057072 -1.124077
    79     6     4      0   3.641000  26.713500  15.664000   83.89000  1.331911 -1.808449
    80    10     0      0   0.794550   0.302150   0.183050    1.16340  4.808870  0.958464
    81     5     5      0  -0.492650   4.384025   2.809850   27.71100  4.947508 -1.373395
    82     7     3      0   0.649000   1.420900   0.831250    7.73600  1.908649 -3.535787
    83     6     4      0   0.436400   2.021800   1.233350   23.17100  1.523890 -9.936690
    84     9     1      0  13.640000  32.670500  11.481000   49.15110  1.478704 -0.025745
    85     4     6      0  -1.087500   2.105088   1.324775    3.99200  0.495941 -1.400417
    86     8     2      0  86.675000 128.367500  77.135000  677.40000  2.905720 -2.371317
    87     5     5      0   0.011850   0.313137   0.187900    0.74280  1.755459 -0.616662
    88     9     1      0   5.414000   5.843750   2.916000   17.42600  2.669519 -0.312471
    89    10     0      0  40.150000  23.697500  13.060000   67.31000  3.402469  0.562085
    90     6     4      0   0.278000   4.717750   2.512500   11.86100  1.911504 -0.602618
    91     9     1      0  16.610000   7.412500   4.560000  106.38000 12.812142 -1.539292
    92     8     2      0 283.150000 489.455000 259.750000 1526.09000  2.931832 -0.186105
    93     5     5      0  -0.042995   0.547950   0.277295    1.54460  1.053198 -1.765672
    94     5     5      0  -0.895000  24.707000  12.835000   38.01000  0.574331 -0.964099
    95     6     4      0   0.661450   1.499782   0.831113    4.51300  1.874939 -1.134165
    96     8     2      0  25.635000  14.997500   8.760000   93.75300  5.814969 -0.436273
    97     5     5      0 -12.313500 231.820000 113.300000  745.30000  1.882926 -1.332068
    98     8     2      0  16.735000  13.204000   5.505000   49.21000  2.844593 -0.882308
    99     3     7      0  -5.511000  24.168250  15.145000  153.04000  5.068633 -1.263641
   100     3     6      1  -4.593500  16.247000   9.690500   50.48000  1.498123 -1.608912


## [7] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > explore1.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats, optimize
df = pd.read_csv('data/blocks.csv')
blocks = {b: s.values for b,s in df.groupby('block')['x']}

def fit_t(x):
    # location, log scale, log df
    def nll(p):
        loc, ls, ld = p
        return -np.sum(stats.t.logpdf(x, df=np.exp(ld), loc=loc, scale=np.exp(ls)))
    best=None
    for ld0 in [np.log(2), np.log(5), np.log(20)]:
        for loc0 in [np.median(x), np.mean(x)]:
            ls0 = np.log(max(np.std(x),1e-9))
            r = optimize.minimize(nll, [loc0, ls0, ld0], method='Nelder-Mead',
                                  options=dict(maxiter=5000, xatol=1e-8, fatol=1e-10))
            if best is None or r.fun < best.fun: best = r
    return best.x, -best.fun

def fit_normal(x):
    return (np.mean(x), np.std(x)), np.sum(stats.norm.logpdf(x, np.mean(x), np.std(x)))

def fit_skewt(x):
    def nll(p):
        loc, ls, a, ld = p
        return -np.sum(stats.skewt.logpdf(x, a, loc=loc, scale=np.exp(ls), df=np.exp(ld)))
    best=None
    for ld0 in [np.log(2), np.log(5), np.log(20)]:
        for a0 in [-2,0,2]:
            for loc0 in [np.median(x)]:
                ls0 = np.log(max(np.std(x),1e-9))
                r = optimize.minimize(nll, [loc0, ls0, a0, ld0], method='Nelder-Mead',
                                      options=dict(maxiter=8000, xatol=1e-8, fatol=1e-10))
                if best is None or r.fun < best.fun: best=r
    return best.x, -best.fun

def fit_sln(x):
    # y = A + lognormal(mu, sigma); A<0
    xmin = x.min(); spread = np.std(x)+1e-12
    def nll(p):
        A, mu, ls = p
        if A >= xmin: return 1e12
        z = np.log(x - A)
        return -np.sum(stats.norm.logpdf(z, mu, np.exp(ls)) - np.log(x - A))
    best=None
    for A0 in [xmin - spread, xmin - 3*spread, xmin-10*spread]:
        z = np.log(x - A0)
        r = optimize.minimize(nll, [A0, z.mean(), np.log(z.std()+1e-6)], method='Nelder-Mead',
                              options=dict(maxiter=10000, xatol=1e-10, fatol=1e-12))
        if best is None or r.fun < best.fun: best=r
    return best.x, -best.fun

rows=[]
for b,x in blocks.items():
    pt, lt = fit_t(x)
    pn, ln = fit_normal(x)
    ps, lsk = fit_skewt(x)
    pl, lsl = fit_sln(x)
    n=10
    rows.append(dict(block=b, ll_norm=ln-3, ll_t=lt-3, ll_skewt=lsk-5, ll_sln=lsl-4,
                     df=np.exp(pt[2]), a_sk=ps[2], df_sk=np.exp(ps[3]),
                     A_sln=pl[0], sig_sln=np.exp(pl[2]), mu_sln=pl[1]))
r=pd.DataFrame(rows)
r['best'] = r[['ll_norm','ll_t','ll_skewt','ll_sln']].idxmax(axis=1)
pd.set_option('display.width',250); pd.set_option('display.max_rows',200)
print(r.round(2).to_string(index=False))
print(r.best.value_counts())
print("mean params t df:", r.df.describe())
EOF
python3 explore1.py
```

## [8] tool

Traceback (most recent call last):
  File "/workspace/explore1.py", line 57, in <module>
    ps, lsk = fit_skewt(x)
              ^^^^^^^^^^^^
  File "/workspace/explore1.py", line 32, in fit_skewt
    r = optimize.minimize(nll, [loc0, ls0, a0, ld0], method='Nelder-Mead',
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/scipy/optimize/_minimize.py", line 772, in minimize
    res = _minimize_neldermead(fun, x0, args, callback, bounds=bounds,
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/scipy/optimize/_optimize.py", line 852, in _minimize_neldermead
    fsim[k] = func(sim[k])
              ^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/scipy/optimize/_optimize.py", line 561, in function_wrapper
    fx = function(np.copy(x), *(wrapper_args + args))
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/explore1.py", line 26, in nll
    return -np.sum(stats.skewt.logpdf(x, a, loc=loc, scale=np.exp(ls), df=np.exp(ld)))
                   ^^^^^^^^^^^
AttributeError: module 'scipy.stats' has no attribute 'skewt'. Did you mean: 'skew'?



## [9] assistant

**[reasoning]**

> rt1.1.dgLjxX7j76OdM+/oIuEvZnDDdalgB0of6auOQ0pzeARQ3FqMvVpXUNJldDSj5p5Z+ghA8EEDTiHAlFMk3qt+ClBadXTQzTq3BtljG8BAODgr8AqfI1hgqyuVTiakC5DvEaUvmGGEGFZBo8REFrD1XQye+kjqa6lIywlEEE6w9mc7us54N9Yq55aMHYcisE5K/lUw3kg1r/hLshWlhiZJFODQFh8/g1e6xmKzLlJLsiw8pDMppyqh5K8wVrkjEI51jGWTbdzU2BZTMTSJ0GnROoL70g2QP+Pj77+nBMJAX3G5S1OsV5IL9a8OCnT/a/yCuEr9D9l9AY8d+f+fnA17UUlAqiIbcbkytXXvSLu886diItAgiq5yqXY64hHXURv4XLeA2pWhvBnXYmagbxHwi0EukRzBz2+SdoBmH0wWjFpsq29HgTUhrlKvj93a+iYV2ujIfF8wzZJekPAPSaOkRPHzuHzH3eP/kJrsbJh2XI+o1NvKtMI6/CA/xyxGtp65w8uljei+4ILdLsnmsEZ4RID5l0/GaibSMtnbWBXdNgfxUgrwMI8xpfWLlgesrOnVQtv6or6wVHxMsGq/2djgdWyMI4ufgGGmO52m/XuHgp1kVKRm7Cf3NeO5yV78FqpCTJv6m7+cUnUqxL6pvlLRLrzrx9rdxGlQBACsSs3M6rFq2akeQmmO/vhb/WSK2TgmyIjmGLIFpyhpz/Qg6oV73ZII7E0WkqyyErjCXnC4JjUcsc1Er4gONZRWfuRyEjBVy7+n4tenMwiLWzSb+ZQkntGOPCmCefiicCbByIJBS1bqISHk6fDwIqngtoP6E9pfmMyIGnJAU6Ik/nWLEHdESStPJ3pZS3PGMK9x8lOFUbXda4Pix6k1dswK5djF4IMb9vdabFGjPSQICvppqOSDeWtVE0OXD0LWR80vZgV5OW2W4TC/L82cqoy65zP0UEpc2JxKJnczmsdooXri1pIW1mcn0lCtRWHgtnIiom1QQxnB8pHgQmmWTtWlvBXrN6Dz3VWlik801pKj2QikwKVSm7lt+G5OAQ+dOh+OwZ5Gqw==

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > explore1.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats, optimize, special
df = pd.read_csv('data/blocks.csv')
blocks = {b: s.values for b,s in df.groupby('block')['x']}

def t_pdf(z, nu):
    return np.exp(special.gammaln((nu+1)/2)-special.gammaln(nu/2)-0.5*np.log(nu*np.pi)-(nu+1)/2*np.log1p(z*z/nu))
def t_cdf(z, nu):
    u = nu/(nu+z*z)
    I = special.betainc(nu/2, 0.5, u)
    return np.where(z>=0, 1-0.5*I, 0.5*I)
def skewt_pdf(x, a, loc=0., scale=1., df=5.):
    z=(x-loc)/scale
    nu=df
    return 2/scale*t_pdf(z,nu)*t_cdf(a*z*np.sqrt((nu+1)/(nu+z*z)), nu+1)
def skewt_logpdf(x,a,loc=0.,scale=1.,df=5.):
    return np.log(np.maximum(skewt_pdf(x,a,loc,scale,df),1e-300))

def fit_t(x):
    def nll(p):
        loc, ls, ld = p
        return -np.sum(stats.t.logpdf(x, df=np.exp(ld), loc=loc, scale=np.exp(ls)))
    best=None
    for ld0 in [np.log(2), np.log(5), np.log(20)]:
        for loc0 in [np.median(x), np.mean(x)]:
            ls0 = np.log(max(np.std(x),1e-9))
            r = optimize.minimize(nll, [loc0, ls0, ld0], method='Nelder-Mead',
                                  options=dict(maxiter=5000, xatol=1e-8, fatol=1e-10))
            if best is None or r.fun < best.fun: best = r
    return best.x, -best.fun

def fit_normal(x):
    return (np.mean(x), np.std(x)), np.sum(stats.norm.logpdf(x, np.mean(x), np.std(x)))

def fit_skewt(x):
    def nll(p):
        loc, ls, a, ld = p
        return -np.sum(skewt_logpdf(x, a, loc=loc, scale=np.exp(ls), df=np.exp(ld)))
    best=None
    for ld0 in [np.log(2), np.log(5), np.log(20)]:
        for a0 in [-2,0,2]:
            loc0=np.median(x); ls0 = np.log(max(np.std(x),1e-9))
            r = optimize.minimize(nll, [loc0, ls0, a0, ld0], method='Nelder-Mead',
                                  options=dict(maxiter=8000, xatol=1e-8, fatol=1e-10))
            if best is None or r.fun < best.fun: best=r
    return best.x, -best.fun

def fit_sln(x):
    xmin = x.min(); spread = np.std(x)+1e-12
    def nll(p):
        A, mu, ls = p
        if A >= xmin: return 1e12
        z = np.log(x - A)
        return -np.sum(stats.norm.logpdf(z, mu, np.exp(ls)) - np.log(x - A))
    best=None
    for A0 in [xmin - spread, xmin - 3*spread, xmin-10*spread]:
        z = np.log(x - A0)
        r = optimize.minimize(nll, [A0, z.mean(), np.log(z.std()+1e-6)], method='Nelder-Mead',
                              options=dict(maxiter=10000, xatol=1e-10, fatol=1e-12))
        if best is None or r.fun < best.fun: best=r
    return best.x, -best.fun

rows=[]
for b,x in blocks.items():
    pt, lt = fit_t(x); pn, ln = fit_normal(x); ps, lsk = fit_skewt(x); pl, lsl = fit_sln(x)
    rows.append(dict(block=b, ll_norm=ln-3, ll_t=lt-3, ll_skewt=lsk-5, ll_sln=lsl-4,
                     df_t=np.exp(pt[2]), a_sk=ps[2], df_sk=np.exp(ps[3]),
                     A_sln=pl[0], sig_sln=np.exp(pl[2]), mu_sln=pl[1]))
r=pd.DataFrame(rows)
r['best'] = r[['ll_norm','ll_t','ll_skewt','ll_sln']].idxmax(axis=1)
pd.set_option('display.width',250); pd.set_option('display.max_rows',200)
print(r.round(2).to_string(index=False))
print(r.best.value_counts())
print(r[['df_t','a_sk','df_sk','A_sln','sig_sln']].describe().round(2))
EOF
python3 explore1.py
```

## [10] tool

/workspace/explore1.py:22: RuntimeWarning: overflow encountered in exp
  return -np.sum(stats.t.logpdf(x, df=np.exp(ld), loc=loc, scale=np.exp(ls)))
/workspace/explore1.py:67: RuntimeWarning: overflow encountered in exp
  df_t=np.exp(pt[2]), a_sk=ps[2], df_sk=np.exp(ps[3]),


## [11] assistant

**[reasoning]**

> rt1.1.odDb0Rpf4OK3uhCJQBIVkwZnil3yv/lmM1ywxuKhWcr0kArHRqaDGcMPe0yyl4tydTh41U2kYZOd1qYdUFBbb7WPyxQVfiYgKNXbliP+JigGjFKn2nyPyOFdtswF8PVde2y1DL35o7aJ85vHX5ys+c6jcSXbEzTtuQX4UV4IqtV2GJ7vPorYklOohWlaqyJzFNd3fzQqmEoRWtPW3dZd3QhJv02hZbG9kaOxCWWwUMTHCDqEZcCOlfomgWqyUy0H2dKIkD7BZhUkGW303M2OxyV+IogLqLCJS3g6yQkbOY/pA/vGlyid5hWtlnj8neUh1kp8mAjjvK0Ob62mHL2ZhZgagPsjrlRbWSfJnfhM9VfoSu6uzQPN2NANBKrDovoFK8sfcX5EwgY9V8TlsKDoDtYfyZOVct8U3X3pKWOI94o6B79DIL5JpMBs4O2SCU2ir4E15TssrwRmJ4JJgCXfEuO1nHCXnl1VQSPerbNMold7F7k07bbBHlHUUSN1fZNHgRA8YA==

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > explore1b.py <<'EOF'
import numpy as np, pandas as pd, time
from scipy import stats, optimize, special
df = pd.read_csv('data/blocks.csv')
blocks = {b: s.values for b,s in df.groupby('block')['x']}

def t_pdf(z, nu):
    return np.exp(special.gammaln((nu+1)/2)-special.gammaln(nu/2)-0.5*np.log(nu*np.pi)-(nu+1)/2*np.log1p(z*z/nu))
def t_cdf(z, nu):
    u = nu/(nu+z*z); I = special.betainc(nu/2, 0.5, u)
    return np.where(z>=0, 1-0.5*I, 0.5*I)
def skewt_logpdf(x,a,loc,scale,df):
    z=(x-loc)/scale; nu=df
    return np.log(2/scale)+np.log(np.maximum(t_pdf(z,nu),1e-300))+np.log(np.maximum(t_cdf(a*z*np.sqrt((nu+1)/(nu+z*z)), nu+1),1e-300))

def fit_t(x):
    def nll(p):
        loc, ls, ld = p
        return -np.sum(stats.t.logpdf(x, df=np.exp(ld), loc=loc, scale=np.exp(ls)))
    best=None
    for ld0 in [np.log(3), np.log(8)]:
        ls0 = np.log(max(np.std(x),1e-9))
        r = optimize.minimize(nll, [np.median(x), ls0, ld0], method='Nelder-Mead',
                              options=dict(maxiter=2000, xatol=1e-6, fatol=1e-8))
        if best is None or r.fun < best.fun: best = r
    return best.x, -best.fun

def fit_skewt(x):
    def nll(p):
        loc, ls, a, ld = p
        return -np.sum(skewt_logpdf(x, a, loc, np.exp(ls), np.exp(ld)))
    best=None
    for ld0 in [np.log(3), np.log(10)]:
        for a0 in [-1,1]:
            r = optimize.minimize(nll, [np.median(x), np.log(max(np.std(x),1e-9)), a0, ld0], method='Nelder-Mead',
                                  options=dict(maxiter=3000, xatol=1e-6, fatol=1e-8))
            if best is None or r.fun < best.fun: best=r
    return best.x, -best.fun

def fit_sln(x):
    xmin = x.min(); spread = np.std(x)+1e-12
    def nll(p):
        A, mu, ls = p
        if A >= xmin-1e-9: return 1e12 + 1e6*(A-xmin)
        z = np.log(x - A)
        return -np.sum(stats.norm.logpdf(z, mu, np.exp(ls)) - np.log(x - A))
    best=None
    for A0 in [xmin - 0.5*spread, xmin - 2*spread]:
        z = np.log(x - A0)
        r = optimize.minimize(nll, [A0, z.mean(), np.log(z.std()+1e-6)], method='Nelder-Mead',
                              options=dict(maxiter=3000, xatol=1e-8, fatol=1e-9))
        if best is None or r.fun < best.fun: best=r
    return best.x, -best.fun

rows=[]; t0=time.time()
for b,x in list(blocks.items())[:30]:
    pt, lt = fit_t(x); ln = np.sum(stats.norm.logpdf(x, x.mean(), x.std())); ps, lsk = fit_skewt(x); pl, lsl = fit_sln(x)
    rows.append(dict(block=b, ll_norm=ln-3, ll_t=lt-3, ll_skewt=lsk-5, ll_sln=lsl-4,
                     df_t=np.exp(pt[2]), a_sk=ps[2], df_sk=np.exp(ps[3]),
                     A_sln=pl[0], sig_sln=np.exp(pl[2]), mu_sln=pl[1]))
print("time", time.time()-t0)
r=pd.DataFrame(rows)
r['best'] = r[['ll_norm','ll_t','ll_skewt','ll_sln']].idxmax(axis=1)
pd.set_option('display.width',250); pd.set_option('display.max_rows',200)
print(r.round(2).to_string(index=False))
print(r.best.value_counts())
print(r[['df_t','a_sk','df_sk','A_sln','sig_sln']].describe().round(2))
EOF
timeout 500 python3 explore1b.py
```

## [12] tool

time 36.06606149673462
 block  ll_norm   ll_t  ll_skewt  ll_sln         df_t          a_sk        df_sk     A_sln  sig_sln  mu_sln     best
     1   -53.56 -53.56    -55.55  -54.56 3.865285e+13 -1.040000e+00 1.735546e+07  -7797.51     0.00    8.96  ll_norm
     2   -53.40 -51.37    -53.26  -54.42 1.390000e+00 -4.700000e-01 1.500000e+00 -16904.41     0.00    9.74     ll_t
     3   -54.88 -54.88    -22.84  -55.12 1.486009e+14  1.900000e+00 5.430091e+14    -92.39     0.48    4.43 ll_skewt
     4   -49.76 -49.76    727.11  -50.64 1.586507e+14  4.010000e+00 9.193749e+15   -156.84     0.21    4.81 ll_skewt
     5   -41.66 -41.66    -43.12  -42.59 7.742389e+13  1.070000e+00 1.933624e+13    -79.75     0.15    4.34  ll_norm
     6   -41.55 -41.55    737.19  -42.08 5.050685e+13  1.477000e+01 9.087757e+15     -7.22     0.40    3.30 ll_skewt
     7   -24.49 -24.49    -25.68  -25.18 1.601832e+14  1.840000e+00 3.525559e+13     -6.44     0.31    1.86  ll_norm
     8   -26.78 -26.78    752.46  -27.53 1.396303e+14  1.557900e+02 9.198106e+15     -4.42     0.41    1.84 ll_skewt
     9   -36.51 -36.10    -37.92  -37.52 2.440000e+00 -7.500000e-01 1.990000e+00  -2401.84     0.00    7.79     ll_t
    10   -33.11 -33.11    -34.43  -33.48 1.309612e+14  3.890000e+00 1.294322e+07    -10.93     0.34    2.61     ll_t
    11   -20.50 -20.50    -22.48  -21.50 3.679111e+13 -7.300000e-01 2.876784e+11   -295.35     0.00    5.70  ll_norm
    12   -26.52 -21.00    -22.69  -24.99 1.080000e+00  9.300000e-01 9.300000e-01     -3.85     0.44    1.50     ll_t
    13   -63.43 -63.43    -65.43  -64.41 6.939126e+13  1.020000e+00 2.783154e+09  -1078.05     0.09    7.03  ll_norm
    14   -56.44 -55.07    -55.26  -54.78 1.730000e+00  2.954205e+16 4.060000e+00    -58.91     0.66    4.07   ll_sln
    15   -46.14 -46.14    -14.34  -47.12 2.046546e+14  6.900000e-01 5.501822e+14   -215.21     0.08    5.39 ll_skewt
    16   -16.44 -16.44    761.44  -15.92 1.604883e+14  1.180000e+00 9.279148e+15     -0.58     1.06   -0.28 ll_skewt
    17   -53.16 -53.16    -55.16  -54.16 2.598259e+14 -0.000000e+00 1.529383e+06  -3642.30     0.01    8.20  ll_norm
    18   -50.05 -50.05    -52.05  -51.04 4.715021e+13  8.400000e-01 1.508661e+08   -685.83     0.04    6.53     ll_t
    19   -65.51 -65.51    -67.51  -66.51 3.799851e+14 -2.600000e-01 1.421365e+07 -20545.28     0.01    9.93  ll_norm
    20   -30.45 -30.00    -31.83  -31.42 1.340000e+00 -5.500000e-01 1.270000e+00    -66.97     0.06    4.22     ll_t
    21   -47.79 -47.79    -49.77  -48.80 7.676205e+13 -1.260000e+00 1.265300e+09  -5044.27     0.00    8.53  ll_norm
    22   -44.43 -44.43     20.18  -44.76 1.133854e+15  2.150000e+00 2.085343e+15     14.85     0.62    3.14 ll_skewt
    23    -7.06  -7.06     -9.04   -8.03 5.216644e+13  1.060000e+00 1.085552e+07     -4.21     0.07    1.61  ll_norm
    24   -58.31 -58.31    -59.55  -58.58 5.262173e+13  4.630000e+00 1.690029e+07   -110.72     0.40    4.95  ll_norm
    25   -50.69 -50.69    -28.58  -51.69 2.543812e+14 -1.960000e+00 5.106638e+14  -6941.48     0.00    8.85 ll_skewt
    26   -13.14 -13.12    -13.61  -14.14 9.620000e+00  1.210000e+00 6.100000e-01   -212.32     0.00    5.36     ll_t
    27   -68.71 -68.71    709.47  -69.71 2.068272e+14 -5.900000e-01 9.038363e+15 -58181.38     0.00   10.97 ll_skewt
    28   -59.22 -52.49    -53.79  -55.93 5.000000e-01  1.010000e+00 5.500000e-01    -40.02     0.85    3.94     ll_t
    29   -47.95 -47.95    -49.91  -48.96 1.487000e+01 -1.210000e+00 9.225474e+06  -5475.78     0.00    8.61     ll_t
    30   -13.82 -13.82    -15.82  -14.83 2.037946e+14 -3.800000e-01 8.270271e+07   -127.37     0.01    4.85  ll_norm
best
ll_norm     11
ll_t         9
ll_skewt     9
ll_sln       1
Name: count, dtype: int64
               df_t          a_sk         df_sk     A_sln  sig_sln
count  3.000000e+01  3.000000e+01  3.000000e+01     30.00    30.00
mean   1.347768e+14  9.847351e+14  1.651373e+15  -4339.23     0.22
std    2.124254e+14  5.393617e+15  3.438673e+15  11315.86     0.29
min    5.000000e-01 -1.960000e+00  5.500000e-01 -58181.38     0.00
25%    9.197777e+12 -5.300000e-01  3.453406e+06  -3332.18     0.00
50%    7.307665e+13  9.700000e-01  1.167844e+08   -142.11     0.08
75%    1.604120e+14  1.880000e+00  5.349228e+14    -18.20     0.40
max    1.133854e+15  2.954205e+16  9.279148e+15     14.85     1.06


## [13] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import numpy as np, pandas as pd
from scipy import stats
df = pd.read_csv('data/blocks.csv')
Z=[]
props=[]
for b,s in df.groupby('block')['x']:
    x=s.values; med=np.median(x); mad=np.median(np.abs(x-med))*1.4826
    if mad<1e-12: mad=np.std(x)
    z=(x-med)/mad
    Z.append(z)
    # skewness proxy: (q90-ish - med)/scale vs (med - q10)/scale using order stats
    xs=np.sort(x)
    up = xs[-1]-med; dn = med-xs[0]
    props.append(dict(block=b, skew_proxy=np.log((up+1e-12)/(dn+1e-12)), kurt_proxy=np.log(up/(np.percentile(x,75)-np.percentile(x,25)+1e-12))))
Z=np.concatenate(Z)
print("pooled z quantiles:", np.round(np.percentile(Z,[1,5,10,25,50,75,90,95,99]),2))
print("pooled z std, IQR:", Z.std().round(2), (np.percentile(Z,75)-np.percentile(Z,25)).round(2))
for dfree in [1,2,3,4,5,8,15,100]:
    tq = stats.t.ppf([0.01,0.05,0.1,0.25,0.5,0.75,0.9,0.95,0.99], dfree)
    print(dfree, np.round(tq,2))
p=pd.DataFrame(props)
print(p.describe().round(2))
# how many blocks have max z > 3,5,10
print("blocks with max z>3:", (np.array([zz.max() for zz in np.split(Z,100)])>3).sum())
EOF
```

## [14] tool

pooled z quantiles: [-4.14 -1.92 -1.31 -0.67  0.    0.68  1.47  2.5   6.67]
pooled z std, IQR: 2.05 1.35
1 [-31.82  -6.31  -3.08  -1.     0.     1.     3.08   6.31  31.82]
2 [-6.96 -2.92 -1.89 -0.82  0.    0.82  1.89  2.92  6.96]
3 [-4.54 -2.35 -1.64 -0.76  0.    0.76  1.64  2.35  4.54]
4 [-3.75 -2.13 -1.53 -0.74  0.    0.74  1.53  2.13  3.75]
5 [-3.36 -2.02 -1.48 -0.73  0.    0.73  1.48  2.02  3.36]
8 [-2.9  -1.86 -1.4  -0.71  0.    0.71  1.4   1.86  2.9 ]
15 [-2.6  -1.75 -1.34 -0.69  0.    0.69  1.34  1.75  2.6 ]
100 [-2.36 -1.66 -1.29 -0.68  0.    0.68  1.29  1.66  2.36]
        block  skew_proxy  kurt_proxy
count  100.00      100.00      100.00
mean    50.50        0.25        0.55
std     29.01        0.77        0.69
min      1.00       -2.05       -0.74
25%     25.75       -0.21        0.12
50%     50.50        0.16        0.44
75%     75.25        0.70        0.80
max    100.00        2.48        3.19
blocks with max z>3: 20


## [15] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > mcmc_tpt.py <<'EOF'
import numpy as np, pandas as pd, time, sys
from scipy import special, stats

rng = np.random.default_rng(12345)
df = pd.read_csv('data/blocks.csv')
blocks = list(dict.fromkeys(df.block))
Y = np.array([df.loc[df.block==b,'x'].values for b in blocks])   # (B,10)
m = np.array([len(df.loc[df.block==b]) for b in blocks])*0 + 0
# population sizes
import re
txt = open('data/task.txt').read()
ms = dict((int(a),int(c)) for a,c in re.findall(r'Block (\d+) \(population size m = (\d+)\)', txt))
m = np.array([ms[b] for b in blocks], float)
B, n = Y.shape
print("B,n",B,n, "m range",m.min(),m.max())

rhos = np.array([0.2,0.4,0.7,1.0,1.4,2.5,5.0])
nus  = np.array([1.0,1.5,2.0,3.0,4.5,7.0,12.0,25.0,80.0])
RHO = np.repeat(rhos, len(nus))
NU  = np.tile(nus, len(rhos))
G = len(RHO)
logC = special.gammaln((NU+1)/2) - special.gammaln(NU/2) - 0.5*np.log(NU*np.pi)
C2  = (NU+1)/2

def logdens(mu, logsig):
    sig = np.exp(logsig)
    sl = 2*sig[:,None]/(1+RHO[None,:])          # (B,G)
    sr = sl*RHO[None,:]
    d = Y - mu[:,None]                           # (B,10)
    z = np.where(d[:,None,:] < 0, d[:,None,:]/sl[:,:,None], d[:,None,:]/sr[:,:,None])
    return logC[None,:,None] - C2[None,:,None]*np.log1p(z*z/NU[None,:,None]) - logsig[:,None,None]

# init
med = np.median(Y,axis=1)
mad = np.median(np.abs(Y-med[:,None]),axis=1)*1.4826
iqr = (np.percentile(Y,75,axis=1)-np.percentile(Y,25,axis=1))/1.349
scale0 = np.maximum.reduce([mad, iqr, np.ones(B)*1e-6])
mu = med.copy(); logsig = np.log(scale0)
eta = 30.0
w0 = np.ones(G)/G
pi = w0.copy()
g = rng.integers(0,G,size=B)

T = int(sys.argv[1]) if len(sys.argv)>1 else 6000
burn = T//2
thin = 10
s_mu = 0.7*scale0.copy()
s_sig = np.ones(B)*0.4
acc_mu = np.zeros(B); acc_sig=np.zeros(B); tries_mu=np.zeros(B); tries_sig=np.zeros(B)
draws_mu=[]; draws_ls=[]; draws_g=[]
t0=time.time()
for it in range(T):
    # --- update mu and log sigma (joint RW) ---
    mu_p = mu + s_mu*rng.standard_normal(B)
    ls_p = logsig + s_sig*rng.standard_normal(B)
    ld_old = logdens(mu, logsig); ld_new = logdens(mu_p, ls_p)
    # log mixture
    lm_old = special.logsumexp(ld_old.sum(axis=2) + np.log(pi)[None,:], axis=1)
    lm_new = special.logsumexp(ld_new.sum(axis=2) + np.log(pi)[None,:], axis=1)
    # weak priors
    lp_old = -0.5*((mu-med)/(10*scale0))**2 - 0.5*((logsig-np.log(scale0))/2.0)**2
    lp_new = -0.5*((mu_p-med)/(10*scale0))**2 - 0.5*((ls_p-np.log(scale0))/2.0)**2
    loga = lm_new + lp_new - lm_old - lp_old
    a = np.log(rng.random(B)) < loga
    mu[a]=mu_p[a]; logsig[a]=ls_p[a]
    acc_mu += a; tries_mu += 1
    # --- shape assignment given (mu,logsig) ---
    ld = logdens(mu, logsig)
    lg = ld.sum(axis=2) + np.log(pi)[None,:]
    lg -= lg.max(axis=1, keepdims=True)
    p = np.exp(lg); p /= p.sum(axis=1,keepdims=True)
    u = rng.random((B,1))
    g = (np.cumsum(p,axis=1) < u).sum(axis=1)
    g = np.minimum(g, G-1)
    # --- update pi ---
    counts = np.bincount(g, minlength=G).astype(float)
    pi = rng.dirichlet(counts + eta*w0)
    # adapt
    if it>=200 and it%100==0:
        rate = acc_mu/tries_mu
        s_mu *= np.exp(np.clip(0.1*(rate-0.3), -0.2, 0.2))
        acc_mu[:]=0; tries_mu[:]=0
    if it>=burn and it%thin==0:
        draws_mu.append(mu.copy()); draws_ls.append(logsig.copy()); draws_g.append(g.copy())
print("time", time.time()-t0, "iters", T)
DM = np.array(draws_mu); DL = np.array(draws_ls); DG = np.array(draws_g)
np.savez('tpt_draws.npz', mu=DM, ls=DL, g=DG, RHO=RHO, NU=NU, m=m, blocks=np.array(blocks))
print("draws", DM.shape)
# quick summary of shapes
cnt = np.bincount(DG.ravel(), minlength=G)/DG.size
top = np.argsort(-pi)[:10]
for j in top:
    print(f"rho={RHO[j]:.2f} nu={NU[j]:.1f} pi={pi[j]:.3f}")
print("mean shape rho", np.sum(pi*RHO), "nu", np.sum(pi*NU))
EOF
time timeout 900 python3 mcmc_tpt.py 4000
```

## [16] tool


real	0m18.765s
user	0m18.708s
sys	0m0.340s

B,n 100 10 m range 250.0 594.0
time 17.677711963653564 iters 4000
draws (200, 100)
rho=1.00 nu=1.5 pi=0.154
rho=1.40 nu=3.0 pi=0.093
rho=2.50 nu=80.0 pi=0.074
rho=1.40 nu=80.0 pi=0.068
rho=5.00 nu=12.0 pi=0.065
rho=2.50 nu=3.0 pi=0.060
rho=2.50 nu=12.0 pi=0.048
rho=1.00 nu=2.0 pi=0.047
rho=0.70 nu=80.0 pi=0.040
rho=5.00 nu=7.0 pi=0.033
mean shape rho 1.854218797236491 nu 22.406239491890922


## [17] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > predict_tpt.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats, special
d = np.load('tpt_draws.npz')
DM, DL, DG = d['mu'], d['ls'], d['g']
RHO, NU, m, blocks = d['RHO'], d['NU'], d['m'], d['blocks']
D, B = DM.shape
rng = np.random.default_rng(999)

def tpt_quantile(p, rho, nu):
    # p array, rho/nu scalars (per draw)
    sl = 2.0/(1+rho); sr = sl*rho
    q = np.empty_like(p)
    left = p < 1/(1+rho)
    ql = stats.t.ppf(p[left]*(1+rho)/2, nu)
    q[left] = sl*ql
    pr = 0.5 + (p[~left]-1/(1+rho))*(1+rho)/(2*rho)
    qr = stats.t.ppf(pr, nu)
    q[~left] = sr*qr
    return q

taus = [0.90, 0.95, 0.99]
res = {t: np.zeros((D,B)) for t in taus}
for i in range(D):
    rho = RHO[DG[i]]; nu = NU[DG[i]]
    for t in taus:
        k = int(np.clip(round(t*m),1,m))
        U = rng.beta(k, m-k+1)
        res[t][i] = DM[i] + np.exp(DL[i])*tpt_quantile(U, rho, nu)
out = pd.DataFrame({'block':blocks})
for t in taus:
    out[f'q{int(t*100)}'] = np.quantile(res[t], t, axis=0)
out['lo'] = np.quantile(res[0.95], 0.025, axis=0)
out['hi'] = np.quantile(res[0.95], 0.975, axis=0)
# also posterior medians for comparison
for t in taus:
    out[f'med{int(t*100)}'] = np.median(res[t], axis=0)
pd.set_option('display.width',250); pd.set_option('display.max_rows',200)
print(out.round(3).to_string(index=False))
out.to_csv('pred_tpt.csv', index=False)
EOF
python3 predict_tpt.py
```

## [18] tool

Traceback (most recent call last):
  File "/workspace/predict_tpt.py", line 26, in <module>
    k = int(np.clip(round(t*m),1,m))
                    ^^^^^^^^^^
TypeError: type numpy.ndarray doesn't define __round__ method



## [19] assistant

**[reasoning]**

> rt1.1.gsxaPgHX5gJOLItUHrvYLNSnticUSW0ThHhHG8BrNjjZ3i9/1KEm9/qf9LLBa65qcNwdDwTG5WDHWtytvKlIRsrF0PZFdzzc5Re4DuCsqLR4aJx4ZqmTWofoo85HrEwUK0Xa0lj3dCqy6/DJbWUbZZCa7GKsvMPT56y+gUBJ6TXmVOba4BJunttEQJr7zmiDyPPOQA9aHVOF7JVZtdxAsVnKInpr9niqn7XUB8VmJ5zpaJKvTyqAlDOWA9SqmAjlw/8+StLsSaF/WJA=

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sed -i 's/k = int(np.clip(round(t\*m),1,m))/k = np.clip(np.round(t*m).astype(int),1,m.astype(int))/' predict_tpt.py
python3 predict_tpt.py
```

## [20] tool

Traceback (most recent call last):
  File "/workspace/predict_tpt.py", line 28, in <module>
    res[t][i] = DM[i] + np.exp(DL[i])*tpt_quantile(U, rho, nu)
                                      ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/predict_tpt.py", line 14, in tpt_quantile
    ql = stats.t.ppf(p[left]*(1+rho)/2, nu)
                     ~~~~~~~^^~~~~~~
ValueError: operands could not be broadcast together with shapes (0,) (100,) 



## [21] assistant

**[reasoning]**

> rt1.1.DN1J5D0K/S3TZ5O3PPH+KxAyWXhdHAfapzjMV5lYx1CeiHDv1G8INtfY/EKX0oFdubZ1kCwZuGtTr3S3o1UKFuirf/FZ+Fh6PlSwyPct70qmtLcHp3e7DvHZxxcepQJa4oLzXBAwjr4uHJ379ILv5AVDZstlqqucAgKG1u75HaP4n9GlR+Lt715iex6zvJU52IAfJZmQcOVVBBGkU1TiNUHfEfshg/PRJffJt6LNsooyowbKrAQpXzkt94k5gFoQZFc2Vfq9pv5cNc0G/xJteijDlfzEu/rcmaY7c6ue1z/YKSLXZACCFjf0APkK3rbbUS3qhynNGOstK7wlpocuYMfjc5B2FNZMONOc5d1T4DFjiMynbT62J5dFK9RHrVLSQBBim8HUlSzdUvkh1EUT7cpAfCxWAMTjFTmnbboLD8OG6VDZzeRi5uGnj1QVgmTPTSA5Vwtrw2fYv0kieuORK8Y8Vy+9GveEfeOJvFYu4SEiWt3W13w9aav1nGQ6NdpksSn2laOoGH3Fu/YdkF1gJjbV/LRF5kzvxciwFkAAPot7NQDlme8lCX+qsTVz/ktip97GQZmUX1jO4Uc2/MLj85ig4VH3sfyRwfXTa1CeBDr9zQhB/+geadz35+hvpPNRqVZjn9p19WlAF2wl0pa+nQkCmf10ne9pKOl3UTKIJwTQa5CBNmtA9IzqDUciw8KUTY/pqi1YkZDkoPnRvCjUHQt7dx7mMrwQ6z+xXv72qfGj+O5uPyusQJEyPuJoIUMjLB5S5Bbx6FmwYmwPv7hF8Q==

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import re
src = open('predict_tpt.py').read()
old = '''def tpt_quantile(p, rho, nu):
    # p array, rho/nu scalars (per draw)
    sl = 2.0/(1+rho); sr = sl*rho
    q = np.empty_like(p)
    left = p < 1/(1+rho)
    ql = stats.t.ppf(p[left]*(1+rho)/2, nu)
    q[left] = sl*ql
    pr = 0.5 + (p[~left]-1/(1+rho))*(1+rho)/(2*rho)
    qr = stats.t.ppf(pr, nu)
    q[~left] = sr*qr
    return q'''
new = '''def tpt_quantile(p, rho, nu):
    sl = 2.0/(1+rho); sr = sl*rho
    ql = sl*stats.t.ppf(np.clip(p*(1+rho)/2, 1e-12, 1-1e-12), nu)
    pr = 0.5 + (p-1/(1+rho))*(1+rho)/(2*rho)
    qr = sr*stats.t.ppf(np.clip(pr, 1e-12, 1-1e-12), nu)
    return np.where(p < 1/(1+rho), ql, qr)'''
open('predict_tpt.py','w').write(src.replace(old,new))
EOF
python3 predict_tpt.py
```

## [22] tool

 block      q90      q95       q99      lo       hi    med90    med95    med99
     1  100.108  160.520   737.671  45.696  194.409   59.114   81.297  114.591
     2   87.563  140.023  1113.547  54.728  175.106   64.363   80.885  132.061
     3  105.107  191.842   700.764  33.608  221.546   62.128   83.945  135.691
     4   36.164   82.004   448.825  -8.762   98.132    5.639   19.186   52.404
     5   28.613   50.386   205.078   8.158   59.049   14.259   20.926   34.298
     6   52.493   77.293   265.673  33.222   78.933   38.625   45.506   59.710
     7    5.993   10.724    65.666   2.035   12.736    3.326    4.615    6.831
     8    9.362   13.597    71.669   4.795   15.906    6.457    7.951   11.047
     9   18.884   33.091   184.380   9.438   40.059   12.977   16.612   23.288
    10   16.152   25.580   107.360   7.685   29.304   10.330   13.357   19.259
    11    5.730    8.483    59.127   3.433   10.933    4.114    5.008    6.796
    12    4.651    8.769    79.282   1.585   11.362    2.548    3.821    8.719
    13  320.131  496.447  2308.266 152.170  620.375  209.972  264.160  391.252
    14  127.689  248.527  1430.012  42.939  328.724   69.311   99.839  174.382
    15   49.981   86.990   578.189  19.864   97.025   32.743   41.034   62.460
    16    2.988    4.673    19.739   1.384    5.164    1.960    2.489    3.802
    17   93.572  183.350  3235.523  34.718  212.698   49.847   67.046  105.681
    18   66.068  126.256   523.461  27.074  150.836   39.787   54.063   94.054
    19  398.397  664.912  2264.150 194.720  843.763  255.237  316.187  456.259
    20    8.814   14.768    76.652   3.863   19.977    5.620    7.448   12.225
    21   74.438  115.582   691.478  35.956  147.703   47.627   58.908   85.456
    22   79.984  104.257   582.530  57.286  117.834   64.966   72.715   92.481
    23    1.811    2.557     8.531   1.127    2.787    1.338    1.531    1.994
    24  204.285  326.493  1524.877  93.581  377.625  131.321  165.550  244.308
    25   83.129  143.230   709.448  36.879  159.263   46.872   57.526   84.449
    26    2.359    3.685    18.168   1.156    4.392    1.568    1.863    2.715
    27  366.719  637.821  1551.997 115.658  676.306  191.434  245.096  369.684
    28  137.413  261.519  1989.922  25.400  303.485   64.885  107.598  291.697
    29   66.086  114.960   957.035  27.990  145.568   39.805   52.971   89.451
    30    2.571    3.917    12.996   1.408    4.223    1.781    2.187    2.907
    31   33.773   51.229   210.220  19.048   55.974   24.270   29.072   39.766
    32   12.592   21.162    68.662   6.827   21.970    8.369   10.535   14.684
    33   48.142   73.072   259.078  24.711   92.478   32.894   41.075   55.821
    34   72.593  113.367   775.038  29.494  137.272   44.780   58.012   87.330
    35    3.455    5.488    28.098   1.070    7.032    2.003    2.702    4.332
    36    4.989    9.301    34.501   2.040   11.651    3.190    4.178    6.126
    37  116.762  147.973   426.985  92.350  171.553   99.684  108.272  129.724
    38   11.185   25.345   195.768   4.355   28.360    6.322    9.441   24.407
    39   63.603  113.735   739.089  20.297  141.869   29.282   37.403   60.167
    40    1.156    1.439     5.329   0.892    1.880    0.985    1.076    1.281
    41  128.595  197.982   563.620  63.266  221.082   84.288  105.709  158.207
    42  164.382  236.389   726.930 110.335  284.195  128.814  148.666  191.097
    43  101.303  222.213   778.890  36.773  260.913   57.104   79.054  132.142
    44    3.899    5.867    15.230   2.597    6.191    2.962    3.394    4.299
    45  267.648  505.936  2658.804  89.553  637.934  144.680  215.056  354.687
    46    0.455    0.917     6.708   0.163    1.083    0.268    0.379    0.655
    47    7.750   17.882   155.929   2.893   20.726    4.070    6.449   17.208
    48   17.847   27.556    82.171   7.256   32.174   10.968   13.747   20.374
    49   15.209   27.833   223.731   5.512   36.048    8.763   12.451   23.239
    50   82.614  134.262   828.519  43.638  159.644   57.228   70.076  106.044
    51   13.832   24.379   127.621   4.964   28.762    7.220    9.585   14.478
    52   10.944   16.484    76.610   5.684   19.093    7.863    9.772   14.416
    53    5.158    8.785    32.480   2.925    9.812    3.537    4.309    5.640
    54   12.442   22.851    78.947   4.029   30.126    6.708    9.026   13.455
    55  116.354  171.721  1099.010  64.079  207.721   80.265   98.416  133.347
    56  285.253  507.411  3024.929 107.865  665.776  157.362  217.601  351.069
    57  185.202  274.113   942.781 103.055  300.554  136.435  163.427  227.353
    58   42.745   71.377   429.122  18.020   86.661   26.892   33.783   50.366
    59  313.780  494.940  2394.700 157.364  556.073  206.445  243.448  349.096
    60   21.070   33.232   347.747   9.407   43.168   13.230   17.996   29.014
    61    7.038   13.210   123.871   3.556   14.897    5.064    6.218    9.907
    62  184.814  316.947  1301.631  83.733  350.616  115.983  146.806  224.117
    63   57.442   94.531   697.446  23.364  132.576   34.002   46.794   76.603
    64  103.108  169.887   660.944  29.782  209.440   52.683   72.728  108.522
    65  257.548  407.554  2149.987 111.484  512.023  157.920  194.545  280.823
    66    4.824    7.509    26.138   2.190    8.572    3.081    3.858    6.088
    67   76.662  110.862   531.154  44.871  156.261   54.754   63.930   83.986
    68  309.093  508.494  1943.864 158.762  591.973  213.201  265.743  385.804
    69    4.269    7.923    27.869   1.441    9.741    2.634    3.390    4.950
    70   20.911   35.248   170.403   5.534   54.636   10.672   14.739   28.195
    71   67.080  134.915   978.420  14.535  157.372   38.742   57.125  107.718
    72  198.654  354.617  1678.764  93.678  440.917  116.555  147.973  217.085
    73   35.210   53.536   289.171  12.521   65.606   20.168   28.594   49.664
    74    3.317    5.486    35.152   1.632    6.760    2.013    2.522    3.899
    75    9.194   19.367   167.023   2.336   22.265    4.458    7.009   13.405
    76   24.364   38.753   159.843   9.834   47.041   14.263   19.307   30.802
    77  102.458  222.969  1600.437  18.071  254.568   49.033   75.444  161.531
    78  425.959  731.802  2611.548 162.655 1014.473  265.241  356.078  577.360
    79   68.959  113.572   322.266  24.331  131.558   37.944   49.559   71.731
    80    1.746    2.506     7.005   1.170    2.834    1.381    1.593    2.093
    81   13.970   25.306   143.796   3.690   30.635    6.216   10.481   21.737
    82    4.394    7.577    57.478   1.794   11.995    2.642    3.283    5.624
    83    6.962   15.120    95.934   2.087   16.207    3.552    5.206   10.930
    84   64.685   97.908   436.412  32.468  130.165   45.240   55.923   74.923
    85    2.660    5.143    32.501   0.431    8.078    1.049    1.710    3.069
    86  462.974  737.514  3797.099 213.313  845.588  286.354  357.454  554.787
    87    0.759    1.376     7.698   0.272    1.644    0.430    0.580    0.813
    88   18.310   28.325   126.759  11.261   32.779   13.188   15.870   21.760
    89   92.358  123.324   281.857  59.387  129.816   69.606   79.495  101.467
    90    9.034   15.027   107.487   3.980   18.861    5.706    7.676   12.418
    91   61.821  100.186   772.086  28.107  111.961   39.269   53.717  118.204
    92 1577.949 2566.795 13377.143 718.933 3025.882 1041.854 1401.169 2032.033
    93    0.960    1.696    19.141   0.282    2.146    0.526    0.690    1.128
    94   29.641   57.162   353.295  10.097   67.556   16.684   21.396   34.939
    95    3.766    6.033    22.987   1.731    6.894    2.531    3.177    4.476
    96   86.217  127.858   685.567  48.947  151.846   59.104   77.050  112.191
    97  458.191  782.409  2324.264 124.030  855.793  282.160  370.759  613.489
    98   48.122   72.280   335.413  25.471   88.637   32.502   38.549   52.675
    99  119.052  242.910  4219.550  32.887  274.620   61.294   92.548  187.230
   100   37.962   60.342   433.597  12.749   85.063   20.491   27.635   47.125


## [23] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; timeout 1200 python3 mcmc_tpt.py 20000 && ls -la tpt_draws.npz
```

## [24] tool

B,n 100 10 m range 250.0 594.0
time 112.97984480857849 iters 20000
draws (1000, 100)
rho=2.50 nu=80.0 pi=0.176
rho=1.00 nu=12.0 pi=0.145
rho=0.70 nu=7.0 pi=0.094
rho=5.00 nu=80.0 pi=0.057
rho=1.00 nu=1.0 pi=0.041
rho=5.00 nu=12.0 pi=0.038
rho=0.70 nu=2.0 pi=0.028
rho=2.50 nu=25.0 pi=0.027
rho=2.50 nu=12.0 pi=0.027
rho=1.40 nu=80.0 pi=0.027
mean shape rho 1.8785002744200705 nu 28.30271724699619
-rw-r--r-- 1 root root 2404288 Dec 15 19:25 tpt_draws.npz


## [25] assistant

**[reasoning]**

> rt1.1.r/k4U8zTL6EWUrhqKbTH/EDQpDoBiVyyYZ5OBXvhWEDqC7wsF3Bmq8TzvBohp6DO490plCg2cLQfWweS5jkjfAK3ZljjSSIHxZuIGcaWp37SEsHjOGyH6k44J+tQrCYs7fJh0bRspbPE0uOtjSIWzCmqR0b7Qm97CLbtplEWYowKYfujd6z0F2ttFBiUiMmmiW7s+rP09iDZrEcrPnl+6TxNwwG/OpZWbyq20fZ4pc1R3op9HD/LFmhvEvES+KtGpYfqqwiRlyR7uBqR2mFbQweM8lg7SLoiBllDM4QCGx9Q3Dy+t3v/TlMIDtr+hjvEgan/7rjf4694gRIZzq3ucg2LkHHkb2CoXu1JeLR2BrsRZAqFqZkE8C9IpQx8zjbQe3HBU5JsStZLNil40o9Z2VAYd5Iad84zPIhErNdgnQ4sWJoxteKEUxYWaUpA9SFSk26ANeGeL28qVRsK4BFTeMU+uEGYsEDdlLIMhRSEBmwhvuYsh2bopyZuUUiid+W295q2g/UzyGDk7QfutU2WiLLSQmFk/W4a6XkNdVxIyunYnJdg+SPA1oHV4C/LgWElN0bTfsBT1OsWeC2Am+JFeOoL5D6JbKS88xS6nYKxRiniLWMxfVeFQ1RuK+qA+mf4dy+L/1A42kDLcviPCXTkn1qUQO0zvJzLFnM8bS/0teBuUkpQBHn5ZtS+5p72Jh3VmX5GOuS6ZpALL5mS68uwDYAaAOjTIBul2ocJdW9kOTjO2YhNPcQsPdv6jcsWhNIndR6SSJG8qrbXur/sQqmiDB5FjbhhLPLi8zKIWe45wCMLimH8kRmXFUg8YwBhhklulmg+crb5D79rjWX4V1QtxpG6AJCDQNuPa/+IcZHuBBAUlTn4ZS7J50V4Ee+s2GqIlgZq7QaI2z98Ii+bXEDFWbC6U7WwYC5r7HkNGJZG1PKrbroC42VWr3/ZQiHqISBAtjlC3ZBDp0FYWXyG86NyTWA+s0PDPtggjgwnKuB3/fab5D4qkKevsOOXo19tJ6V53OibmoJYVHgaVPQeQZ5VwJLymNkeyrfZa9XbhXqlSL5SD57hPd2L4NwkCV4tLHIUKXApuhXnVlUgkyR4SqTLqO8gu6d1eXa/uLaz+3Q0AVAJKLwPtzjGGzzVV8xJHfYfsTgNRPXUA0Bo7Ef8Qvhf0E7NTdHcibZmHtcroXE/8wQUW6LS0Aj2SZ5N1ICuj5iQantR371QtMLtbNOfGS/rm3Lhe0/sx0S64ZcuLjM6/r3hUWzJl6RIYjJPrPQYZkWsZHvKWUICDsYX3XslEa3ClWKKzlxrH4bu8sSGxFXpXVnlfz2EBAEWP7AsIeYi7S4FdXI6fjdMe0BIPjoNRTykZ4fcS1qZIMukOZw+sm/ozY1svUR2ZghjBN4nTSKLZ6J8d+QKPOA5jYQZC8HwA9z/P1L0eWPB07+Pq1+iT9L2VIVMd86nW4ugoax9mcZqNVYtECkjNIM6Ygyk/5XGB7qu6Q4CoM6JmRLXocd1cYamZ12Or/D7KajQgkeAJZCWCYzhIAXbuNq6cZotpy3684IOxcmxUwt9RJjAZqqTm/9u6oLQtw1/cu/neftPkvEDlv2l+8gj4X3XUjaBAO70j5b23CKabdWk/DuF3DenFN9oCFbALBaLW1ricRKRZ8FnJrZp8JRk8AWRVwaCFRUlIU2kSGx6ZKoSNYhMu62HCg3HdOjJ1cRKRFR8PmsTBLOunFZU0upNMjgG2MxRpF3YRUXNpTLx8iJrl4Aq5uqwbA==

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > loo_check.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats, special
d = np.load('tpt_draws.npz')
DM, DL, DG = d['mu'], d['ls'], d['g']
RHO, NU = d['RHO'], d['NU']
blocks = d['blocks']
df = pd.read_csv('data/blocks.csv')
Y = np.array([df.loc[df.block==b,'x'].values for b in blocks])
D, B = DM.shape

def side_params(rho):
    sl = 2.0/(1+rho); sr = sl*rho
    return sl, sr

pits = []
loo_ll = []
for i in range(10):
    y = Y[:,i][:,None]  # (B,1)
    mu = DM.T; ls = DL.T; g = DG.T  # (B,D)
    sig = np.exp(ls)
    rho = RHO[g]; nu = NU[g]
    sl, sr = side_params(rho)
    diff = y - mu
    side_scale = np.where(diff<0, sl, sr)
    z = diff/side_scale
    ll = (special.gammaln((nu+1)/2)-special.gammaln(nu/2)-0.5*np.log(nu*np.pi)
          -(nu+1)/2*np.log1p(z*z/nu) - ls)
    # PIT
    F = np.where(diff<0, (2/(1+rho))*stats.t.cdf(z, nu), 1/(1+rho)+(2*rho/(1+rho))*(stats.t.cdf(z,nu)-0.5))
    # importance weights
    lw = -ll
    lw -= lw.max(axis=1, keepdims=True)
    w = np.exp(lw)
    w /= w.sum(axis=1, keepdims=True)
    # truncate weights
    cap = 0.5
    w = np.minimum(w, cap); w /= w.sum(axis=1, keepdims=True)
    pit = (w*F).sum(axis=1)
    pits.append(pit)
    loo_ll.append(-np.log(np.exp(lw - lw.max(axis=1,keepdims=True)).mean(axis=1)) - lw.max(axis=1))
pits = np.concatenate(pits); loo_ll=np.concatenate(loo_ll)
print("LOO total loglik:", loo_ll.sum().round(2), " mean:", loo_ll.mean().round(3))
print("PIT deciles:", np.round(np.percentile(pits, np.arange(0,101,10)),3))
print("PIT mean, sd:", pits.mean().round(3), pits.std().round(3))
print("frac PIT<0.05:", (pits<0.05).mean().round(3), " >0.95:", (pits>0.95).mean().round(3))
print("frac PIT<0.1:", (pits<0.1).mean().round(3), " >0.9:", (pits>0.9).mean().round(3))
# histogram
h,_ = np.histogram(pits, bins=10, range=(0,1))
print("hist:", h)
EOF
python3 loo_check.py
```

## [26] tool

LOO total loglik: 5849.13  mean: 5.849
PIT deciles: [0.    0.    0.    0.    0.156 0.471 0.887 1.    1.    1.    1.   ]
PIT mean, sd: 0.501 0.451
frac PIT<0.05: 0.375  >0.95: 0.379
frac PIT<0.1: 0.387  >0.9: 0.397
hist: [387  26  24  36  37  19  27  25  22 327]


## [27] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import numpy as np
from scipy import stats, integrate
# check two-piece t pdf/cdf consistency
rho, nu = 2.5, 4.0
sl = 2/(1+rho); sr = sl*rho
def pdf(x):
    z = (x-0)/ (sl if x<0 else sr)
    return stats.t.pdf(z, nu)/1.0  # 1/sigma with sigma=1
def cdf_num(x): return integrate.quad(pdf, -np.inf, x)[0]
for x in [-3., -1., -0.2, 0.3, 1., 5.]:
    z = x/(sl if x<0 else sr)
    F = (2/(1+rho))*stats.t.cdf(z,nu) if x<0 else 1/(1+rho)+(2*rho/(1+rho))*(stats.t.cdf(z,nu)-0.5)
    print(x, F, cdf_num(x), pdf(x))
print("integral over R:", integrate.quad(pdf,-np.inf,np.inf)[0])
EOF
```

## [28] tool

-3.0 0.001799200194140963 0.001799200194140963 0.0021441381165818786
-1.0 0.044290346040619114 0.04429034604061914 0.09052845195941457
-0.2 0.21256875466321476 0.21256875466321476 0.34775996642744544
0.3 0.3971925174128712 0.39719251752212503 0.3648602328897064
1.0 0.6267855960046785 0.6267855960046772 0.2809088317119511
5.0 0.982217026099841 0.9822170260999907 0.011273216114143437
integral over R: 0.9999999999999999


## [29] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > loo_diag.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats, special
d = np.load('tpt_draws.npz')
DM, DL, DG = d['mu'], d['ls'], d['g']; RHO, NU = d['RHO'], d['NU']; blocks = d['blocks']
df = pd.read_csv('data/blocks.csv')
Y = np.array([df.loc[df.block==b,'x'].values for b in blocks])
D, B = DM.shape
allpit=[]; alless=[]; allmax=[]; rows=[]
for i in range(10):
    y = Y[:,i][:,None]; mu = DM.T; ls = DL.T; g = DG.T
    sig = np.exp(ls); rho = RHO[g]; nu = NU[g]
    sl = 2/(1+rho); sr = sl*rho; diff = y-mu
    z = diff/np.where(diff<0, sl, sr)
    ll = (special.gammaln((nu+1)/2)-special.gammaln(nu/2)-0.5*np.log(nu*np.pi)
          -(nu+1)/2*np.log1p(z*z/nu) - ls)
    F = np.where(diff<0, (2/(1+rho))*stats.t.cdf(z,nu), 1/(1+rho)+(2*rho/(1+rho))*(stats.t.cdf(z,nu)-0.5))
    lw = -ll; lw -= lw.max(axis=1,keepdims=True); w = np.exp(lw); w/=w.sum(axis=1,keepdims=True)
    ess = 1/np.sum(w**2,axis=1); mx = w.max(axis=1)
    pit = (w*F).sum(axis=1)
    allpit.append(pit); alless.append(ess); allmax.append(mx)
    for b in range(B):
        rows.append(dict(block=blocks[b], i=i, y=Y[b,i], pit=pit[b], ess=ess[b], wmax=mx[b]))
allpit=np.concatenate(allpit); alless=np.concatenate(alless); allmax=np.concatenate(allmax)
r=pd.DataFrame(rows)
print("ESS median/min:", np.median(alless).round(1), alless.min().round(1))
print("wmax median/p90/max:", np.median(allmax).round(2), np.percentile(allmax,90).round(2), allmax.max().round(3))
# worst blocks by mean |pit-0.5|
r['dev']=(r.pit-0.5).abs()
print(r.groupby('block').dev.mean().sort_values(ascending=False).head(15))
print(r[r.block.isin([38,40,92,17,48])][['block','y','pit','ess','wmax']].round(3).to_string(index=False))
EOF
python3 loo_diag.py
```

## [30] tool

ESS median/min: 1.1 1.0
wmax median/p90/max: 0.95 1.0 1.0
block
50    0.5
41    0.5
43    0.5
31    0.5
28    0.5
19    0.5
92    0.5
24    0.5
27    0.5
14    0.5
6     0.5
99    0.5
91    0.5
56    0.5
62    0.5
Name: dev, dtype: float64
 block        y   pit     ess  wmax
    17  -48.170 0.000   1.526 0.796
    38   -4.686 0.000   1.000 1.000
    40    0.378 0.421 901.778 0.003
    48    0.000 1.000   1.000 1.000
    92  -41.880 0.000   1.000 1.000
    17    1.770 1.000   1.000 1.000
    38    5.656 0.989   3.917 0.458
    40    0.308 0.395 900.497 0.003
    48    9.712 1.000   1.000 1.000
    92  155.500 0.000   1.000 1.000
    17   30.520 1.000   1.000 1.000
    38    0.674 0.053  10.260 0.230
    40    0.765 0.565 898.736 0.003
    48   -0.834 1.000   1.000 1.000
    92   18.740 0.000   1.000 1.000
    17   -6.730 0.000   1.000 1.000
    38    3.039 0.658  19.380 0.160
    40    0.986 0.648 896.754 0.003
    48   -3.105 0.001   1.003 0.998
    92   28.060 0.000   1.000 1.000
    17    1.896 1.000   1.000 1.000
    38    3.101 0.681  19.186 0.166
    40    0.845 0.594 897.494 0.003
    48   -8.858 0.000   1.000 1.000
    92  521.100 0.000   1.000 1.000
    17   49.620 1.000   1.000 1.000
    38    3.238 0.727  18.442 0.180
    40    0.799 0.577 898.214 0.003
    48   -6.394 0.000   1.003 0.999
    92 1218.000 1.000   1.001 0.999
    17    8.027 1.000   1.000 1.000
    38    2.909 0.608  19.388 0.145
    40    0.719 0.548 899.429 0.003
    48    6.693 1.000   1.000 1.000
    92  410.800 0.000   1.000 1.000
    17   54.610 1.000   1.000 1.000
    38    3.092 0.677  19.221 0.166
    40    0.696 0.539 899.764 0.003
    48   10.330 1.000   1.000 1.000
    92  478.800 0.000   1.000 1.000
    17  -49.360 0.000   1.387 0.841
    38    1.510 0.137  10.921 0.271
    40    0.415 0.435 902.022 0.003
    48    2.510 1.000   1.000 1.000
    92  -91.090 0.000   1.000 1.000
    17  -45.410 0.000   2.168 0.627
    38   35.600 1.000   1.000 1.000
    40    0.916 0.621 896.626 0.003
    48    0.000 1.000   1.000 1.000
    92 1435.000 1.000   1.000 1.000


## [31] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > ppcheck.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats, special
d = np.load('tpt_draws.npz')
DM, DL, DG = d['mu'], d['ls'], d['g']; RHO, NU = d['RHO'], d['NU']; blocks = d['blocks']
df = pd.read_csv('data/blocks.csv')
Y = np.array([df.loc[df.block==b,'x'].values for b in blocks])
D, B = DM.shape
rng = np.random.default_rng(7)
# simulate 10 draws per block per posterior draw, subsample draws
idx = rng.choice(D, size=400, replace=False)
stats_obs = {}
def stats_of(S):
    med = np.median(S, axis=1); q25,q75 = np.percentile(S,[25,75],axis=1); iqr=q75-q25
    mx = S.max(axis=1); mn = S.min(axis=1)
    return dict(up=(mx-med)/(iqr+1e-12), dn=(med-mn)/(iqr+1e-12), rng=(mx-mn)/(iqr+1e-12),
                skew=np.mean(((S-S.mean(axis=1,keepdims=True))/(S.std(axis=1,keepdims=True)+1e-12))**3,axis=1))
obs = stats_of(Y)
sims = {k: [] for k in obs}
for j in idx:
    mu=DM[j]; ls=DL[j]; g=DG[j]
    sig=np.exp(ls); rho=RHO[g]; nu=NU[g]
    sl=2/(1+rho); sr=sl*rho
    U = rng.random((B,10))
    # inverse cdf
    Z = np.empty((B,10))
    left = U < 1/(1+rho)[:,None]
    Zl = stats.t.ppf(np.clip(U*(1+rho)[:,None]/2,1e-12,1-1e-12), nu[:,None])
    Pr = 0.5 + (U-1/(1+rho)[:,None])*(1+rho)[:,None]/(2*rho[:,None])
    Zr = stats.t.ppf(np.clip(Pr,1e-12,1-1e-12), nu[:,None])
    Z = np.where(left, sl[:,None]*Zl, sr[:,None]*Zr)
    S = mu[:,None] + sig[:,None]*Z
    st = stats_of(S)
    for k in sims: sims[k].append(st[k])
res=[]
for k in obs:
    sim = np.array(sims[k])  # (ndraw, B)
    lo = np.percentile(sim, 5, axis=0); hi=np.percentile(sim,95,axis=0)
    outside = ((obs[k]<lo)|(obs[k]>hi)).mean()
    pval = (sim < obs[k][None,:]).mean(axis=0)
    res.append((k, outside, np.mean(np.minimum(pval,1-pval)<0.05)))
for k,o,p in res:
    print(f"{k}: frac outside 90% predictive band = {o:.3f}, frac two-sided p<0.05 = {p:.3f}")
# look at specific blocks
k='up'; sim=np.array(sims[k])
for b in [38,40,92,17,48,4,22,37,89,80]:
    j=blocks.tolist().index(b)
    print(f"block {b}: obs up={obs[k][j]:.2f}  pred 5/50/95 = {np.percentile(sim[:,j],[5,50,95]).round(2)}")
EOF
python3 ppcheck.py
```

## [32] tool

up: frac outside 90% predictive band = 0.020, frac two-sided p<0.05 = 0.010
dn: frac outside 90% predictive band = 0.030, frac two-sided p<0.05 = 0.030
rng: frac outside 90% predictive band = 0.060, frac two-sided p<0.05 = 0.060
skew: frac outside 90% predictive band = 0.010, frac two-sided p<0.05 = 0.010
block 38: obs up=24.21  pred 5/50/95 = [ 0.62  1.91 23.72]
block 40: obs up=0.70  pred 5/50/95 = [0.56 1.31 3.94]
block 92: obs up=2.35  pred 5/50/95 = [0.73 1.64 5.33]
block 17: obs up=0.87  pred 5/50/95 = [0.58 1.38 4.47]
block 48: obs up=1.26  pred 5/50/95 = [0.61 1.41 5.22]
block 4: obs up=1.25  pred 5/50/95 = [0.62 1.51 4.12]
block 22: obs up=1.38  pred 5/50/95 = [0.61 1.51 4.54]
block 37: obs up=1.47  pred 5/50/95 = [0.77 1.5  4.5 ]
block 89: obs up=1.71  pred 5/50/95 = [0.65 1.46 4.92]
block 80: obs up=2.18  pred 5/50/95 = [0.62 1.48 4.99]


## [33] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > mcmc_gen.py <<'EOF'
import numpy as np, pandas as pd, time, sys, json, re
from scipy import special

def run(cfg):
    rng = np.random.default_rng(cfg.get('seed',12345))
    df = pd.read_csv('data/blocks.csv')
    blocks = list(dict.fromkeys(df.block))
    Y = np.array([df.loc[df.block==b,'x'].values for b in blocks])
    txt = open('data/task.txt').read()
    ms = dict((int(a),int(c)) for a,c in re.findall(r'Block (\d+) \(population size m = (\d+)\)', txt))
    m = np.array([ms[b] for b in blocks], float)
    B, n = Y.shape
    rhos = np.array(cfg['rhos']); nus = np.array(cfg['nus'])
    RHO = np.repeat(rhos, len(nus)); NU = np.tile(nus, len(rhos)); G=len(RHO)
    logC = special.gammaln((NU+1)/2)-special.gammaln(NU/2)-0.5*np.log(NU*np.pi)
    C2 = (NU+1)/2
    def logdens(mu, logsig):
        sig=np.exp(logsig); sl=2*sig[:,None]/(1+RHO[None,:]); sr=sl*RHO[None,:]
        d=Y-mu[:,None]
        z=np.where(d[:,None,:]<0, d[:,None,:]/sl[:,:,None], d[:,None,:]/sr[:,:,None])
        return logC[None,:,None]-C2[None,:,None]*np.log1p(z*z/NU[None,:,None])-logsig[:,None,None]
    med=np.median(Y,axis=1); mad=np.median(np.abs(Y-med[:,None]),axis=1)*1.4826
    iqr=(np.percentile(Y,75,axis=1)-np.percentile(Y,25,axis=1))/1.349
    scale0=np.maximum.reduce([mad,iqr,np.ones(B)*1e-6])
    mu=med.copy(); logsig=np.log(scale0)
    eta=cfg.get('eta',30.0)
    # base weights
    lw0 = cfg.get('base','uniform')
    if lw0=='uniform':
        w0=np.ones(G)
    elif lw0=='lognu':
        w0 = np.exp(-0.5*((np.log(NU)-np.log(5))/1.0)**2 - 0.5*((np.log(RHO))/0.6)**2)
    elif lw0=='flat_heavy':
        w0 = 1/np.maximum(NU,0.5)**0.5
    w0=w0/w0.sum()
    pi=w0.copy()
    T=cfg.get('T',20000); burn=T//2; thin=cfg.get('thin',10)
    s_mu=0.7*scale0.copy(); s_sig=np.ones(B)*0.4
    acc=np.zeros(B); tries=np.zeros(B)
    DM=[];DL=[];DG=[]
    for it in range(T):
        mu_p=mu+s_mu*rng.standard_normal(B); ls_p=logsig+s_sig*rng.standard_normal(B)
        ld_old=logdens(mu,logsig); ld_new=logdens(mu_p,ls_p)
        lm_old=special.logsumexp(ld_old.sum(axis=2)+np.log(pi)[None,:],axis=1)
        lm_new=special.logsumexp(ld_new.sum(axis=2)+np.log(pi)[None,:],axis=1)
        lp_old=-0.5*((mu-med)/(10*scale0))**2-0.5*((logsig-np.log(scale0))/2.0)**2
        lp_new=-0.5*((mu_p-med)/(10*scale0))**2-0.5*((ls_p-np.log(scale0))/2.0)**2
        a=np.log(rng.random(B))<(lm_new+lp_new-lm_old-lp_old)
        mu[a]=mu_p[a]; logsig[a]=ls_p[a]; acc+=a; tries+=1
        ld=logdens(mu,logsig)
        lg=ld.sum(axis=2)+np.log(pi)[None,:]
        lg-=lg.max(axis=1,keepdims=True); p=np.exp(lg); p/=p.sum(axis=1,keepdims=True)
        u=rng.random((B,1)); g=(np.cumsum(p,axis=1)<u).sum(axis=1); g=np.minimum(g,G-1)
        counts=np.bincount(g,minlength=G).astype(float)
        pi=rng.dirichlet(counts+eta*w0)
        if it>=200 and it%100==0:
            rate=acc/tries; s_mu*=np.exp(np.clip(0.1*(rate-0.3),-0.2,0.2)); s_sig*=np.exp(np.clip(0.1*(rate-0.3),-0.2,0.2))
            acc[:]=0; tries[:]=0
        if it>=burn and it%thin==0:
            DM.append(mu.copy());DL.append(logsig.copy());DG.append(g.copy())
    DM=np.array(DM);DL=np.array(DL);DG=np.array(DG)
    np.savez(cfg['out'],mu=DM,ls=DL,g=DG,RHO=RHO,NU=NU,m=m,blocks=np.array(blocks),pi=pi)
    return pi, RHO, NU

if __name__=='__main__':
    cfg=json.loads(sys.argv[1])
    t0=time.time(); pi,RHO,NU=run(cfg)
    print("time",time.time()-t0)
    for j in np.argsort(-pi)[:8]:
        print(f"rho={RHO[j]:.2f} nu={NU[j]:.1f} pi={pi[j]:.3f}")
EOF
echo ok
```

## [34] tool

ok


## [35] assistant

**[reasoning]**

> rt1.1.uX+nBBTtkT7v7bvjhLEiWTQ3T7am1M3xdBlTYNbNKi7T2tQuZXRR8kpwc+itgJWMmwQlLT3oIdwNLu6hBZDB1TcdNzhhqomrf5tkmat8aKcbGzxmkFfrz8VdZlnT9Z3Kr8JEVKLt/yWsRw3QDWYuzqJOTHZ6DEjZUxtxvY7nPTQIwlSLuWcfvROQFwI2Va7dWKPqiIGenrmMXMu92s0K7MuZEoO1ecQjPkaAg5GNVqt4J11UTniGaDLEc0+GbZYlgnYGtYmtjYYJ/LqUMdBsZCgaMGHQ1Fwq4OijOT/xBTuKFUceKZscWAfB4o1BHgEuiP4E6uulTKIbn++aK6/uq4afSnFSRRE+1LVvXEP+tH0f4B/7J1mdVOuyZKRVDHqovCRQO3NmL+g3Sd/SBA+2v8RqHmHhSSupgMS1Xh12t2egqe0N60JsTZa6wG5dDLWbKkTAH825Z8PLzO37MwyX0i0BfdM/rCWxh6jDLitRBo8iiVKF12Xbl8/8cSoU2u6JkayTPCcdZc7MWHVjkOGp1n3bjF2m4qPBJGx3fjh7QcHG7tmftyzPxy+vHifU70k8OuvbVYXq7E4d5nZ+3btkBYFSdmplN4SfbLsz0i2eoLSIYXjh2OccRmzbndU9C35wmSVO/6T/cLs0vV0PnZ2HvUEsPPVWc94qYr/loCCi+Z2MTQ00orxLB2xzP5vuzJ7K262p6zLPQilcVvuIAT1c25OPeacs3bg6ZbVOUvUYgMHH0KznLybCdnxpPaoQTsWEEPUqMJoMusP382NviH+FmwCMoczCQbjlaHpbPjiYBns2h8/cd0EsMt3X8KnvFuzYZXaHpwxAk3nYIkLjZt0qrqHfq2FqdUlSkqgNNtdezcOAxjNMjoNJeHeq/76+M/FZnGLotOdfy5oSzrMrYq/9Dv9DO8lIddSZTcKRwMIjrSyRG75M82FqmHwM8XfoVIzIvj3tKF649QT+jzxPwb37bZnYjYsPN/sqfP6AhjMtt4TBJzTMXDcsnK5YB7nZiqW5ecZEzz+PCEuhE+hGe1fVN15BfkMLz6c6DDdf4H7zgBx2g2pImU8j+MxUKD+XtqrXqmGiqMMISi4=

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > predict_gen.py <<'EOF'
import numpy as np, pandas as pd, sys
from scipy import stats
def predict(fn, out, seed=999):
    d=np.load(fn); DM,DL,DG=d['mu'],d['ls'],d['g']; RHO,NU,m,blocks=d['RHO'],d['NU'],d['m'],d['blocks']
    D,B=DM.shape; rng=np.random.default_rng(seed)
    def tpt_q(p,rho,nu):
        sl=2/(1+rho); sr=sl*rho
        ql=sl*stats.t.ppf(np.clip(p*(1+rho)/2,1e-12,1-1e-12),nu)
        pr=0.5+(p-1/(1+rho))*(1+rho)/(2*rho)
        qr=sr*stats.t.ppf(np.clip(pr,1e-12,1-1e-12),nu)
        return np.where(p<1/(1+rho),ql,qr)
    taus=[0.90,0.95,0.99]
    res={t:np.zeros((D,B)) for t in taus}
    for i in range(D):
        rho=RHO[DG[i]]; nu=NU[DG[i]]
        for t in taus:
            k=np.clip(np.round(t*m).astype(int),1,m.astype(int))
            U=rng.beta(k,m-k+1)
            res[t][i]=DM[i]+np.exp(DL[i])*tpt_q(U,rho,nu)
    o=pd.DataFrame({'block':blocks})
    for t in taus: o[f'q{int(t*100)}']=np.quantile(res[t],t,axis=0)
    o['lo']=np.quantile(res[0.95],0.025,axis=0); o['hi']=np.quantile(res[0.95],0.975,axis=0)
    for t in taus: o[f'med{int(t*100)}']=np.median(res[t],axis=0)
    for t in taus: o[f'sd{int(t*100)}']=np.std(res[t],axis=0)
    o.to_csv(out,index=False)
    return o
if __name__=='__main__':
    predict(sys.argv[1], sys.argv[2])
    print("done", sys.argv[2])
EOF
python3 predict_gen.py tpt_draws.npz pred_A.csv && head -3 pred_A.csv
```

## [36] tool

done pred_A.csv
block,q90,q95,q99,lo,hi,med90,med95,med99,sd90,sd95,sd99
1,103.54324843834091,183.86640183665128,1028.9504372350257,40.11460847118237,232.2426348270735,60.663262709530564,78.86091917187557,114.09710239226428,31.570593090795544,56.45921063216056,193.5540084013623
2,104.1923995042729,180.0309439144012,1328.0056907087303,50.13258125723103,210.91646936848497,66.49768778220178,83.77425626348861,135.66985204225284,25.66835856385522,43.325436787769355,236.99974980669816


## [37] assistant

**[reasoning]**

> rt1.1.bj0XB73MUOYNbEHr0A0195cL10TJ4ofPDoGfROPDkL8YgnckOw5I10s10k+DOp/LdfePUlugetf2nj0uNS54ZFnFCf1tlWFWROmZn/FPgcVe7rLshRs1sZy1fSPJRtw8IXoaR+HogkE04sMiYd4cxb1FVwPPtVtxtW3IEsRrhk3vF/vK2C6gxZ8TQJwJZrNcbi8M4zIvZZ31weFTpmzytRvMePxbKVO3wXpREKXmQMD9Fbt4FvsHHKy1mbz+JXCmwessK+J69rNPvN557ATAaNSObDIL5ZqnrR04k9zcwXkh0tkw1N6rRkIwJZjzBWHyanMsUz77ATBBDR+bbbYyTI2eYs6eo4nw3gQ3gR+grZRbumHNveurBYhcqI/4SzRuiqaFBQtbhrNBYXhL8/JxPBleQhZMFLrFWT1jmpYzuIg/XOw835HTBw8YibVMp28WPCFwkyX0CvAd3TFK6cfq20zfdajyPzolGYA9vaw19btQmjwMgwWBx+UTHL4aQXOsBcetjwNUCVuN4QLL2rQ2416VWheDdm77oC3q8OFOYgCDo9Z+tM0Witt5wWMSo7bWdyPivgUr3VzNRN01GwjB2OqBzNaoP0kDgxdvbmfs3xdTS9xndVzGzTyWuoU344DoAxuzAEp7RBfZaeCI4mEkMsxMtb+bikUvgy/v/BdSQT25ng0cd2Z/gS3sUaPeuOwEENOFvOevthuAkXRmHQi4QVn9gUMw4Ekv/w2ppAfjAmVFTPIPSaUIfkXNHtQ0qOwCETUOrD7AxSFgXndgEnmo5UYLWg5IopaKvTicC13EUIqF32HmhGZ9MkCTxENumTahtwYdiTrbxfkfREKydZdDLs1BDCeWVgpePmwvMdpqASqqJjcv/TRAgwOzbLy85EgYHcns+h5GJA==

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; nproc; free -g | head -2
```

## [38] tool

bash: line 1: free: command not found

4


## [39] assistant

**[reasoning]**

> rt1.1.ZEtTmhS6bH7Dnxg8InXT/YDv82R+CxCKbEL0HLZd1Ifl0EoncXKKYftwiMhUQi2CQ5bDTIzh17KDf9GPl7+3zF2Vw3qS6q+WK5qJX4fo7bAO2jW5lJNgvS33vY3/pVKTSizauI7tf65wbDGUShVt/azKGcRIAhjACXrNgOoov4etOZdIKhOaD0leLJbjdAFF0rTGHzolYR2JfGC0jjbbOg29B04ImANu/L517T7IFHtVfm7/09QDOvFgQADbYQg6F3Pthr7aOlOKnIT9A81tZGB2IKbSywmv5hTIXmuJJ+Kig3xRZv035bnLnuaVQa4+PShEkd8HYoL6Yz8j2rb6YcVLdua9o2cK/AcDlHsLjo4B1N2mO9f03G3/8IFlYEsO/R5Fx6D+yQ==

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; 
(python3 mcmc_gen.py '{"out":"dA2.npz","rhos":[0.2,0.4,0.7,1,1.4,2.5,5],"nus":[1,1.5,2,3,4.5,7,12,25,80],"eta":30,"base":"uniform","T":40000,"seed":1}' > log_A2.txt 2>&1 &
 python3 mcmc_gen.py '{"out":"dB.npz","rhos":[0.2,0.4,0.7,1,1.4,2.5,5],"nus":[2,3,4.5,7,12,25,80],"eta":30,"base":"uniform","T":20000,"seed":2}' > log_B.txt 2>&1 &
 python3 mcmc_gen.py '{"out":"dC.npz","rhos":[0.2,0.4,0.7,1,1.4,2.5,5],"nus":[0.6,0.8,1,1.3,1.7,2.2,3,4,5.5,8,12,20,40,100],"eta":30,"base":"uniform","T":20000,"seed":3}' > log_C.txt 2>&1 &
 python3 mcmc_gen.py '{"out":"dD.npz","rhos":[0.2,0.4,0.7,1,1.4,2.5,5],"nus":[1,1.5,2,3,4.5,7,12,25,80],"eta":30,"base":"lognu","T":20000,"seed":4}' > log_D.txt 2>&1 &
 wait); tail -3 log_A2.txt log_B.txt log_C.txt log_D.txt; ls -la d*.npz
```

## [40] tool

## [41] assistant

**[reasoning]**

> rt1.1.sMBYxUHbLxxB1AEBf9BE3Zy8yTe3l8Tm3t8kjh0UgwbLOKccYHaXYcaNzuUNIRQbjPzFJwiZ4rvEPsk6prbj0KQ849fnG3VvyQIXyPLYVX+sk1wl5npz8qcjrdKvZGilNZBKcKkmhJeERKPXo9WoDiYBtKm0YcHbDnCiVpQp8YsSVBaXf29O9vMx3ly0hfOgXzfKUpnnFoElXm/px2ZjPNbaAQLza5KzCBTwU1Ov/ZOF0/OVEV6D1978rJPDvoLTxhBfwi2QjPyeODOSHi7kmnufy6jVjqU+SanGy3K/DcKSnp5BeaF6iwWMdBDrADwjRzP+FVYHwt8kHSTaQOmrQY23toM/SCH0doE/ogT0R+1CzifDmIkl1xQaChbbQ6ovTGSprs+RPTraUxwNKe80rRbGHL5me8zzif58h9WwtzEOG/LhrCSK3pMrtPRMve3p1CIobPQNps/P5Sv+WxpI9QYHYHNQVpwTbELzBkPWtBLiKN16hTSi6YUW1Et5McGQDwCLif4Se/330w2U5XWEI8QU

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; ls -la d*.npz 2>/dev/null; tail -2 log_*.txt
```

## [42] tool

tail: option used in invalid context -- 2



## [43] assistant

**[reasoning]**

> rt1.1.UVcG68cgrEp8uwMprahRhN/0WzxBKH4ccbuNYMyLj27oFV2GaokmaS7Xvi/lpKx1pSU/ktjEmEU4vJ2QrubEnDtoWOJNS4spuo3lI/5OtUKM5mMY2VcbMAk+EnmA4S6aNsk2NSQ+EdOraeLV0Z91po1zh6EQrbVeOPuzsKnoAGU4j2TfS1Rcs8bL+2GuWTiqKkz5JKPzk3+Tiinbdhki0Fi1IVnXPEc/lSZrVvD/Vwo7oavaiQx3PIjn67J8c9hLR//pfMCbYvQH98nCgVamV1O17xiqxvlVJKGU1mfSzakKDzABYpOFY/ovKq8CqkxsTapaM8N6tCYqaeA9UXQGnnrqUCucEsZ4V9bimFq1577JhJgZ47/1ohq62hULeIYckbsDNHWU1z5eSa3TzOjBoM7QLtAzRekwhyle9LBMSawf8Mohg9kyz6Md2wQzosVFb+vyCWDY7Bz3HL+6FxQpege176odzmQIG//vVbs6PO+4o2tgKrGxD/gTUcuxwAU+VJSpThhISR0upqj0jBW4GkrH9nKqa1P+ErCIofYoGfP6jRag5ti79R5SB2WbXNKiSqgL73jlDEqPXAxvHui+SoqAJyZgWIHV39PEOBcJcw1x9ZNPJX8klvoTHpczuo04yCAjTxHipE4RqYpP/Pqp3iY/vvITCC7+VGEOroNIPJbAdUab2Cw7zCxboTW2/L+MIh8HNOYZikDZRdCun8O+WfRDvRtbh6c/GRnPeWJwW6v/SJ51Wre4Ed0bD19XwBT2Df2WOwN02cjV16PmExUOgoEhAbqUSvoKWuTxmHduZmxeCFKMfcbwCHCkmPfnytxq2SV0vpeRhi4ARuuegV/6GB/Qdtero8oPJ4KLdPSRmZmmy5GoZwY9jGRLL+RkogmGcBcqE1cmomf3zf2rvZjc+ai/xE5KZA+vyrGggzFCvnCP6NvZspXELgD9OKAdyz5rdZwmV5Ur7bhUpi/n/7Ft1Ptv9PR2gCVfZFf9jpZl5ZDQ70T7iWs/msMzbR3DE01X9s0=

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; 
setsid nohup python3 mcmc_gen.py '{"out":"dA2.npz","rhos":[0.2,0.4,0.7,1,1.4,2.5,5],"nus":[1,1.5,2,3,4.5,7,12,25,80],"eta":30,"base":"uniform","T":40000,"seed":1}' > log_A2.txt 2>&1 < /dev/null &
setsid nohup python3 mcmc_gen.py '{"out":"dB.npz","rhos":[0.2,0.4,0.7,1,1.4,2.5,5],"nus":[2,3,4.5,7,12,25,80],"eta":30,"base":"uniform","T":20000,"seed":2}' > log_B.txt 2>&1 < /dev/null &
setsid nohup python3 mcmc_gen.py '{"out":"dC.npz","rhos":[0.2,0.4,0.7,1,1.4,2.5,5],"nus":[0.6,0.8,1,1.3,1.7,2.2,3,4,5.5,8,12,20,40,100],"eta":30,"base":"uniform","T":20000,"seed":3}' > log_C.txt 2>&1 < /dev/null &
setsid nohup python3 mcmc_gen.py '{"out":"dD.npz","rhos":[0.2,0.4,0.7,1,1.4,2.5,5],"nus":[1,1.5,2,3,4.5,7,12,25,80],"eta":30,"base":"lognu","T":20000,"seed":4}' > log_D.txt 2>&1 < /dev/null &
sleep 2; ps aux | grep mcmc_gen | grep -v grep | wc -l
```

## [44] tool

bash: line 6: ps: command not found

0


## [45] assistant

**[reasoning]**

> rt1.1.uv2w3S+oWcUGkcMzFH5WwsM6R2SD3zpci4MoTAERSAPUlOFc9Qz9D85RGedD7T+9vAS+wYRtuWRvxwsy9DyiiZa/iBakZvoGz5r0UU93zEHyifweEJIlz0zofluoQIbdqb2+8EJ54lK57hY2lVNhD22Sgq+jLpsxHq9AG5Ge+JOwWbc4zjJa5iAnW65eDNWywltkAeKWTA==

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 100; ls -la d*.npz 2>/dev/null; tail -n 2 log_A2.txt log_B.txt log_C.txt log_D.txt 2>/dev/null
```

## [46] tool

==> log_A2.txt <==

==> log_B.txt <==

==> log_C.txt <==

==> log_D.txt <==
/workspace/mcmc_gen.py:51: RuntimeWarning: divide by zero encountered in log
  lg=ld.sum(axis=2)+np.log(pi)[None,:]


## [47] assistant

**[reasoning]**

> rt1.1.7+NQxut31qnaszyjqXBem7gC3FiuXLLbaJe2x7vEURarueLgvXiq645WIQLzDj9ce+o9QivjA3rpP54QsTrz4tUNUnkcnW2zT6IRfklG1mbuYp3Zh0EiGVMTRVEDBqbHI1ShaWPtqrPxAAxK1QoJ0BMPJMuXQhe+WOXd85RF+/XfqnMr5GofcPkcgKa0WJh191VWtnl5oz/pSRwunHJBpikZ/QhjZVz6tcY6hD/StMHJxQ1VDNTHYq44K1uqTZT1Ka59WpCHyOsPF27e8fpW6sDTsP83TGYNA+GL7TIQXTGnnlIxLUy3K4URPYAHe/Z/a04CibSfxUXI3B+H+3xb6kkdWWb/0Efh/BZqsaEz/9KdBbeh25ko8q1o6MxawtQwG/ohPzTQtdgBZBW2CI0CQm2s+KkpKFTi+tKZkwhHpiDHJ+cqCzwnsRElxfOLo02xRtp2uiR+lI+IBpJRNGEOhczM34qkCRpvfcCFvGW1nyfygj1dlpSykZnr2BdDeUSy/M40aKnZRmLq0XCnK35GiRPNj+N1bXsEFBWoExQz+59H9JpLDfcX4dBaSHeth/xhpofDqjlkQx87PdNJ7qVU+QxsK43B0QgToHdkbnZd9d2rPjhTTjakiEgbyO9UVKeqZ5EakNkVqHELHrCyRS82p5VskSuCRohzeyB/Ni63MJS86J9L1I+ObmnoMaBHq+g+2VfVNA486IUeH//Q/MZHRIdMPW4CeheHRDqquPPPPavFFaAtUvKUeDRbM70aPrEOy+7QxMIx3l28R9r4bJXcuKAQyZWo17p/lOljuYlpPXRtjoyw+Vzvfp+3HEY=

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 110; ls -la d*.npz 2>/dev/null; tail -n 2 log_A2.txt log_B.txt log_C.txt log_D.txt 2>/dev/null
```

## [48] tool

==> log_A2.txt <==

==> log_B.txt <==

==> log_C.txt <==

==> log_D.txt <==
/workspace/mcmc_gen.py:51: RuntimeWarning: divide by zero encountered in log
  lg=ld.sum(axis=2)+np.log(pi)[None,:]


## [49] assistant

**[reasoning]**

> rt1.1.YcGo2/NnpMqtin1zXFgX/rqg6xJ2PXl12/e3yv3wtPZdCI5+p5gXY4CatYf/zS/BHS2rouGv7EYP8fyclmb01vgvWTW6+6t5YpJNQm52QgyoC5LkjwrFOTqH9fEPc+HBSavXTEahFH3D0CGG81s9Xw6W18sCkrK67jVxhNA39RifkWgUToMfz/nPw2VQ4C7Pg4h11limEUjEJeVzFFvrHdznwvrEbRQAPx2qaD9yfHCo4gRsGhr2MqD1GU31YvC70NZcbvFMPBXWj2WoK+/yNjGNZP4vFyOsC2Y=

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 110; ls -la d*.npz 2>/dev/null; tail -n 2 log_A2.txt log_B.txt log_C.txt log_D.txt 2>/dev/null
```

## [50] tool

==> log_A2.txt <==

==> log_B.txt <==

==> log_C.txt <==

==> log_D.txt <==
/workspace/mcmc_gen.py:51: RuntimeWarning: divide by zero encountered in log
  lg=ld.sum(axis=2)+np.log(pi)[None,:]


## [51] assistant

**[reasoning]**

> rt1.1.6t+g2lYXxC9FpCcVmvHfPqp/suDyJHxpLfpLJUUcYqYWVMJ3lQ7WIdgPaX26GCEEvw37jBtdqBqDXnEl7VxRjWv/eNAq3shpwvVYPgsLywkITRJPRHtVDwt31x9wG4HBjWnhHVDHVVY4PEBMLvof8jGwg/Zo4AAlpqpFBndG4lr9EfENfFe2Bv6fCbsZhxz+Qir9w8VrUHFtaItbSeWLJN9WcS3XyHNYBACepGnmPgn4jLAUFH0ozRmNYfmQaZ/Gae8FYxRUPvJQ9Pv/rjnt3Cqt/gI5SqNHjbuMjxkTPJotDDt/uI+35PJvKGPEXHbescVvnePgIqanE/lj8JUuOEA4dmhxYeOeRczOuoW5MPJiXFs3b5Rmo2TI5aO+u/wCYgAjuGqVP5OyNDvQIQaSqkxRFqZwbrn0uZemeQmIdIt20HktDwMW

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; for p in /proc/[0-9]*; do if [ -r "$p/cmdline" ]; then c=$(tr '\0' ' ' < "$p/cmdline"); case "$c" in *mcmc_gen*) echo "$p: $c";; esac; fi; done; cat /proc/loadavg
```

## [52] tool

/proc/386: python3 mcmc_gen.py {"out":"dA2.npz","rhos":[0.2,0.4,0.7,1,1.4,2.5,5],"nus":[1,1.5,2,3,4.5,7,12,25,80],"eta":30,"base":"uniform","T":40000,"seed":1} 
/proc/387: python3 mcmc_gen.py {"out":"dB.npz","rhos":[0.2,0.4,0.7,1,1.4,2.5,5],"nus":[2,3,4.5,7,12,25,80],"eta":30,"base":"uniform","T":20000,"seed":2} 
/proc/388: python3 mcmc_gen.py {"out":"dC.npz","rhos":[0.2,0.4,0.7,1,1.4,2.5,5],"nus":[0.6,0.8,1,1.3,1.7,2.2,3,4,5.5,8,12,20,40,100],"eta":30,"base":"uniform","T":20000,"seed":3} 
/proc/389: python3 mcmc_gen.py {"out":"dD.npz","rhos":[0.2,0.4,0.7,1,1.4,2.5,5],"nus":[1,1.5,2,3,4.5,7,12,25,80],"eta":30,"base":"lognu","T":20000,"seed":4} 
/proc/454: timeout -k 5s 300s bash --login -c cd /workspace 2>/dev/null || cd .; for p in /proc/[0-9]*; do if [ -r "$p/cmdline" ]; then c=$(tr '\0' ' ' < "$p/cmdline"); case "$c" in *mcmc_gen*) echo "$p: $c";; esac; fi; done; cat /proc/loadavg 
/proc/460: bash --login -c cd /workspace 2>/dev/null || cd .; for p in /proc/[0-9]*; do if [ -r "$p/cmdline" ]; then c=$(tr '\0' ' ' < "$p/cmdline"); case "$c" in *mcmc_gen*) echo "$p: $c";; esac; fi; done; cat /proc/loadavg 
4.38 2.76 1.58 6/390 478


## [53] assistant

**[reasoning]**

> rt1.1.iov9Q+dU8iy46M9rACpEg601/6V1jf6/c5YDhzHhiC4QhY7I40nKmOD3VU8lsqCz6sYZGFGD0wJgqRFlUGK+ih8hjsVDNMntLko6U3VCLFmRwjbfSlYg0B0CWKyTMOnzunB6w3P3V1WUeT9QCVSNlx7IbBSnk0TZ2eluQpmXe7ypaJate1fMZWpRVfqBZj65BHzoMaihD6KcLyQ/zWLLLZBQ3/0zfas2pCGKFk1RjQxKyesAQP+cHS896KEVWlDFXBIOdop2D8iU3vTjFMlR5lLFqBLUkNQ0p91E97VZMphXOaamiDE4HyHBq3YlRP9/6WEW8PG4kY9lEx69A+o/1OzAeAlOK9Ta1IU9yI+QNbPITD1jVD0kYgKlvKKwOm69RUBRjEQ+qNaphel9cZOxsv6EaT2rJ+dWmg30oSnzXDT9McPpKZ39OIrd4juWkX5mEhNXmXsHXtQDC6EBJ3suM7+Q5kzqpIn/MUiFSDagZZiz5H3a0wSqvxAw40ONZPByzZ3yKpzYKCFhJSrNCLrXn6noVSX+2ItUtpip8NKG1+nSuOVKip7H3L1NQgPbdwgy5UAKECZCdxajZYi6fPcOZKGZ24Cu7aajZy5zfAPqKDCvXe/ZfNoqRd2qtWq89/+jOqH38WoDoGMMX+rvZb+6pj/w1QKdK4wIGIfQKJNibTX2lv+/iQLi47q1dzz7kNCOVjKmPxhdZoUPWG4rl+01bDwx1SQZTNBEdkToDkwc453KmB1Ww/cd2eka8ajml2U5GMup6AP5fnupSX1kfAApsB+DtiUGRGJnfIh+dCgbcjSCbm3D0zYwGA9D0qWLTw==

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 115; ls -la d*.npz 2>/dev/null; tail -n 2 log_A2.txt log_B.txt log_C.txt log_D.txt 2>/dev/null; cat /proc/loadavg
```

## [54] tool

-rw-r--r-- 1 root root 2404692 Dec 15 19:43 dB.npz
==> log_A2.txt <==

==> log_B.txt <==
rho=0.40 nu=80.0 pi=0.037
rho=1.00 nu=7.0 pi=0.035

==> log_C.txt <==

==> log_D.txt <==
/workspace/mcmc_gen.py:51: RuntimeWarning: divide by zero encountered in log
  lg=ld.sum(axis=2)+np.log(pi)[None,:]
2.19 2.48 1.62 5/384 490


## [55] assistant

**[reasoning]**

> rt1.1.tyxePUIIaTDWviOIPMgJ4Z9CwBWNvTN4N6nWO5GEa4l26R3jA1STPML70w5eqV7GW8sqzL7AHWFp/S00684NfWuPGp+fC4K9xQVeHsG2e+QdMQMvUv6MnpwHMXAXEs4hbV/U1jN0cQWB5xNLQdvDNNKZTkziGnhn+AH+/A2z2LvCr6oGJy+t8JcJXTNPfMJNymWvSf8vFy2D0phsMIKKEcs4qZdfOYD7KlDlyh8WYPCeqjauHUwvS/QGM0lELXWF6h5H2jFiDdNFewHDnhAeGBNeS451ZTCfId0D9Kndr/Ha4dWE0L2jCTe/wz0GdUo31xOPCmUoB7NtL484RRyW/mE=

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 115; ls -la d*.npz 2>/dev/null; cat /proc/loadavg
```

## [56] tool

-rw-r--r-- 1 root root 2404692 Dec 15 19:43 dB.npz
-rw-r--r-- 1 root root 2405028 Dec 15 19:45 dD.npz
2.07 2.26 1.65 3/376 501


## [57] assistant

**[reasoning]**

> rt1.1.G4mXtD0NFRolBZyOLDe8/pJrXbd9/nPIQnm1AwOoIpjDiGrU5sQ/nAwXa9k8V8KbgblGAdqt3tANsejiVl+KazuAHKNScqB19SAS9nVSx8sqVy4=

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 115; ls -la d*.npz 2>/dev/null; cat /proc/loadavg
```

## [58] tool

-rw-r--r-- 1 root root 4805028 Dec 15 19:47 dA2.npz
-rw-r--r-- 1 root root 2404692 Dec 15 19:43 dB.npz
-rw-r--r-- 1 root root 2405868 Dec 15 19:46 dC.npz
-rw-r--r-- 1 root root 2405028 Dec 15 19:45 dD.npz
0.55 1.69 1.51 2/360 512


## [59] assistant

**[reasoning]**

> rt1.1.nwFZoyHi5dzw5RJEMyZ/uhXIO3AgoGLmClXRhBEgglkxsAGFJbwYYQMNzAxr4bF+hSGYuxZGC9A1a8SxPzTNEsdUzHrS16Ka+IxBjbqfL8Jh3Uha5U8o4zPLXO6KfCYVl5lW5t0gnmgMWB/ydNRYNiRkctnWFVIw/c3CaGrDG2yp0Wx8S5jQSvwvbwV3/dx08zAKg4oS0Dinjbc/OVBlh8Z1mltpzCH9vIKPHSqaZ8exuCtIw6CDDMF/dkZ9

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; for f in A2 B C D; do python3 predict_gen.py d$f.npz pred_$f.csv; done
python3 - <<'EOF'
import pandas as pd, numpy as np
dfs={}
for f in ['A2','B','C','D']:
    dfs[f]=pd.read_csv(f'pred_{f}.csv').set_index('block')
for q in ['q90','q95','q99','lo','hi']:
    M=pd.DataFrame({f:dfs[f][q] for f in dfs})
    ratio = M.div(M['A2'],axis=0)
    print("==",q)
    print(ratio.describe().round(2))
    # worst disagreement
    rng = ratio.max(axis=1)-ratio.min(axis=1)
    print(M.loc[rng.sort_values(ascending=False).index[:5]].round(2))
EOF
```

## [60] tool

done pred_A2.csv
done pred_B.csv
done pred_C.csv
done pred_D.csv
== q90
          A2       B       C       D
count  100.0  100.00  100.00  100.00
mean     1.0    0.97    1.01    0.95
std      0.0    0.04    0.04    0.06
min      1.0    0.86    0.91    0.79
25%      1.0    0.94    0.98    0.91
50%      1.0    0.97    1.01    0.95
75%      1.0    1.00    1.04    0.99
max      1.0    1.18    1.15    1.15
           A2       B       C       D
block                                
47       8.24    7.06    9.33    6.54
12       4.86    4.60    5.59    4.05
38      11.88   13.97   13.01   10.86
28     141.21  157.05  152.50  122.25
81      15.14   13.52   16.42   12.71
== q95
          A2       B       C       D
count  100.0  100.00  100.00  100.00
mean     1.0    0.90    1.07    0.91
std      0.0    0.06    0.15    0.08
min      1.0    0.67    0.91    0.68
25%      1.0    0.86    0.98    0.87
50%      1.0    0.90    1.02    0.91
75%      1.0    0.93    1.11    0.95
max      1.0    1.02    1.84    1.16
           A2       B       C       D
block                                
28     272.76  254.57  502.43  224.35
83      12.76    9.93   19.90   12.51
47      18.11   12.06   26.19   12.39
12      10.08    7.41   14.61    7.55
75      17.28   14.36   24.03   12.80
== q99
          A2       B       C       D
count  100.0  100.00  100.00  100.00
mean     1.0    0.47    2.08    0.72
std      0.0    0.13    1.48    0.15
min      1.0    0.22    0.68    0.47
25%      1.0    0.38    1.19    0.62
50%      1.0    0.47    1.48    0.71
75%      1.0    0.54    2.65    0.82
max      1.0    0.88    7.82    1.25
            A2       B         C        D
block                                    
38      333.31   76.67   2607.47   190.01
28     2845.38  832.14  20514.81  1934.06
2      1221.34  426.39   8091.17   801.31
75      112.38   42.90    723.44    74.35
99     1893.33  524.81  11111.18  1111.06
== lo
          A2       B       C       D
count  100.0  100.00  100.00  100.00
mean     1.0    1.01    1.00    1.00
std      0.0    0.07    0.07    0.07
min      1.0    0.81    0.53    0.79
25%      1.0    0.98    0.98    0.95
50%      1.0    1.00    1.00    1.00
75%      1.0    1.03    1.03    1.04
max      1.0    1.37    1.18    1.17
         A2      B      C      D
block                           
71     12.5  17.18   6.64  14.21
28     25.5  33.09  25.58  24.24
4      -8.8  -7.16  -8.23 -10.11
64     30.4  32.56  31.05  26.11
75      2.3   2.34   1.86   1.96
== hi
          A2       B       C       D
count  100.0  100.00  100.00  100.00
mean     1.0    0.85    1.15    0.87
std      0.0    0.08    0.25    0.08
min      1.0    0.62    0.85    0.67
25%      1.0    0.81    0.99    0.82
50%      1.0    0.86    1.07    0.86
75%      1.0    0.90    1.20    0.92
max      1.0    1.03    2.14    1.14
           A2       B       C       D
block                                
47      22.30   14.08   43.78   15.02
28     343.06  293.12  733.98  277.96
99     303.86  216.55  615.74  213.39
12      11.99    8.46   21.15    9.20
81      42.88   26.58   71.09   30.52


## [61] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import numpy as np
for f in ['A2','B','C','D']:
    d=np.load(f'd{f}.npz'); pi=d['pi']; RHO=d['RHO']; NU=d['NU']; DG=d['g']
    print("=== ",f)
    for j in np.argsort(-pi)[:10]:
        print(f"  rho={RHO[j]:.2f} nu={NU[j]:.1f} pi={pi[j]:.3f}")
    # marginal over nu
    nus=np.unique(NU)
    print("  nu marginal:", {float(n):round(float(pi[NU==n].sum()),3) for n in nus})
    rhos=np.unique(RHO)
    print("  rho marginal:", {float(r):round(float(pi[RHO==r].sum()),3) for r in rhos})
EOF
```

## [62] tool

===  A2
  rho=1.00 nu=1.5 pi=0.170
  rho=2.50 nu=25.0 pi=0.062
  rho=2.50 nu=12.0 pi=0.060
  rho=1.00 nu=12.0 pi=0.054
  rho=0.40 nu=2.0 pi=0.046
  rho=1.40 nu=4.5 pi=0.043
  rho=2.50 nu=2.0 pi=0.043
  rho=0.40 nu=1.5 pi=0.035
  rho=5.00 nu=12.0 pi=0.033
  rho=0.20 nu=7.0 pi=0.032
  nu marginal: {1.0: 0.042, 1.5: 0.236, 2.0: 0.138, 3.0: 0.03, 4.5: 0.069, 7.0: 0.091, 12.0: 0.219, 25.0: 0.099, 80.0: 0.075}
  rho marginal: {0.2: 0.062, 0.4: 0.13, 0.7: 0.091, 1.0: 0.271, 1.4: 0.133, 2.5: 0.193, 5.0: 0.119}
===  B
  rho=1.00 nu=25.0 pi=0.089
  rho=1.00 nu=3.0 pi=0.088
  rho=0.70 nu=80.0 pi=0.084
  rho=1.00 nu=2.0 pi=0.082
  rho=5.00 nu=80.0 pi=0.071
  rho=5.00 nu=3.0 pi=0.039
  rho=0.40 nu=80.0 pi=0.037
  rho=1.00 nu=7.0 pi=0.035
  rho=2.50 nu=2.0 pi=0.034
  rho=0.40 nu=7.0 pi=0.034
  nu marginal: {2.0: 0.158, 3.0: 0.179, 4.5: 0.094, 7.0: 0.109, 12.0: 0.017, 25.0: 0.17, 80.0: 0.274}
  rho marginal: {0.2: 0.047, 0.4: 0.082, 0.7: 0.121, 1.0: 0.331, 1.4: 0.14, 2.5: 0.121, 5.0: 0.157}
===  C
  rho=1.40 nu=1.3 pi=0.093
  rho=1.00 nu=2.2 pi=0.071
  rho=1.00 nu=12.0 pi=0.067
  rho=0.20 nu=1.3 pi=0.065
  rho=0.70 nu=8.0 pi=0.062
  rho=2.50 nu=3.0 pi=0.042
  rho=0.70 nu=100.0 pi=0.041
  rho=1.00 nu=20.0 pi=0.038
  rho=1.00 nu=1.7 pi=0.034
  rho=5.00 nu=1.3 pi=0.033
  nu marginal: {0.6: 0.03, 0.8: 0.011, 1.0: 0.061, 1.3: 0.245, 1.7: 0.081, 2.2: 0.087, 3.0: 0.099, 4.0: 0.007, 5.5: 0.025, 8.0: 0.13, 12.0: 0.09, 20.0: 0.04, 40.0: 0.017, 100.0: 0.078}
  rho marginal: {0.2: 0.074, 0.4: 0.078, 0.7: 0.161, 1.0: 0.327, 1.4: 0.158, 2.5: 0.117, 5.0: 0.085}
===  D
  rho=1.00 nu=12.0 pi=0.108
  rho=1.40 nu=4.5 pi=0.106
  rho=0.70 nu=3.0 pi=0.095
  rho=0.70 nu=1.5 pi=0.074
  rho=1.40 nu=7.0 pi=0.069
  rho=1.40 nu=2.0 pi=0.047
  rho=1.00 nu=4.5 pi=0.046
  rho=1.00 nu=3.0 pi=0.042
  rho=1.40 nu=3.0 pi=0.038
  rho=2.50 nu=7.0 pi=0.034
  nu marginal: {1.0: 0.017, 1.5: 0.13, 2.0: 0.098, 3.0: 0.211, 4.5: 0.162, 7.0: 0.184, 12.0: 0.152, 25.0: 0.045, 80.0: 0.0}
  rho marginal: {0.2: 0.019, 0.4: 0.062, 0.7: 0.262, 1.0: 0.269, 1.4: 0.298, 2.5: 0.089, 5.0: 0.0}


## [63] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > prof_nu.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats, optimize
df=pd.read_csv('data/blocks.csv')
blocks={b:s.values for b,s in df.groupby('block')['x']}
nus=np.array([0.5,0.7,1,1.3,1.6,2,2.5,3,4,5,6,8,10,15,20,30,50,100,300,1e4])
tot=[]
for nu in nus:
    s=0
    for b,x in blocks.items():
        def nll(p):
            return -np.sum(stats.t.logpdf(x,df=nu,loc=p[0],scale=np.exp(p[1])))
        r=optimize.minimize(nll,[np.median(x),np.log(np.std(x)+1e-9)],method='Nelder-Mead',
                            options=dict(xatol=1e-8,fatol=1e-10,maxiter=2000))
        s+=-r.fun
    tot.append(s)
tot=np.array(tot)
print("nu   total loglik   diff from max")
for nu,v in zip(nus,tot):
    print(f"{nu:8.2f} {v:12.2f} {v-tot.max():9.2f}")
EOF
timeout 300 python3 prof_nu.py
```

## [64] tool

nu   total loglik   diff from max
    0.50     -4028.54   -211.72
    0.70     -3950.95   -134.13
    1.00     -3891.30    -74.48
    1.30     -3860.16    -43.34
    1.60     -3842.47    -25.65
    2.00     -3829.45    -12.63
    2.50     -3821.60     -4.78
    3.00     -3818.24     -1.42
    4.00     -3816.82      0.00
    5.00     -3817.77     -0.95
    6.00     -3819.27     -2.45
    8.00     -3822.05     -5.23
   10.00     -3823.80     -6.98
   15.00     -3825.56     -8.74
   20.00     -3826.12     -9.30
   30.00     -3826.48     -9.66
   50.00     -3826.62     -9.80
  100.00     -3826.65     -9.83
  300.00     -3826.63     -9.81
10000.00     -3826.61     -9.79


## [65] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import numpy as np, pandas as pd
from scipy import stats
for fn in ['dA2.npz','dD.npz']:
    d=np.load(fn); DM,DL,DG=d['mu'],d['ls'],d['g']; RHO,NU=d['RHO'],d['NU']; blocks=d['blocks']
    print("=====",fn)
    for b in [28,17,92,40,38]:
        j=np.where(blocks==b)[0][0]
        nu = NU[DG[:,j]]; rho=RHO[DG[:,j]]
        vals,counts=np.unique(nu,return_counts=True)
        top=sorted(zip(counts,vals))[::-1][:6]
        print(f"block {b}: nu post (value,count):", [(float(v),round(c/len(nu),3)) for c,v in top])
        # q99 draws
        m=350; k=int(round(0.99*m)); rng=np.random.default_rng(1)
        U=rng.beta(k,m-k+1,size=len(nu))
        sl=2/(1+rho); sr=sl*rho
        ql=sl*stats.t.ppf(np.clip(U*(1+rho)/2,1e-12,1-1e-12),nu)
        pr=0.5+(U-1/(1+rho))*(1+rho)/(2*rho)
        qr=sr*stats.t.ppf(np.clip(pr,1e-12,1-1e-12),nu)
        q=DM[:,j]+np.exp(DL[:,j])*np.where(U<1/(1+rho),ql,qr)
        print(f"   q99 draws pct [50,90,95,99,99.5]:", np.round(np.percentile(q,[50,90,95,99,99.5]),1),
              " max:", round(q.max(),1))
        # contribution: among draws above 99th pct, what nu
        thr=np.percentile(q,99); sel=q>=thr
        print("   nu among top1% q99:", np.round(np.percentile(nu[sel],[5,50,95]),2), " scales:", np.round(np.percentile(np.exp(DL[sel,j]),[5,50,95]),2))
EOF
```

## [66] tool

===== dA2.npz
block 28: nu post (value,count): [(1.0, np.float64(0.412)), (1.5, np.float64(0.224)), (2.0, np.float64(0.132)), (3.0, np.float64(0.076)), (4.5, np.float64(0.042)), (7.0, np.float64(0.036))]
   q99 draws pct [50,90,95,99,99.5]: [ 246.2  752.3 1081.1 2069.4 2758.3]  max: 5723.6
   nu among top1% q99: [1. 1. 1.]  scales: [13.46 22.19 56.69]
block 17: nu post (value,count): [(25.0, np.float64(0.198)), (80.0, np.float64(0.194)), (12.0, np.float64(0.167)), (7.0, np.float64(0.162)), (4.5, np.float64(0.098)), (3.0, np.float64(0.09))]
   q99 draws pct [50,90,95,99,99.5]: [ 106.8  228.6  303.1  733.7 1017.1]  max: 3053.8
   nu among top1% q99: [1.   1.25 2.05]  scales: [28.03 42.29 84.29]
block 92: nu post (value,count): [(4.5, np.float64(0.138)), (7.0, np.float64(0.134)), (25.0, np.float64(0.132)), (3.0, np.float64(0.129)), (12.0, np.float64(0.128)), (80.0, np.float64(0.127))]
   q99 draws pct [50,90,95,99,99.5]: [ 2044.4  4423.5  7103.4 17666.8 24601.1]  max: 63646.0
   nu among top1% q99: [1. 1. 1.]  scales: [126.41 311.89 595.74]
block 40: nu post (value,count): [(80.0, np.float64(0.174)), (12.0, np.float64(0.16)), (25.0, np.float64(0.154)), (7.0, np.float64(0.149)), (4.5, np.float64(0.117)), (3.0, np.float64(0.097))]
   q99 draws pct [50,90,95,99,99.5]: [1.3 2.  2.6 5.2 6.6]  max: 23.8
   nu among top1% q99: [1.   1.   2.05]  scales: [0.11 0.23 0.51]
block 38: nu post (value,count): [(1.0, np.float64(0.538)), (1.5, np.float64(0.277)), (2.0, np.float64(0.126)), (3.0, np.float64(0.042)), (4.5, np.float64(0.012)), (7.0, np.float64(0.002))]
   q99 draws pct [50,90,95,99,99.5]: [ 20.8  67.4  99.7 188.1 252.6]  max: 538.1
   nu among top1% q99: [1.  1.  1.5]  scales: [1.53 3.73 6.31]
===== dD.npz
block 28: nu post (value,count): [(1.5, np.float64(0.267)), (1.0, np.float64(0.253)), (2.0, np.float64(0.201)), (3.0, np.float64(0.119)), (4.5, np.float64(0.065)), (7.0, np.float64(0.052))]
   q99 draws pct [50,90,95,99,99.5]: [ 199.2  483.   688.  1350.5 1842.9]  max: 3174.3
   nu among top1% q99: [1. 1. 1.]  scales: [12.57 18.87 32.57]
block 17: nu post (value,count): [(7.0, np.float64(0.239)), (4.5, np.float64(0.216)), (12.0, np.float64(0.202)), (3.0, np.float64(0.137)), (25.0, np.float64(0.093)), (2.0, np.float64(0.066))]
   q99 draws pct [50,90,95,99,99.5]: [118.8 221.5 294.1 514.6 718.9]  max: 1261.1
   nu among top1% q99: [1.   1.25 2.  ]  scales: [15.2  37.02 77.29]
block 92: nu post (value,count): [(4.5, np.float64(0.213)), (7.0, np.float64(0.189)), (3.0, np.float64(0.172)), (12.0, np.float64(0.142)), (2.0, np.float64(0.111)), (1.5, np.float64(0.082))]
   q99 draws pct [50,90,95,99,99.5]: [ 2036.2  3946.6  5370.8 11880.2 16088.7]  max: 28287.8
   nu among top1% q99: [1.   1.25 1.5 ]  scales: [242.14 453.95 645.61]
block 40: nu post (value,count): [(7.0, np.float64(0.216)), (4.5, np.float64(0.207)), (12.0, np.float64(0.186)), (3.0, np.float64(0.142)), (2.0, np.float64(0.094)), (25.0, np.float64(0.08))]
   q99 draws pct [50,90,95,99,99.5]: [1.4 2.1 2.6 4.3 4.8]  max: 7.8
   nu among top1% q99: [1.   1.5  1.77]  scales: [0.09 0.24 0.36]
block 38: nu post (value,count): [(1.0, np.float64(0.385)), (1.5, np.float64(0.296)), (2.0, np.float64(0.222)), (3.0, np.float64(0.072)), (4.5, np.float64(0.016)), (7.0, np.float64(0.008))]
   q99 draws pct [50,90,95,99,99.5]: [ 19.1  53.   72.4 127.7 153.6]  max: 388.0
   nu among top1% q99: [1.   1.   1.27]  scales: [1.3  2.41 5.3 ]


## [67] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > regret.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats
def qdraws(fn, tau=0.99, seed=5):
    d=np.load(fn); DM,DL,DG=d['mu'],d['ls'],d['g']; RHO,NU,m=d['RHO'],d['NU'],d['m']
    D,B=DM.shape; rng=np.random.default_rng(seed)
    out=np.zeros((D,B))
    k=np.clip(np.round(tau*m).astype(int),1,m.astype(int))
    for i in range(D):
        rho=RHO[DG[i]]; nu=NU[DG[i]]; U=rng.beta(k,m-k+1)
        sl=2/(1+rho); sr=sl*rho
        ql=sl*stats.t.ppf(np.clip(U*(1+rho)/2,1e-12,1-1e-12),nu)
        pr=0.5+(U-1/(1+rho))*(1+rho)/(2*rho)
        qr=sr*stats.t.ppf(np.clip(pr,1e-12,1-1e-12),nu)
        out[i]=DM[i]+np.exp(DL[i])*np.where(U<1/(1+rho),ql,qr)
    return out
def pinball(x, q, tau):
    d = x - q
    return np.where(d>=0, tau*d, (tau-1)*d)
cfgs=['A2','B','C','D']
Q={c:qdraws(f'd{c}.npz') for c in cfgs}
est={}
for c in cfgs:
    est[c]=np.quantile(Q[c],0.99,axis=0)
print("Estimate ratios vs A2 (geometric means):")
for c in cfgs:
    print(c, np.exp(np.mean(np.log(np.maximum(est[c],1e-9)/np.maximum(est['A2'],1e-9)))).round(3))
print("\nExpected excess loss (q99) when TRUTH is config T, using estimate from config X")
print("(averaged over blocks; values relative to the optimal X=T)")
M=np.zeros((len(cfgs),len(cfgs)))
for ti,T in enumerate(cfgs):
    for xi,X in enumerate(cfgs):
        # E over truth draws of rho(q_T - est_X)
        loss=np.mean(pinball(Q[T], est[X][None,:], 0.99), axis=0)
        opt=np.mean(pinball(Q[T], est[T][None,:], 0.99), axis=0)
        M[ti,xi]=np.mean(loss-opt)
print(pd.DataFrame(M, index=[f"T={c}" for c in cfgs], columns=[f"X={c}" for c in cfgs]).round(4))
# scale-free: normalize by block scale (IQR) to see relative size
EOF
python3 regret.py
```

## [68] tool

Estimate ratios vs A2 (geometric means):
A2 1.0
B 0.456
C 1.849
D 0.705

Expected excess loss (q99) when TRUTH is config T, using estimate from config X
(averaged over blocks; values relative to the optimal X=T)
         X=A2      X=B      X=C      X=D
T=A2   0.0000   7.0819   8.4563   1.9220
T=B    4.4855   0.0000  16.5378   1.6365
T=C   13.9244  32.9512   0.0000  22.3204
T=D    1.3004   1.9786  11.7798   0.0000


## [69] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import numpy as np
def ess(x):
    x=np.asarray(x); n=len(x); x=x-x.mean(); 
    f=np.fft.rfft(x,2*n); ac=np.fft.irfft(f*np.conj(f))[:n]; ac/=ac[0]
    s=1.0
    for k in range(1,n):
        if ac[k]<0.05: break
        s+=2*ac[k]
    return n/s
for f in ['dA2','dD','dB','dC']:
    d=np.load(f+'.npz'); DM,DL=d['mu'],d['ls']
    print(f, "ESS mu (per block) median:", np.median([ess(DM[:,j]) for j in range(100)]).round(1),
          " ESS logsigma median:", np.median([ess(DL[:,j]) for j in range(100)]).round(1),
          " min:", np.min([ess(DL[:,j]) for j in range(100)]).round(1))
    # compare halves means
    h=DM.shape[0]//2
    print("   max |mean half diff|/sd for mu:", np.max(np.abs(DM[:h].mean(0)-DM[h:].mean(0))/(DM.std(0)+1e-12)).round(2),
          " for logsigma:", np.max(np.abs(DL[:h].mean(0)-DL[h:].mean(0))/(DL.std(0)+1e-12)).round(2))
EOF
```

## [70] tool

dA2 ESS mu (per block) median: 1569.1  ESS logsigma median: 1615.1  min: 630.0
   max |mean half diff|/sd for mu: 0.16  for logsigma: 0.15
dD ESS mu (per block) median: 856.1  ESS logsigma median: 793.1  min: 344.1
   max |mean half diff|/sd for mu: 0.24  for logsigma: 0.23
dB ESS mu (per block) median: 784.6  ESS logsigma median: 819.8  min: 563.1
   max |mean half diff|/sd for mu: 0.22  for logsigma: 0.21
dC ESS mu (per block) median: 786.3  ESS logsigma median: 785.8  min: 45.7
   max |mean half diff|/sd for mu: 0.27  for logsigma: 0.53


## [71] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > regret2.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats
exec(open('regret.py').read().split("cfgs=['A2'")[0])
cfgs=['A2','B','C','D']
Q={c:qdraws(f'd{c}.npz') for c in cfgs}
base={c:np.quantile(Q[c],0.99,axis=0) for c in cfgs}
cands=dict(base)
M=np.log(np.maximum(np.array([base[c] for c in cfgs]),1e-9))
cands['Geo']=np.exp(M.mean(0)); cands['Med']=np.exp(np.median(M,0))
cands['D*1.3']=base['D']*1.3; cands['D*0.7']=base['D']*0.7
cands['D*2']=base['D']*2
print("Expected excess loss (q99; mean over blocks), rows truth, cols estimator")
rows=[]
for ti,T in enumerate(cfgs):
    opt=np.mean(pinball(Q[T], base[T][None,:],0.99),axis=0)
    row=[]
    for name,e in cands.items():
        row.append(np.mean(np.mean(pinball(Q[T],e[None,:],0.99),axis=0)-opt))
    rows.append(row)
R=pd.DataFrame(rows,index=[f"T={c}" for c in cfgs],columns=list(cands))
print(R.round(3))
print("\nworst-case over truths:"); print(R.max(0).round(3))
print("mean over truths:"); print(R.mean(0).round(3))
EOF
python3 regret2.py
```

## [72] tool

/workspace/regret2.py:22: Pandas4Warning: Starting with pandas version 4.0 all arguments of max will be keyword-only.
  print("\nworst-case over truths:"); print(R.max(0).round(3))
/workspace/regret2.py:23: Pandas4Warning: Starting with pandas version 4.0 all arguments of mean will be keyword-only.
  print("mean over truths:"); print(R.mean(0).round(3))

Expected excess loss (q99; mean over blocks), rows truth, cols estimator
          A2       B       C       D     Geo     Med   D*1.3   D*0.7     D*2
T=A2   0.000   7.082   8.456   1.922   0.359   0.547   0.678   5.673   1.567
T=B    4.485   0.000  16.538   1.636   3.225   2.781   3.542   0.407   8.536
T=C   13.924  32.951   0.000  22.320  15.282  17.973  17.603  29.721  11.509
T=D    1.300   1.979  11.780   0.000   0.614   0.281   0.466   1.200   3.792

worst-case over truths:
A2       13.924
B        32.951
C        16.538
D        22.320
Geo      15.282
Med      17.973
D*1.3    17.603
D*0.7    29.721
D*2      11.509
dtype: float64
mean over truths:
A2        4.928
B        10.503
C         9.193
D         6.470
Geo       4.870
Med       5.395
D*1.3     5.572
D*0.7     9.250
D*2       6.351
dtype: float64


## [73] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; setsid nohup python3 mcmc_gen.py '{"out":"dE.npz","rhos":[0.15,0.25,0.4,0.6,0.85,1.2,1.7,2.5,4,6.5],"nus":[1,1.3,1.7,2.2,3,4,5.5,8,12,20,35,60,120],"eta":25,"base":"lognu","T":30000,"seed":11}' > log_E.txt 2>&1 < /dev/null &
sleep 3; echo launched
```

## [74] tool

launched


## [75] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > reweight.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats
d=np.load('dD.npz'); DM,DL,DG=d['mu'],d['ls'],d['g']; RHO,NU,m,blocks=d['RHO'],d['NU'],d['m'],d['blocks']; pi0=d['pi']
D,B=DM.shape; rng=np.random.default_rng(3)
# q99 draws per draw/block
tau=0.99; k=np.clip(np.round(tau*m).astype(int),1,m.astype(int)); U=rng.beta(k,m-k+1,size=(D,B))
rho=RHO[DG]; nu=NU[DG]; sl=2/(1+rho); sr=sl*rho
ql=sl*stats.t.ppf(np.clip(U*(1+rho)/2,1e-12,1-1e-12),nu)
pr=0.5+(U-1/(1+rho))*(1+rho)/(2*rho)
qr=sr*stats.t.ppf(np.clip(pr,1e-12,1-1e-12),nu)
Q99=DM+np.exp(DL)*np.where(U<1/(1+rho),ql,qr)
# target priors over grid
def lognormal_w(mu_nu, sd_nu, sd_rho=0.7, cap=None):
    w=np.exp(-0.5*((np.log(NU)-mu_nu)/sd_nu)**2 -0.5*(np.log(RHO)/sd_rho)**2)
    if cap is not None: w[NU<cap]=0
    return w/w.sum()
prioris={
 'D_base': np.exp(-0.5*((np.log(NU)-np.log(5))/1.0)**2 -0.5*((np.log(RHO))/0.6)**2),
 'smooth07': lognormal_w(np.log(4),0.7),
 'smooth12': lognormal_w(np.log(4),1.2),
 'nu_ge_2': lognormal_w(np.log(4),1.0,cap=2),
 'nu_ge_1.5': lognormal_w(np.log(4),1.0,cap=1.5),
 'uniform': np.ones(len(NU)),
}
prioris={k:v/v.sum() for k,v in prioris.items()}
w0={k:prioris[k][DG]/pi0[DG] for k in prioris}
print("effective sample size of weights (median over blocks):")
for k,w in w0.items():
    ess=1/((w/w.sum(0))**2).sum(0)
    print(f"  {k}: {np.median(ess):.0f}")
print("\nq99 (99th pct of posterior) per prior setting - summary of ratios to D_base")
base=None
rows=[]
for k,w in w0.items():
    wn=w/w.sum(0)
    # weighted 99th percentile per block: sort
    q=np.sort(Q99,axis=0)
    order=np.argsort(Q99,axis=0)
    wsort=np.take_along_axis(wn,order,axis=0)
    cw=np.cumsum(wsort,axis=0)
    idx=(cw<0.99).sum(axis=0)
    idx=np.clip(idx,0,D-1)
    est=q[idx,np.arange(B)]
    rows.append(est)
R=pd.DataFrame(np.array(rows).T,columns=list(prioris),index=blocks)
print(R.div(R['D_base'],axis=0).describe().round(2))
print("\nselected blocks:")
print(R.loc[[92,97,28,38,17,40,1,13,86,78]].round(1))
EOF
python3 reweight.py
```

## [76] tool

effective sample size of weights (median over blocks):
  D_base: 1
  smooth07: 1
  smooth12: 1
  nu_ge_2: 1
  nu_ge_1.5: 1
  uniform: 1

q99 (99th pct of posterior) per prior setting - summary of ratios to D_base
       D_base  smooth07  smooth12  nu_ge_2  nu_ge_1.5  uniform
count   100.0     100.0     100.0   100.00     100.00    100.0
mean      1.0       1.0       1.0     0.95       0.95      1.0
std       0.0       0.0       0.0     0.18       0.18      0.0
min       1.0       1.0       1.0     0.08       0.08      1.0
25%       1.0       1.0       1.0     1.00       1.00      1.0
50%       1.0       1.0       1.0     1.00       1.00      1.0
75%       1.0       1.0       1.0     1.00       1.00      1.0
max       1.0       1.0       1.0     1.20       1.20      1.0

selected blocks:
    D_base  smooth07  smooth12  nu_ge_2  nu_ge_1.5  uniform
92  3858.4    3858.4    3858.4   3858.4     3858.4   3858.4
97  1241.5    1241.5    1241.5   1241.5     1241.5   1241.5
28  1413.3    1413.3    1413.3   1689.0     1689.0   1413.3
38    19.5      19.5      19.5     19.5       19.5     19.5
17   249.7     249.7     249.7    249.7      249.7    249.7
40     1.2       1.2       1.2      1.2        1.2      1.2
1    560.7     560.7     560.7    560.7      560.7    560.7
13   695.0     695.0     695.0    695.0      695.0    695.0
86  1371.0    1371.0    1371.0    687.3      687.3   1371.0
78  1711.5    1711.5    1711.5   1711.5     1711.5   1711.5


## [77] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; ls -la dE.npz 2>/dev/null; cat > exact_q.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats, special

def load(fn):
    d=np.load(fn)
    return dict(mu=d['mu'],ls=d['ls'],g=d['g'],RHO=d['RHO'],NU=d['NU'],m=d['m'],blocks=d['blocks'])

def exact_pop_quantile(dd, tau, level):
    """level-quantile of posterior of population tau-quantile. returns array (B,)"""
    mu=dd['mu']; ls=dd['ls']; g=dd['g']; RHO=dd['RHO']; NU=dd['NU']; m=dd['m']
    D,B=mu.shape
    rho=RHO[g]; nu=NU[g]; sig=np.exp(ls)
    sl=2/(1+rho); sr=sl*rho
    k=np.clip(np.round(tau*m).astype(int),1,m.astype(int)); a=k; bb=m-k+1
    def F(x):
        # x scalar; returns (D,B) CDF
        diff=x-mu
        z=diff/np.where(diff<0,sl,sr)
        Tc=stats.t.cdf(z,nu)
        return np.where(diff<0,(2/(1+rho))*Tc,1/(1+rho)+(2*rho/(1+rho))*(Tc-0.5))
    def H(x):
        return special.betainc(a[None,:],bb[None,:],np.clip(F(x),0,1)).mean(axis=0)
    out=np.zeros(B)
    # bracket via extreme draws
    lo_x = np.min(mu + sig*np.where(np.ones_like(rho)>0, sl, sr)*stats.t.ppf(0.001,nu)*0.1, axis=0)
    hi_x = np.max(mu + sig*np.maximum(sl,sr)*stats.t.ppf(1-1e-9,nu), axis=0)
    for j in range(B):
        lo,hi=lo_x[j],hi_x[j]
        while H(lo)[j]>level: lo=lo-(hi-lo)*0.5-1
        while H(hi)[j]<level: hi=hi+(hi-lo)+1
        for _ in range(80):
            mid=0.5*(lo+hi)
            if H(mid)[j]<level: lo=mid
            else: hi=mid
        out[j]=0.5*(lo+hi)
    return out
EOF
python3 - <<'EOF'
# quick test on D for a few blocks
import numpy as np
exec(open('exact_q.py').read())
dd=load('dD.npz')
for tau,lv in [(0.99,0.99),(0.95,0.95),(0.95,0.025),(0.95,0.975)]:
    q=exact_pop_quantile(dd,tau,lv)
    print(tau,lv, np.round(q[[0,16,27,37,39,91,96]],1))
EOF
```

## [78] tool

## [79] assistant

**[reasoning]**

> rt1.1.PPf9CkMB9XCBQG32hYLviGjkBldBuSXqqWuh2gIMIiKzWHH4RGNvVUCQ35spG0rG35T4BoX56Cv8o7O54Ts0aVD4cGBMlOX/U4+yVBv6upgKjkwHRSVeXUew/W3hNF5Z0vXqA3TOjkuoNF/kJx2/J+xzQNAZM8zEYDfw7GNICd8uRWOcDwxFb2JEUvmC3LKqQoUfsP77RIS4Lxx4vJNgDHdqA+x72+CNJ46f2ds2L1xZxkNr1pNpoDH72jaZaO625KFav3Sj61GTMn48FtfyAgvV0kbF6LkqepSb37rvikMZAXFDVIizt03n9T2AO86JCAa9Gl5yOSQIgKeDltsJnXPXJcU2Nj7AiinaQoV2pfTtjcVcbADL/IhNeSyvcfO68QVs0lg4YixgLUKHCYUYyYP6cLPSazvy9DW5XeEEkuAqXRx1ukEOGFOBk8SjuIR5vzJQfvWhPoCoM1toEu7BarexDZEMVEMw65fagPiDU9AoOEjY+5Tifsa5vtp354DTSKXYFxe9oxIseP/IQujf+VapZu+aCVls/f7j32f+kitNU+zqICVPfqFU8OBoiiW8o/L++vEcEscup1IvVjA21VyxNMD48pLenx7ugpE+MiW6W21R/L8WCzKLPXU6AIxcpKh+vpDM/qQWxz+0h9I35the44fidyzAFK5nhGgydT2vvjJvqyHl0pZOUdCxf5LCQpbGIBPNFqXjkYCGlTeBW/nkHZUrFOKOw2S/HXTb9wloFOaoyOWX2d2jsNf/+ypwKq4GhfC+a1F5Wevf+HUftmhuxFd6WjRTS1UGjs7Q9Y6GkoPA8x6TzTJ0cwNU8CFp5H7krPQ9wH3LxcwuRGP+G+dGJi0dKxn9xJjJ6uwqcfEGZ9+5PuJlnx+ZdmMqg1TQGjM9naYXJrR4AAB2/FBAS9/wqX13UZ7I5K8UyRFK5KcHA6jV54bZ/xpjid8Jh9Q6bQGaUaBqyhfTGtyKPqzHIyFw6FufnFN5EyKZCXVesxUjms/hPezEym45k3aIqAfEPK2IIpiL7Doxz6+ZEw8EnSDsPZC1eC7yNcoulMIGwyce9BKpauLFhtFgI4HKiSy59whToKEIiiTvnJyRjaZbZXMLVdUXwPfZ4C4=

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > exact_q.py <<'EOF'
import numpy as np
from scipy import stats, special

def load(fn):
    d=np.load(fn)
    return dict(mu=d['mu'],ls=d['ls'],g=d['g'],RHO=d['RHO'],NU=d['NU'],m=d['m'],blocks=d['blocks'])

def exact_pop_quantile(dd, tau, level, iters=70):
    mu=dd['mu']; ls=dd['ls']; g=dd['g']; RHO=dd['RHO']; NU=dd['NU']; m=dd['m']
    D,B=mu.shape
    rho=RHO[g]; nu=NU[g]; sig=np.exp(ls)
    sl=2/(1+rho); sr=sl*rho
    k=np.clip(np.round(tau*m).astype(int),1,m.astype(int)); a=k; bb=m-k+1
    one=1/(1+rho)
    def H(x):
        diff=x[None,:]-mu
        z=diff/np.where(diff<0,sl,sr)
        Tc=stats.t.cdf(z,nu)
        F=np.where(diff<0,(2*one)*Tc, one+(2*rho*one)*(Tc-0.5))
        return special.betainc(a[None,:],bb[None,:],np.clip(F,0,1)).mean(axis=0)
    lo=np.min(mu - sig*np.maximum(sl,sr)*stats.t.ppf(0.999,nu),axis=0)
    hi=np.max(mu + sig*np.maximum(sl,sr)*stats.t.ppf(1-1e-10,nu),axis=0)
    # ensure bracket
    for _ in range(60):
        bad=H(lo)>level
        if not bad.any(): break
        lo[bad]=lo[bad]-(hi[bad]-lo[bad])
    for _ in range(60):
        bad=H(hi)<level
        if not bad.any(): break
        hi[bad]=hi[bad]+(hi[bad]-lo[bad])
    for _ in range(iters):
        mid=0.5*(lo+hi)
        h=H(mid)
        lo=np.where(h<level,mid,lo); hi=np.where(h<level,hi,mid)
    return 0.5*(lo+hi)
EOF
time python3 - <<'EOF'
import numpy as np
exec(open('exact_q.py').read())
dd=load('dD.npz')
for tau,lv in [(0.99,0.99),(0.95,0.95),(0.95,0.025),(0.95,0.975),(0.90,0.90)]:
    q=exact_pop_quantile(dd,tau,lv)
    print(tau,lv, np.round(q[[0,16,27,37,39,91,96]],1))
EOF
```

## [80] tool


real	0m10.152s
user	0m9.865s
sys	0m0.617s

0.99 0.99 [ 52.   52.9 128.5 150.6  20.9 886.8 183. ]
0.95 0.95 [ 36.6  33.6  23.9  13.4   4.6 551.2  86.4]
0.95 0.025 [ -30.8  -41.6  -17.7    3.9    1.6 -120.5 -236.9]
0.95 0.975 [ 44.9  40.6  31.3  15.4   5.4 639.  123.4]
0.9 0.9 [ 29.2  24.1  14.4   7.    2.9 457.1  45.4]


## [81] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import numpy as np
from scipy import stats
exec(open('exact_q.py').read())
dd=load('dD.npz'); b=91
mu=dd['mu'][:,b]; ls=dd['ls'][:,b]; g=dd['g'][:,b]; rho=dd['RHO'][g]; nu=dd['NU'][g]; m=dd['m'][b]
sig=np.exp(ls); sl=2/(1+rho); sr=sl*rho
k=int(round(0.99*m))
rng=np.random.default_rng(0)
# many U per draw
U=rng.beta(k,m-k+1,size=(len(mu),20000))
ql=sl[:,None]*stats.t.ppf(np.clip(U*(1+rho)[:,None]/2,1e-12,1-1e-12),nu[:,None])
pr=0.5+(U-1/(1+rho)[:,None])*(1+rho)[:,None]/(2*rho[:,None])
qr=sr[:,None]*stats.t.ppf(np.clip(pr,1e-12,1-1e-12),nu[:,None])
q=mu[:,None]+sig[:,None]*np.where(U<1/(1+rho)[:,None],ql,qr)
print("MC 99th pct with 20M samples:", np.percentile(q,99))
print("exact:", exact_pop_quantile(dd,0.99,0.99)[b])
print("nu median", np.median(nu), "scale median", np.median(sig))
print("q99 per draw median:", np.median(np.percentile(q,99,axis=1)))
EOF
```

## [82] tool

MC 99th pct with 20M samples: 12134.844291759038
exact: 886.805353357933
nu median 4.5 scale median 414.27897265733577
q99 per draw median: 2810.506899714264


## [83] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import numpy as np
from scipy import stats, special
exec(open('exact_q.py').read())
dd=load('dD.npz')
mu=dd['mu']; ls=dd['ls']; g=dd['g']; RHO=dd['RHO']; NU=dd['NU']; m=dd['m']
b=91
rho=RHO[g]; nu=NU[g]; sig=np.exp(ls); sl=2/(1+rho); sr=sl*rho; one=1/(1+rho)
k=int(round(0.99*m[b])); a=k; bb=m[b]-k+1
def H(x):
    diff=x-mu
    z=diff/np.where(diff<0,sl,sr)
    Tc=stats.t.cdf(z,nu)
    F=np.where(diff<0,(2*one)*Tc, one+(2*rho*one)*(Tc-0.5))
    vals=special.betainc(a,bb,np.clip(F,0,1))
    return vals.mean(), F[:,b].min(), F[:,b].max(), np.median(F[:,b])
for x in [100,500,887,2000,5000,12134,50000,1e6]:
    print(x, [round(v,4) for v in H(x)])
EOF
```

## [84] tool

100 [np.float64(0.9748), np.float64(0.0), np.float64(1.0), np.float64(0.0)]
500 [np.float64(0.9993), np.float64(0.0), np.float64(1.0), np.float64(1.0)]
887 [np.float64(0.9999), np.float64(0.0), np.float64(1.0), np.float64(1.0)]
2000 [np.float64(1.0), np.float64(0.9996), np.float64(1.0), np.float64(1.0)]
5000 [np.float64(1.0), np.float64(0.9999), np.float64(1.0), np.float64(1.0)]
12134 [np.float64(1.0), np.float64(0.9999), np.float64(1.0), np.float64(1.0)]
50000 [np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0)]
1000000.0 [np.float64(1.0), np.float64(1.0), np.float64(1.0), np.float64(1.0)]


## [85] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import numpy as np, pandas as pd
d=np.load('dD.npz')
print("blocks[88:95]:", d['blocks'][88:95])
print("mu median block idx 91:", np.median(d['mu'][:,91]), "sig:", np.median(np.exp(d['ls'][:,91])))
df=pd.read_csv('data/blocks.csv')
x=df[df.block==92]['x'].values
print("block 92 data:", x, "median", np.median(x), "m=", d['m'][91])
# find index of block 92
print("index of 92:", list(d['blocks']).index(92))
EOF
```

## [86] tool

blocks[88:95]: [89 90 91 92 93 94 95]
mu median block idx 91: 169.92897924279592 sig: 414.27897265733577
block 92 data: [ -41.88  155.5    18.74   28.06  521.1  1218.    410.8   478.8   -91.09
 1435.  ] median 283.15 m= 369.0
index of 92: 91


## [87] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import numpy as np
from scipy import stats
d=np.load('dD.npz'); mu=d['mu']; ls=d['ls']; g=d['g']; RHO=d['RHO']; NU=d['NU']
b=91
for j in [0,1,2,3]:
    rho=RHO[g[j,b]]; nu=NU[g[j,b]]; sig=np.exp(ls[j,b]); m=mu[j,b]
    x=500; diff=x-m; sl=2/(1+rho); sr=sl*rho
    z=diff/(sl if diff<0 else sr)
    Tc=stats.t.cdf(z,nu)
    F=(2/(1+rho))*Tc if diff<0 else 1/(1+rho)+(2*rho/(1+rho))*(Tc-0.5)
    print(j, "mu",round(m,1),"sig",round(sig,1),"rho",rho,"nu",nu,"z",round(z,2),"Tc",round(Tc,3),"F",round(F,3))
# distribution of F at x=500 over draws
rho=RHO[g]; nu=NU[g]; sig=np.exp(ls); diff=500-mu
z=diff/np.where(diff<0,2/(1+rho),2*rho/(1+rho))
Tc=stats.t.cdf(z,nu)
F=np.where(diff<0,(2/(1+rho))*Tc, 1/(1+rho)+(2*rho/(1+rho))*(Tc-0.5))
print("F at 500 for block91: percentiles", np.round(np.percentile(F[:,b],[1,5,25,50,75,95,99]),3), "mean", F[:,b].mean().round(3))
EOF
```

## [88] tool

0 mu 292.0 sig 438.0 rho 2.5 nu 3.0 z 145.62 Tc 1.0 F 1.0
1 mu 95.4 sig 392.8 rho 1.4 nu 4.5 z 346.83 Tc 1.0 F 1.0
2 mu 59.1 sig 314.3 rho 1.4 nu 2.0 z 377.94 Tc 1.0 F 1.0
3 mu -77.3 sig 634.1 rho 1.4 nu 3.0 z 494.81 Tc 1.0 F 1.0
F at 500 for block91: percentiles [0. 0. 1. 1. 1. 1. 1.] mean 0.928


## [89] assistant

**[reasoning]**

> rt1.1.puy7G9c1UcQgGKTxrQLjMOa6LYT3m2AvxIk06oj1gxrR6yAE8/zf4GaqiNyTC69gudlnzXyVYYzn6QJIyIDT2pz72aW0KVJ7nfx6mH3bNCWYVUXOkLLOZkMKg2r4WYhiQSvk4QFUouXW5vbAZoh7gSBEjRkbxsctikXyqObF7vZP0/SFwL0Eeihs1NgfI2Iygj0ExeMXbacVx6dWYmtFmO46N7TAZeSTFlBT6piPZEIM9ubr219vFNjcv4YuXpGps0ZGZtMbV2VpRWObKR5ia3Nav8s2BjuLIGx6Ha4r8NNv+qx7730D+AOKaDwT8hTMqLrbnb+3nmMr1YyAluxiOFACDh43Z7Cuib2AR1EbTQbYr+1EH2eOcQTgJghnbbAw+sxEeWpwPZkPlGlk9JLZ4zljpLVBlk3x9ROyLmlSdCKMyxA2kBnt1Zwp+j0qpdvv+bDuAHXd/XPsCctMM9SXU5U6oK9JfiXVT4+kSSXECje3LI6E+0EaVUfJsIkwFfPDEW6nteIKiNuLeVYr8Sb1oAn2Fl6eWbixrZvODFPDu8EzlPAj3ZNO3Vu22SUavMXgPObPP+U9jnMA+gJPezcIA/SNZe2irDL0QAuGl1cfwQtNYqjrbfs9Nvyv58+1tyBTdJFF7IravK//ZqHgeLyugSsXUvSCKrL16mhPxInXstIZJ8sc1erp1mFTDmBQFQ7A37KidvtL0i3576l5gAcOVOCK/tYLdul6vgcWFbxFqJu3jxaBESqVoKu1BF7k+2F3eIM4C+oPXEe/AUj6BlvSaNG5qDHCpQcCO5rCbEyXz4L+/oqFelw5OYxITy6ikTPT9VWx09oV7OdOB4IyirAGdgFYtG2C8+S4FBkk6diMMtPq67HbQ/o0vaLfNP5fw66hxX3xCX9ZnZYSPA8HA5cW6F4LQYON+cuo0w8pCcPzYBRnGg4G/znGg9OnSYYcsCRfWBoMYUzT6kAeVtkRWM2uZBDXxsSsvMCuqtMo4TgjQCj438Z0/Q6PdY5BIQFKneQ1TOZwz50msXR/zHfgNTo2pmImyia11gu5aUKyjspFjQ3GwShs4m6SxVcXrcqedEo3wAbNkU+hQ8JxlJc8xvOqfJshfYKYa7j31KuoAcxmNWaHYP9V9SNejAVbGfjVw2GDB3yyfgP3NUwGf8eEwZrD5Hmv+BFC3Riw9L9Uvo2YS/TEIxaxmB1Gy0vFgxNkFiPphnvfuWx7KqQ=

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sed -i 's/sl=2\/(1+rho); sr=sl\*rho/sl=2*sig\/(1+rho); sr=sl*rho/' exact_q.py; grep -n "sl=" exact_q.py; time python3 - <<'EOF'
import numpy as np
exec(open('exact_q.py').read())
dd=load('dD.npz')
out={}
for tau,lv in [(0.99,0.99),(0.95,0.95),(0.95,0.025),(0.95,0.975),(0.90,0.90)]:
    q=exact_pop_quantile(dd,tau,lv); out[(tau,lv)]=q
    print(tau,lv, np.round(q[[0,15,27,37,39,91,96]],1))
EOF
```

## [90] tool


real	0m10.340s
user	0m10.153s
sys	0m0.555s

12:    sl=2*sig/(1+rho); sr=sl*rho
0.99 0.99 [7.07800e+02 2.87000e+01 1.89000e+03 2.06200e+02 4.50000e+00 1.21284e+04
 4.31330e+03]
0.95 0.95 [1.6890e+02 4.7000e+00 2.2440e+02 2.1600e+01 1.6000e+00 2.5223e+03
 7.8200e+02]
0.95 0.025 [ 40.3   1.3  24.6   4.3   0.9 710.2 117.2]
0.95 0.975 [2.040e+02 5.700e+00 2.706e+02 2.650e+01 1.700e+00 3.061e+03 9.539e+02]
0.9 0.9 [1.0080e+02 2.9000e+00 1.2320e+02 1.0800e+01 1.2000e+00 1.5735e+03
 4.3560e+02]


## [91] assistant

**[reasoning]**

> rt1.1.H5Oxxts4YIBL8hmxf2v5jcO9G8m8RoFBNod0Sp0xt+/Ucv8kFsYItEDljFhBQmDDEyTdBttneq2OwqY1cvcRsOJurrc+bcDX62TtmW2bftz42izw0yHR2DKaRoqeiuqJjBoCW/dk/4Hj1gc6eESU53a+Gh8BQvXE+2SJ9VM3QFNlb4DbCUv8MAA06A9K+Nwo+wihVXF18j1oB0KKEWiMWg/pRLnT/9r5K4cO5BzgLsvXEeALSjYfQAbwrLCESE7Jh0cCG946BEjhiqIBX1PqkPi589gUiUX1GZPXwXojp4L7eHTgZ4awMFNbfYVn8bgtMX5o/9/BGyAU+I/gnWga98rGOQlBbBPkPEiqiK/kzs+MSCDc5q3EnMruXBX6vldBDWv7vTJ40BenpG52FV0DHGJBEr1UHR6hhU2HB97o32tGUF15QODoL4JADKoNAp8VUoW39B9fDqI6n7dOIu/c0u3TNnm+Z8WnplezZwOaZYDWc4PqqDBXBX0mhOp1uwqa6GJrc9a+4eBSCH7HZcri2bvoT1F0Qe7wNYhPtLcc9++gMzHpNqrHrE02JItXkm9MZiJeROLJ9/ITAcRnyZmnU07afLriygVzRfy3VLvcQh5P898WQzN/JaM=

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; ls -la dE.npz 2>/dev/null; tail -n 3 log_E.txt 2>/dev/null
```

## [92] tool

-rw-r--r-- 1 root root 3606636 Dec 15 20:02 dE.npz
rho=1.70 nu=8.0 pi=0.050
rho=1.20 nu=5.5 pi=0.044
rho=0.60 nu=8.0 pi=0.039


## [93] assistant

**[reasoning]**

> rt1.1.O/z2jzYygI5t+Ujb+UoONlpn4IwY/QSvUsCP/7fG93x5Cwe2vmgLIkARDaGoIQ303SsLnmRpX+3ZN+hOb7+D8yo3mNASBL4oX2knj+3h9jhzVi285NBJd8UgR7xahq50axPXFFx4lnZpsJQ1Ckqg7KztDUdKs1u0/E8M556SCIrII/9txqt9uDH5c9Q1AV1WXq9WqM6evtzCTEZG7M77MoLipeynXOFdkS/jOXquJPiswOsoV4MYuv2qLm3Bd1a+aK2IsadNz0e9sDAEAmN5M7iuizxkNcxFaj2iKcDtjmXKznierkXI3E/ntW/RAwRGL2Xmv5UoMSvHYcZccUybqJBz7D2zKqoBECALECIgunZDouLYlHN1wR/A6jS+LPLfyKzU35rpOXiLsFDGnmC9VouTk/dBE6rKwDCM5UQNHajE85puSamQX+GTQ43qbc6xSmW2Q/DeadFk9IIi2mUATtQOqmyoCsxQK0NWaYBpL6nfNpto8WHDbhAs0kFKOSp+ib7U0VKa3DxLXzaabywEZ+2g/ee1UAnrNvbe3EkK6aoColazsAneHGylMQPDen6U1XHHJhr+aqb8bAQWYpmuxuUcaq+GvUGGo/lfXjF6SoEVDsrtZmNCJGWXVHUv8s3ZNGfpOTuHYd1Wk0a/Hgp2s5O1shbPB5Kx824INBqV9ZCcUyl1GfA0kH3yjlImZStgVyOoQMMRtOLgxwSHnPXJMcc55FFR33wo/TMoKpVb3MdwnyPBX92QwJvJGZtizeZTWEVW6sADLMglHSmDhaFTy0oRbuCgspRKAd+LvjEIoVMxqj1sBWKTjUqZHnZTKoJZsBZzCMaf4ZGKKqkO9vJB5/CvuA5+hqzaoSJFEzoPldq4+UN6GG1Uc/m2KWdFOTuiPnOBchOzSY5JHBOvZUy1e5yMGcFTZzUknLslsDFmZw==

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > exact_pred.py <<'EOF'
import numpy as np, pandas as pd, sys
exec(open('exact_q.py').read())
for fn,tag in [(a,b) for a,b in zip(sys.argv[1::2], sys.argv[2::2])]:
    dd=load(fn)
    o=pd.DataFrame({'block':dd['blocks']})
    o['q90']=exact_pop_quantile(dd,0.90,0.90)
    o['q95']=exact_pop_quantile(dd,0.95,0.95)
    o['q99']=exact_pop_quantile(dd,0.99,0.99)
    o['lo'] =exact_pop_quantile(dd,0.95,0.025)
    o['hi'] =exact_pop_quantile(dd,0.95,0.975)
    o['med95']=exact_pop_quantile(dd,0.95,0.5)
    o['med99']=exact_pop_quantile(dd,0.99,0.5)
    o.to_csv(f'ex_{tag}.csv',index=False)
    print("done",tag,flush=True)
EOF
setsid nohup python3 exact_pred.py dD.npz D dE.npz E dA2.npz A2 dB.npz B dC.npz C > log_exact.txt 2>&1 < /dev/null &
sleep 5; echo started; tail -n 2 log_exact.txt
```

## [94] tool

started


## [95] assistant

**[reasoning]**

> rt1.1.TyiiOMJUicba+GHMdWuAnF1ZaFyiP79gYtEZVBZjVvAdWNn3w1MLk0WLv/e7J07i5gXX6N8r9V5mPkGP3RWx5rKNPWAV6lkoNrcmHh3xzgB6YSxpu88TkedX1v1eFAoC0vLhknhhSzHL4axvMQjMMDFOoiaeKi5PeY8BXSD3v70f+QSO0oWZjlHZpQS5s8p0qQRRY1t5pJ+5VGuB7n5BumWuS9RcX+zHKr0/6Fw0zFFIuxAsN8ghJmSDOObRE78kjtyyIffc65h0wjV3CaBFYn8hGjSG6MT1vfqqMsth4fvLqvHw45dVy59tJqulPy7JQah7ikKCtXnKHdTbq1axqc1ahXXeLfjp5zpXIeVsq2h7ypjTerZPdvOMDBp7FVOSvKwfXhDZb52wQolVporv9N6P+TP9ykqps6oBx8PZ5NtO4qpl7ddxC6fhYsyiWJczGxGccMEk3aKBSTnqrxixrIF3QH6tD11XRlBrMGKVmMpG7THy77iI6Dm7vI9Mihh+5DgmiAmw3fCkeYNA40SYVKrJQ2DShDcDaHG/OKFD3wKcKFqU1ynt8uJ9heKDPAm9dSapla3INb+QzqB1PPvtsqYNTSwu6z4DM7/vsjd4vPBLbU1KmkzM2cAhMJWGu0GqGSe6iIESaOTn/fJpw83JFAU1C1G6bZN38TnSPvUfpEeD9YUQzaJB65dnIYF5ImVzMJ5MF76xXpJWGRkHF45TvvL08TIK1f0zCojPDOYhyA2yjH+VMjLsXXDIoxj9kpN6w1hbKaR+kGZD9/QrIRpU1zlo9XJcN9aTYzkH9WotLh7XNpOSiM3Q9VSslqdNNBBux1qbwZ4Ywfx2Ci99KuY2hv+V4dYA4nQw6SfeTpuY22DU3gO7l+IyvpPvQPSKZOad9JQq1KGhjf5CwtafvvVOGvDfvXwQS5qFYYY1nb4HNFJDIGvgllc1BpiuKS6g3SUmjOA2XwvO715uv++SxhKzoM0Buz5EfUwbXE7+DdGWRgms6BKq9GCdEFX+bwquFBqATLbnWRBQ7IeUAoXLIV4jhyR6qybrtqepIJW9cmugJE+gPFPHblPvKDL4WVnbaxsYArn/nBsxYcRDuj6bBc3wgO/l6f8QwXOFpJDqxiQDWeoTOQ290nLj3vQbcfjTs9jvoQ6BfQVZlK43i4qqqX+N5zVkwRdYeMuWg4H19NlCtnvfqL/Qw2PVJbPe+6sJiNJ2dMb3BOTcS8tzDUP7kcBIAbsMOWkbdIi7WVBq6qGmJ9R1m4Jey0iiE4oCbR7ZSuYxDvNeGpsF7/NgFPPzzVHA4l6acVWsqJ2+lb03RgXSMzKu4SLnB+idkDlOVe5l/pbfgrI27IFPmWxmiCjWeHA6BwKxGlBsV6r0lfaLrnruMh+sHzRCprW3ntsChPY/q9CWsD5cI2Qn4LJL0Or2SxgiYfqpOf9+4e/VXaa+0+/V3HGG7bUmWVAv/3DV7Ha9pguiOkWMcWHH4xxtRuPuoqPZWHcqXg==

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import numpy as np
d=np.load('dE.npz'); pi=d['pi']; RHO=d['RHO']; NU=d['NU']
nus=np.unique(NU); rhos=np.unique(RHO)
print("nu marginal:", {float(n):round(float(pi[NU==n].sum()),3) for n in nus})
print("rho marginal:", {float(r):round(float(pi[RHO==r].sum()),3) for r in rhos})
for j in np.argsort(-pi)[:10]:
    print(f"rho={RHO[j]:.2f} nu={NU[j]:.1f} pi={pi[j]:.3f}")
EOF
```

## [96] tool

nu marginal: {1.0: 0.004, 1.3: 0.006, 1.7: 0.137, 2.2: 0.09, 3.0: 0.094, 4.0: 0.091, 5.5: 0.19, 8.0: 0.116, 12.0: 0.06, 20.0: 0.118, 35.0: 0.092, 60.0: 0.0, 120.0: 0.0}
rho marginal: {0.15: 0.0, 0.25: 0.001, 0.4: 0.035, 0.6: 0.102, 0.85: 0.172, 1.2: 0.247, 1.7: 0.2, 2.5: 0.117, 4.0: 0.125, 6.5: 0.0}
rho=0.85 nu=2.2 pi=0.086
rho=1.70 nu=5.5 pi=0.082
rho=1.20 nu=3.0 pi=0.069
rho=4.00 nu=20.0 pi=0.064
rho=2.50 nu=1.7 pi=0.057
rho=1.70 nu=8.0 pi=0.050
rho=1.20 nu=5.5 pi=0.044
rho=0.60 nu=8.0 pi=0.039
rho=1.20 nu=35.0 pi=0.038
rho=4.00 nu=5.5 pi=0.037


## [97] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 60; cat log_exact.txt; ls -la ex_*.csv 2>/dev/null
```

## [98] tool

done D
done E
done A2
done B
-rw-r--r-- 1 root root 13207 Dec 15 20:08 ex_A2.csv
-rw-r--r-- 1 root root 13197 Dec 15 20:08 ex_B.csv
-rw-r--r-- 1 root root 13185 Dec 15 20:07 ex_D.csv
-rw-r--r-- 1 root root 13215 Dec 15 20:08 ex_E.csv


## [99] assistant

**[reasoning]**

> rt1.1.Mo9gUiFYhc8rJDjTVmlVqpC4VLqujWlGh9Lrd/rnA632dfZN9yQsN/eoR4LObCb6IapVX4fitG3pGvDrAF9APIgk0Dquiop0AWoG4iV3xSXA2uW6yFB3G6wKSV0fzdSEeNwfbw==

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import pandas as pd, numpy as np
D=pd.read_csv('ex_D.csv').set_index('block'); E=pd.read_csv('ex_E.csv').set_index('block'); A=pd.read_csv('ex_A2.csv').set_index('block'); B=pd.read_csv('ex_B.csv').set_index('block')
for q in ['q90','q95','q99']:
    print("==",q)
    tab=pd.DataFrame({'A2':A[q],'B':B[q],'D':D[q],'E':E[q]})
    print((tab.div(tab['D'],axis=0)).describe().round(2))
print("\nq99 for some blocks:")
print(pd.DataFrame({'A2':A.q99,'B':B.q99,'D':D.q99,'E':E.q99}).loc[[1,13,17,28,38,40,56,78,86,92,97,99]].round(1))
print("\nq95 interval width relative to q95 estimate:")
print(((E.hi-E.lo)/E.q95).describe().round(2))
EOF
```

## [100] tool

== q90
           A2       B      D       E
count  100.00  100.00  100.0  100.00
mean     1.06    1.03    1.0    1.01
std      0.07    0.08    0.0    0.02
min      0.87    0.86    1.0    0.94
25%      1.02    0.99    1.0    0.99
50%      1.05    1.03    1.0    1.01
75%      1.09    1.06    1.0    1.02
max      1.30    1.32    1.0    1.06
== q95
           A2       B      D       E
count  100.00  100.00  100.0  100.00
mean     1.11    1.00    1.0    1.01
std      0.10    0.07    0.0    0.04
min      0.88    0.79    1.0    0.92
25%      1.05    0.96    1.0    0.99
50%      1.11    1.01    1.0    1.00
75%      1.17    1.04    1.0    1.04
max      1.47    1.14    1.0    1.10
== q99
           A2       B      D       E
count  100.00  100.00  100.0  100.00
mean     1.44    0.65    1.0    1.01
std      0.24    0.14    0.0    0.14
min      0.83    0.34    1.0    0.68
25%      1.27    0.55    1.0    0.91
50%      1.44    0.65    1.0    1.00
75%      1.59    0.76    1.0    1.13
max      2.28    0.97    1.0    1.32

q99 for some blocks:
            A2       B        D        E
block                                   
1        840.9   515.1    707.8    586.4
13      2612.3  1467.6   1826.1   2116.6
17       866.2   542.3    719.9    692.8
28      2987.0   856.1   1890.0   1847.3
38       311.5    82.0    206.2    200.0
40         5.8     3.1      4.5      4.7
56      3375.5  1487.3   1997.4   2247.0
78      4775.7  2111.9   3000.7   3093.2
86      6268.2  2044.0   3712.4   3442.1
92     18982.2  6852.7  12128.4  10698.9
97      4799.1  2583.7   4313.3   2993.8
99      1866.0   560.5   1144.4   1248.4

q95 interval width relative to q95 estimate:
count    100.00
mean       0.90
std        0.14
min        0.48
25%        0.83
50%        0.92
75%        0.99
max        1.38
dtype: float64


## [101] assistant

**[reasoning]**

> rt1.1.uHhIKzNrRvs1ic+BA+eZapgsXaQLVxe81JrbxfOjgYuUWkqNekF1E/bfqkLw9KZYJRATJkiLKIZl49uVsXFetLSvrOqo1P1bbme4c3rV6MTTwzcmvAO8UdOLMWxVyi+7iYZxRUEzPh9ibqeNlNIb3UCmhgU5uP8q9JADMxJq+y8AZrOnDOTa/57BG56147kXvLN40DOGDlBo1w/3W30y0TVeVPqTYypRVzSuUPpwSaaDy+WzQJS92qeGU8rsItx+ICWzbP51J4eyr193dxengYyHe03H0pmQeQocvC2k8wEL/cbM5yUB2aP4GMM89OwTqf1fao9ULCApoN6NrJVPy9HJALTC19V8YQ+ywcMTqsGZtOzW0Ai9gTwSxdxBYGMeXFT22prdInBDZvUDLhbYcKP9cCgQyilZPuro+Nq4JGKKxEhmif1UUOz8WFLcHeOJuhS5ZL33VO8cDDjDe3R/fO2B683mOD3AhBB0U6EykznpCBGbaNB7x9IMr4lhpMKOnlkeu4YnDo2Mt26GCboiyGugFXvTFeLYbmNUd3hlNeGFIx3Pg/bbTTIu2b4JWhe8G9UFmmtjPk9FONHcOrsOESDTWcaLi8qqmwWrs+XGnEgn/pK9ETTj2+1FR8DoclkFlPUoCrDTf4937ED7bnGQHngo+gemQtJrAxHuqBNoLwzk1+NKHFgXzqP2vg+hzPtrOCwnAfT+TYz739rCvgN540V+5YVfqRFOFHsqwiiNc/h2lAXKvbu9LVpPn+WTiJwdmC/YY/t4EYOKoz1TmGCuuZmrYuLUKH5aV4wKCVrG9K4IieaVV5GeHP9z2IkFgApgsletene+xxVguZFHAm7P4yUDDpIwKwQZPHRhi7atKcLBvRslBP53tuVxthGIQmbtWua0/Ygtfa6rV2Q0CzVgy3zkJjQudoAPQIuBhdlVH/qVXlHJNAkE7zLDM/c7dOSbJsRWCL3A3tbwpY/Fla2IFCx44fd18W6YYlyhHPwDeBVSjRh83nPOhhI+cVEhTLjLNUAQzWFCi/rMqeVt5aWUjHndrYY20YYCva4j0rA0Sys2h6E9FNCiCTjqPavxNWDp/6y5TLKyFasAME3vD5I4q3Bo1rk/Nh/9OtnvHPx07OLIsE4fdhLF15hZp1h+vNfyNHWVAfkVPmXImKwJR29i2Sh6tUHW4STbym7ZtO2KN1otGaHzyGQjedOWMFS1l26zlq7ljZcg7qTP+mwiCAeEvQBQlaBpVHbhtrccVkob6PN+JnTbbFX2AxXIaCeaNqEDqnlgNPA4anz4oYZLmIh3YWsMznQKpWfoHfVsyCKACOt4BHEgzYdz2IUMZw712EQpht5N1NBZ8EwUYXIssUWWtAVq/uDOWaZX7yaCQz0Cx/yjnfjikJ7vdPmn9D7r2cqYVkB1WtQtifbyGBavlHqrO54JZa/pUqwqjyJS1qKO4XRIkBd/l41ucy9S3o/o83CRsf3XvOfOu9RQCM8FtB0zhszv5l4hAK7GCwGd5fKg+UX7Y8bHK5pe9ocwEvZgQncy6yOLELzkTPplu0oGwRndMnFlzll2jhPtZIQT5IEP6VzKsGPM7oS4g/TL3mFYf+PGc0mSZMcRbj1X97Ka8SWO0iOQOysu8MsYKHrPm9IeVRLTtSa7JihKcN68A0Qi1+TlnjSfj1ti9Nv7Rle1fVTQrkGJ8aTi1H2Yf998J4+DMffkMU2VD3xZHe/2v3sSDoXAqdUsX/sJCZGgWZoA+SmBlrCDg89/bEHQWNP7eA5FQMRFbsHNVKfzvwrKkfDbKRhjNcLiMzOzFeLMb45R/VnvPXCSYY1IyXJsZSdgLBIIEkPoGhQdEkSuIh8Vh4LXuuuWXVu8flaMVRXN/0QoCGQApBNTweM0OPhkkBEmPnbp9ZFSDVwSMzps72LHWJdfhkSboegd6st6TJPedPgPPhmrDPRVZPG0ofzZaKDxb9iQYo2DewhHNN0dWP5yHmAQ5JCoOZJPF6gkecyyVN4PWJi1ssdkSRPKEzzEiPsGoQR+lHYUwk1szsjvovaKSJqgiFbyjGALuIl7Vc3BQEK9twaN6XklY5JPJpuDgRMNA3pNuobXtlVb0tnG3XL76cSifdLGtNcV+lPzrDeQkbiYlqNHeRmvbDlnRJjPKFKkSt/FKMgqiG0foZxfdTp/cypHe0o8FGBgBs58tb5+6tS2ELk7anmqJB/XdqajZMCCRHc8lTx4DsKvLNjrmL5EdCg60paQjKVDECqJH7kh20Ja/6fOLdOiVqvla6e5BH8RQQWaWSSucohQWkJbWzphiVY+1DnXLjj8xn/UbKbUDC34zixA7a9gkymDN3KyD4RChNpzbNK3r1aYviG6pKuKeGusXYtCyoX1S3Au92JZv/xcopaHfjvRAubhcDUOsSSAo4D48Em397fYeAF9vB4hcmmajVddLbD3e02TvDj2dLT4D4751So+DdMjqk7A47c6DSrSkSBJ4AhO9DXjrt0v7Ii8wFXd23ZhRo2Y4MG4wD+AGdiIBI1HTG5Sqy8uCH7rM0i0HiuNRvMG+JZCTC4FluEQN+Lh0GNhj7WnpYBYv9qZwY/MGtFa5dANMyBnpw33fL6bW2tZ8oKb08w3cpvF18qYH3k8Ho4EeW2br+CPhZWHy6oecVaTP4SFlQ7xf85iA6hWIF98qN84uEX2TKtH97yQw8IlI5fefKWVFf4kHecWlVB2ytyQBGoqmK0nqPmytRELod/T7lZBtpap6ZVK7P862DwxkZW7nxHe1Yn8tWHTEsLSbJJGjvUCzrjoXfbMI1Y3Y6Tb8iVnxYjji77tjwOSHV0nWvGQNIwGyRrYSvxU42IpngVPfWoOpZX7BWkB+rKxf/rbZ1/rPLhev/wFOSlZWejEnj64kgwKCTjsWwUXVUybLfBgjCrQ6XE8pZbu1L+uPPbQadvMdiTuEfxN0H01z0sU1AtS1NOmmVAhedtWCOlGpvnbg4YzoI/wOS+0f5nS2ENgGUv6Dr5ZucSU/qvx+A4P6vcIC5DfL5FKyIt28G27imtR+cFStjd2ufD4fHaiAqJw7R/PpmiKp7ZxLDwIJgcCbVtYRpsnyBSGqThxy+yMa0DuaO/LXwO3jFrxrgadUOk3NndVztxv3g0gjibT5aLmoUryVO10Bh41RUbL2F0Y7lzlThadSZ84/jP0nveZZNZ42WdBHIKi2wE8xp4pHzryfesuirt8P/jZZyKQ2go70N6pQi7ub6zztN1b+unYNn7kUMpAsctkn/gw5iB4Q2pQ48S0jwcHAbmx2skepVKUAY5Uk3Zqkqqm7isAA7YLGmw6ZE7J9eRoARDkamk1cc6WzY5mKgjNx93WhgmA0lTj473iIDcZ7p66KK0YFsvEPuxjH0ZKBf5A8DWwW8rYfaGfTB9BCPPNRujlcRCaIf8TaqwskFacX34TvB/IiQqx9C/e3guGOhe9O6nmtUDscSsgnaQeQr5On16/Z2xYi43cXec9PH5a44bq/8uxib7XWmnycP+r5lrzCfn8wgFsoP5GBDVmiutLN4LfvcMZlz6F7FAJM8d/lExA3YHwzH706Wzur/GSFHQGEkCgjUuScJPePFga4f5aNGeLmSjTpwg6WuasT5RK+eLxlbLqiGVtVq+xN3fecD4xdlvHATDA8mV/8kh7LOdQYU8tGBOk/d/J6txNVWId4Oki/LLPDOG5GcRFdGECVhrz+B8qQqEgph2iW7GObWpfbuYhTcgr6t8vnLh3EtuDlyBoQbZLwIWk9ArAPzvAj6ELVPURwX/vZOtu1er2IDGDfw3rkXoaw3XTv4Myf/WrS6BoPkdEmyJtsmz9hnzjmhhV0Ii4lqbl7mtdT6YKSAGJuF2UxlQTwyfAFD8k4zg/JqjEHub4NBC6bRksAbwEDFSewxLHOMXXK+XuIyDqxMOHSNCfszkWQMjvP7AodbqD9R26MiwasmtNdi5C+GofMShuF5aO4EafYo/1f+Yr+FNuOAOCf+UOFT4U5C2UbVM0aLRL0QRtR66AuOtM1i/U5Lg5o8LN2isCDwNdY05pBwqUflsQR8+Y5N9Bj8esbF04aCrKsqXxuTG+zazod3CzwfB0r7V/MO4WFUAXs3SYzFW5RSlwkFJ4U3RJ3uP6fohgOeBizaVBIkzqjLTXY+ltbCVoUXYIBhurCMDfmD3CDNuNf8+DLxCCtTEJ8Z9xs2GN5dcANQb0VJ3xtJVD5gatAkK56iFwdAb108m6PhWBk1BHfytCnpfgsK2QPQKrFoBUnbX7xOmLQwZXkrZD/0Vv9OIzWzQhUi/hEE8dJUAVXlhlKqG0jo0JvP37ltPt9i7UKdFwBFoG/5x8iZ3N+YVnapBbOLyoiQJKbn5V8akD8eYnGNxciqNOUfj0TPj2iZTQvPuIJz6QBqrJxmtr6MQW/hBwS5yDmTr+nhhwBSaRwm2BYI0VSyBC9ccBa01jw4dc9hEw/lPdJfmOdrD9r1px+36IZppdHy+V2V2m7J5LtPhm74IfAzEaqpIKHXPOeOkL95GJWTuCXs5io7Y0qIKrVDVG30dpqvIHzHIhlZc7MLENnWFZd0vpzqbebcSMuAqjDZ7XAsyS7aIelFfQ8LX83cMgWDfPut3HHyomPd6h3uagKoEwlCEM2WxjHdyKCnzTtYOFsop98eDGStEUHDJfDS4YdCyCTozJflvvDhNMWrCtYgWyc3K8L1t3Ix1KAZs9W/ig+7QI/HjDB20oywdXS1uPoZU2cHnk8yAAy8jpoXspCLPdo7yl1C0BkSlsblkIgR6QUssVp2ZghZ9Fj7yt+1E/i/sA6mjjfeg0rWuj+pFNCdkN3smPTpD2kO+iUX+ijqnNcZIAj2u8KOMiRP7enmI8AJIjTepeYD4EN4rQVsX8hg/QNF5tpsDuEecK0w6IuF2UWiA9DxIcsiYm8lh1ZdPV7ETPMl30Xdo6eAtbxQbnfpI6JNLBcgVUUdgMqyUR+m1mgLxQYTYKWFxCU3UDNb3PRf8RX8KQ6gu90H1EytJ6SLv3yYnLfr32AHu10ML5OBM085IFuJzB6hNHlO/pKdj2u+HOoNF7SDA9rR+eoqNfoz7TUMiOjk1gCN4FAG4XvWgPZKzshcNG7xlvfDnCXaP+FtN0byLYYOS301aC8+VZUpJrxw1oQA1u6Q8Vmim5WgZZ8f6fA/KR40ME2gLYGuk2bf+ADoa81/OdaVM4EOryn45fMreKj8fHSzJp6P95cVxnq2+UlOhZngVjP+NjIVVXp45oNFLNdAEQakgmhg8wJmFguFiNMpkCgZPMzbi+/24io+b15qR1S3N3R1zOc6wc+Y6ZvPvuvVzpASc8kAzeyonb6DrB5ScFpKsp14FBd1HfDdIvNfEajLQTD+7ykxfocRwzYbTizyBBlJVIqa/Wc5lF+qyPphqrL6D6/eqDItoLQmaJ71VlAggC6g6ne82CBFDzw8WspJK4sGOKH969g/XpNYBvik1MiiwURnG/Uj/6AozYeXbxoC4cPZR/6QuMHxHvjEK3qj9Zy8Vvu3O9h8NWf0njWdOyigLnTyW1kiMqyAaUfIfnuo8M2iD2nQ4n6sEZBfWwMQFP2BZ6x8+j+UrjHlGzWJ98Exuyt0LQKZyozC8ryAL4FkfDjsFA3ww7v4DNfd9Azc9WCOT/RKOZeU/H9bCyhE/lQKh4FZB6hZJQxnLyFjeXL6bR22FcipX1UdIRzDpgKmS2Py/DyfyqCEuLJVwtG55Rf+zyalGbyd7QUgpRF1Hprp7y8TyzvH7C9fvMWjmvTnWVtoOGkMsHt+kfwlY9Son8rx1TUcbG4oW7f8/GZukpfVbk4mMDSk+xLj81sR+r9cUf/KdRVIK4zJHBbGgjtMpbx6bIMymPOjjkSRO+Y/a6kjj22EqEWsZlfGJRD+9OkMkPaMoKdWLEpSegDgNl5qd8cVK0FVIPz3QJjGX9eQWJzjuwTeNpWxoBtiDXMOEPs1BQ1zck559UDA9QaTH0Dw7vMCSLrod/gVTPMVb3SWWCTwkxAx7oEXuwPLcYacLVvFdm2X5If5bly70l4ajdxyUQzBkmBRVYaOlxuHuN0ng/OiQHt6vKaWIkBO9fahIxygtzmOaJPgiorK3cu82T8Ed8S6w1UHM+zauWnOKEgEAZ9h8EoQq193xzTHR4yBx0Rw8huzUn0g6Y8BE+HRJZplGWVYS19XKaO5QbaE1JNladW6K1KYHB6/WlkwheYfk2KaKwa58qIhxbxXC/mu2phDIMVACTLoVUr26JWFH8N9QjgZAF+6RqaXbZZlhGydQQPmzRHz9X29MqQKuJ1Jxzvxvt7p++yDRQVAqbHMEy0ebQFKoN/lodWDTPiwq9mkEltlvm3TNpfchikk9dbYDr9M3oUKJQ5qKZa2G+vqHJrCOHkPRc6/Z3dlgaCrKAiFJ+I07A7DHqqD49jyvBKIvMcfg1PEdCwxCn7JwfxJvgX2yqJoZqCzPBjk21RtHatIgiOKHdVwdD9JHQ5Tit1iPPH2z16LweuiRK+d67x+T3j+weDRYmJin5IycYrIwDxV1E1rFpHMJHEU5CtFNjGyr45CO0HOn1fGoYuZ7vOgf/YFb0lcCXgm1prgsSKmCtv7KxXt6zCwuP0OOme2VxIFzheig2XHOSIVBO/3xDkDsFo1QokjvmADcLuh244VnrnHje1cpUs9nRFZdMOsZnOp8VqDC3yTu3c+BITet2J8laN5ZPMWqyuC4XUsh+qCcLwaUQM5Fwxn3iQVuwwh1x60tdIxdwBxNMD+jsNo3uDxtr9Rpxo+TZebOd2ufbEqbP2CadiA4Tirw/2+pJTlI0cUnqkUy2J0l6158ueIXsfPLUwHcR91zXjBbqVmciDBmnwa1FzfVkLmq4hfI/J0kBBtfoxxrfouM78Zt1YFM8V0R21VEgavYd6UU/BJMCj1ROjHDbXTTSUADbNqqzYQOUSZNRgbtS7PpvqtlCDq5XhfqI5/UCIWzfUFnqw8gVEPLBSFdVBdiNptLt20xybpZ1BalSLWMWwEqo6ZGoOk21qD1ysqCefdtOEw5c5llQc1/LmC/jLjC+hqCXvky/WOtKIVj3dEoCy+JRH6ZZFCZ04NY5DI+qodr5VcFNT7orRhnZO/WeyVP3fI2nhuDSxMQnNv2SkZI1eB0unOKtJE0/lYqGore82XYP/VW1n6D3eBOYzv2MYTbLkPNGaJqRVvt0bOebIsxIaCUjS9iX8fqlvCm6nBtDwE6lDlr5J/aJ0zfQeYYykxu80fvlyc0zfJ8CYnG0QZZOj62gbjsri2+MsVfgOCyakH4Dpieubw5uxFhzuav6W0TPWUT9RdyR9OeDUPdAnwrGFC9wT29XvsazKeEFE/MW2vQsmQNt8mdMiScJmTuBMgfOm6fxGnkmR+RJIvgrkKpLkrAWRZbhZTNb3lk9KnOUbo4iiiTq9rh/GDLlVt2VLlbUL5IVIt+CTNejrmsW8HQ6cEBA+Ze/m+XtVA724GZFYe+kjauN4sYyuUzAxHVnCvvPoVWipvgOgOaOXjjBtAhvcg4bQb1Uhzu0xtDbDACq/E/GWCn7uDKLWma1/24j9EPzfcqCWuOFs9w0tvWPtgNdU5uU/xlMcMekZWMar+epgO2GGVcaucPNWFHXW4aU/8vYiqkOwe9/2G58ggfN1r+KTpuKTNhN3gBPiC1YURjMdbmgYPlnzO0WwuS2/sGcWfUzmgnjezQYnHbJoJu4Spxv78AGLeL80UiML7oTwaUQkwffRCVnr0rbJUCPrILqx52vMi4TtfrL6z/cH5ISB2Qz32R1cXqzo5cT42MpHELZAUEm2M0d5P9JnP33dPG1yBBwJ6akF2BWucJKFlwHjK9/uqFXeb0BQo2EHlG+OJr4L3o6xvGMr62l03Dp1iDwJLFW8wQwUBjYdl8hqoU0KoyDqMGYGQ1PRUqv0PqvWbW7AXprej0psfklsVQMj2c2ZT3l5CHCvIMyCgP4onE9+w+HRb2CT8bwNIBmHhzjtCJwhsLyvaRoW1HWfRjINmMYXK6c9cObYzleDRs4TZNbCdtg83xaM+ovtvnHGRqZvIKsfsQsKTeknRg7wzTJonHp9Vrz3MvXvWplWwBiLuV/S1dwnbWDftjKw52aZ8mdqqQNgha+da3D5K+CrC8eKNlktHTcYJ5DMrBm89oqY7KdnrMwdvmrCJI6/kIsGmXu/4idsH77/nGh24rh9Pasyl9Bdg5OG6cU2wi8r6Px0nOI80CvwAfrm6N1vuJC0l9/3ZVcz1a6vkeniQREB0h1M2m9r9a3raBbPLej9J7uxKAxEAPk/iPz+F7yLj5x4uaEq7hiokwozd1LHDSjBTn5QNjT9wFflYLvZzbRqfHp8NAm4plcpcm7JBDaXcyQIevL6hoomcc5aGhZpL0EPH6W8hA1HqLGbZ3f6soqIDBXL2f1uojOGtnm9SPxSdiNPYzK/PDpDoTMiys2DOBdNYCkGNBdFyAl0sxm2V15bVDL6N+uycTKCZmDUbAs9bVGxmmai2e1UZUvXAXhOztD3+q4rpfT1HXhlz/q5yCJcahnPFA87Z1mQzidxoyI80hehmUkny4kW8jfVHpMDX0K61fuj8v/q+etW35F46TNxmp0qgqR0TQr8q1X61ITzIzrgu2y2hxosyf651avDH7cwpRbx9Dy2DZhyb29HQBFycuXgWf3QdnW7jNYJYRpbTnKnGGQmzyW9BClK2wmO1ubrBjLh/Ft5bgjSCWVrLQqMEvBkw1VZeYf3Hesr69IIcLQ9qQ354LkszAohdLmHK5eFyrDfujxApQW1kGv+rZRHq4oPZ3wwUi0ZZJjpEDOtkIzZT2ghIogtC/pKzzimazWY06+ORLXmDDKvwSKW+JP3cVwKWoXzbIze5ZJHOzOfD1TsdwDC+wRGnmPQdr59Fk++QRzITjciuv97kirf3spM/Jf+qZVAxqEuN5cujxXwDPtbkLx8qbXp8yJ9Ge4ai3QRQeoYDtLusWoaeDtGk0vjF1C7V4Tjhf6O9fC3ys8hKODnU5Y29qvhIeaCIPcwfH/UyC4oOzPAu9Y/838DAaZpML1gx5c39ogzGrjpIV0+NKiKXIvrcEOWX//NYqyTvkUybZm3fxlkTjTdhqU5xd6h/GksQcc0l7ckzY0rVE6RdognlJ1/BPIEekWzyejYST3W/gsx+pg4qOtchUbjZ0VvVMZGtlXadsUoyWdkTEgSBwIMnX66hrrl51q1ngaVHvNhK+icFYGoxTJGXHussa52YrZDbisYRdEEZDq7Do9BfHT+uIW9HA/263V/havCtHvuvfdvD98MWT/EpKqkOP1hzMxIq9a1PhDota4MPN00Jm7ZCG5sojiW/ExQUBiLQG5yh1KiZwQJU+dCtzvGf8/ar1a5ckD9yhzTEbtJVOWFw50y/6kwtLLEfCMKzCn0QyJpyUxik1kbGR6r73Js+RS/vbIuWTP7cXRG1GiE03p2MtDopG2198sZcKDfoeMwy/aFX9HzxQjA6juC2CKF/ytTfaC0rkAPT4RGTPqz0ZvBCnJJ/3ePt/sJa00JgvlnUnRO6V/mzu9GW3x4r6YiJ2onPjGbQxc/lZj2hkEbjfL95kT4+5B8Dqv1tUcFA1+JzVaMsTaR74u40nRcIvjf5sBAQlm24C4t0s=

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > coverage.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats, special
def load(fn):
    d=np.load(fn); return dict(mu=d['mu'],ls=d['ls'],g=d['g'],RHO=d['RHO'],NU=d['NU'],m=d['m'],blocks=d['blocks'])
def Hfun(dd, tau=0.95):
    mu=dd['mu']; ls=dd['ls']; g=dd['g']; RHO=dd['RHO']; NU=dd['NU']; m=dd['m']
    sig=np.exp(ls); rho=RHO[g]; nu=NU[g]; sl=2*sig/(1+rho); sr=sl*rho; one=1/(1+rho)
    k=np.clip(np.round(tau*m).astype(int),1,m.astype(int)); a=k; bb=m-k+1
    def H(x):
        diff=x[None,:]-mu
        z=diff/np.where(diff<0,sl,sr)
        Tc=stats.t.cdf(z,nu)
        F=np.where(diff<0,(2*one)*Tc, one+(2*rho*one)*(Tc-0.5))
        return special.betainc(a[None,:],bb[None,:],np.clip(F,0,1)).mean(axis=0)
    return H
cfgs=['A2','B','D','E']
dd={c:load(f'd{c}.npz') for c in cfgs}
ex={c:pd.read_csv(f'ex_{c}.csv').set_index('block') for c in cfgs}
# align block order: dd blocks order vs ex index
print("coverage of q95 by interval [lo,hi] (rows truth, cols interval)")
M=np.zeros((len(cfgs),len(cfgs)))
for ti,T in enumerate(cfgs):
    H=Hfun(dd[T],[0.95])
    for xi,X in enumerate(cfgs):
        lo=ex[X]['lo'].values; hi=ex[X]['hi'].values
        cov=(H(hi)-H(lo)).mean()
        M[ti,xi]=cov
print(pd.DataFrame(M,index=[f"T={c}" for c in cfgs],columns=[f"X={c}" for c in cfgs]).round(3))
EOF
python3 coverage.py
```

## [102] tool

coverage of q95 by interval [lo,hi] (rows truth, cols interval)
       X=A2    X=B    X=D    X=E
T=A2  0.950  0.929  0.932  0.933
T=B   0.964  0.950  0.950  0.951
T=D   0.959  0.943  0.950  0.949
T=E   0.960  0.944  0.949  0.950


## [103] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import pandas as pd
E=pd.read_csv('ex_E.csv')
out=E[['block','q90','q95','q99','lo','hi']].copy()
out.to_csv('predictions.csv',index=False)
print(out.head())
print(out.shape)
EOF
cat predictions.csv | head -3; wc -l predictions.csv
```

## [104] tool

   block         q90         q95         q99         lo          hi
0      1   99.602143  160.989299  586.353348  40.581273  188.670570
1      2   97.875797  163.584363  981.859546  51.568271  190.190220
2      3  110.327250  184.196119  891.742759  35.445016  224.157935
3      4   33.275132   78.458053  451.537334  -8.722953   99.790190
4      5   27.577156   47.614024  231.248060   7.914493   58.317242
(100, 6)
block,q90,q95,q99,lo,hi
1,99.60214266544968,160.9892989779736,586.3533478614561,40.58127298721124,188.67057030991052
2,97.87579702680094,163.5843634852372,981.8595457566256,51.56827096733392,190.1902198038388
101 predictions.csv


## [105] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > exact_regret.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats, special
def load(fn):
    d=np.load(fn); return dict(mu=d['mu'],ls=d['ls'],g=d['g'],RHO=d['RHO'],NU=d['NU'],m=d['m'],blocks=d['blocks'])
def Hfun(dd, tau):
    mu=dd['mu']; ls=dd['ls']; g=dd['g']; RHO=dd['RHO']; NU=dd['NU']; m=dd['m']
    sig=np.exp(ls); rho=RHO[g]; nu=NU[g]; sl=2*sig/(1+rho); sr=sl*rho; one=1/(1+rho)
    k=np.clip(np.round(tau*m).astype(int),1,m.astype(int)); a=k; bb=m-k+1
    def H(x):
        diff=x[None,:]-mu
        z=diff/np.where(diff<0,sl,sr)
        Tc=stats.t.cdf(z,nu)
        F=np.where(diff<0,(2*one)*Tc, one+(2*rho*one)*(Tc-0.5))
        return special.betainc(a[None,:],bb[None,:],np.clip(F,0,1)).mean(axis=0)
    return H
def pinball(x,c,tau): 
    d=x-c; return np.where(d>=0,tau*d,(tau-1)*d)
cfgs=['A2','B','D','E']
dd={c:load(f'd{c}.npz') for c in cfgs}
ex={c:pd.read_csv(f'ex_{c}.csv').set_index('block') for c in cfgs}
cand=dict((c, ex[c]['q99'].values) for c in cfgs)
L=np.log(np.array([cand[c] for c in cfgs]))
cand['Geo']=np.exp(L.mean(0)); cand['Med']=np.exp(np.median(L,0))
M=np.zeros((len(cfgs),len(cand)))
for ti,T in enumerate(cfgs):
    H=Hfun(dd[T],0.99)
    mu=dd[T]['mu']; ls=dd[T]['ls']; g=dd[T]['g']; RHO=dd[T]['RHO']; NU=dd[T]['NU']
    sig=np.exp(ls); rho=RHO[g]; nu=NU[g]; sl=2*sig/(1+rho); sr=sl*rho
    xlo=np.min(mu-np.maximum(sl,sr)*stats.t.ppf(0.999,nu),axis=0)
    xhi=np.max(mu+np.maximum(sl,sr)*stats.t.ppf(1-1e-8,nu),axis=0)
    xlo=np.minimum(xlo, np.min(np.array(list(cand.values())),axis=0)*0.1-1)
    xhi=np.maximum(xhi, np.max(np.array(list(cand.values())),axis=0)*10+1)
    # log spaced grid per block
    frac=np.linspace(0,1,400)
    X=np.exp(np.log(np.maximum(xlo,1e-9))[:,None]*(1-frac)[None,:] + np.log(np.maximum(xhi,1e-8))[:,None]*frac[None,:])
    Hs=np.zeros((400,len(mu[0])))
    for q in range(400): Hs[q]=H(X[:,q])
    Hs=np.clip(Hs,0,1); Hs[0]=0; Hs[-1]=1
    dH=np.diff(Hs,axis=0)
    xm=0.5*(X[1:]+X[:-1])
    for ci,(name,c) in enumerate(cand.items()):
        M[ti,ci]=np.mean(np.sum(pinball(xm,c[None,:],0.99)*dH,axis=0))
    M[ti,:]-=M[ti,list(cand).index(T)]
R=pd.DataFrame(M,index=[f"T={c}" for c in cfgs],columns=list(cand))
print(R.round(2)); print("mean over truths:", R.mean(0).round(2)); print("max:", R.max(0).round(2))
EOF
setsid nohup python3 exact_regret.py > log_reg.txt 2>&1 < /dev/null & sleep 2; echo launched
```

## [106] tool

launched


## [107] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 60; cat log_reg.txt; ls -la ex_C.csv 2>/dev/null
```

## [108] tool

Traceback (most recent call last):
  File "/workspace/exact_regret.py", line 42, in <module>
    M[ti,ci]=np.mean(np.sum(pinball(xm,c[None,:],0.99)*dH,axis=0))
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/exact_regret.py", line 17, in pinball
    d=x-c; return np.where(d>=0,tau*d,(tau-1)*d)
      ~^~
ValueError: operands could not be broadcast together with shapes (99,400) (1,100) 
-rw-r--r-- 1 root root 13209 Dec 15 20:09 ex_C.csv


## [109] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sed -i 's/xm=0.5\*(X\[1:\]+X\[:-1\])/xm=0.5*(X[:,1:]+X[:,:-1]).T/' exact_regret.py; grep -n "xm=" exact_regret.py; setsid nohup python3 exact_regret.py > log_reg.txt 2>&1 < /dev/null & sleep 2; echo relaunched
```

## [110] tool

40:    xm=0.5*(X[:,1:]+X[:,:-1]).T
relaunched


## [111] assistant

**[reasoning]**

> rt1.1.quOsBtJYeTC0MCXSTMnV+bvkZVKLpcLEPd3jknRZJQpV4GEEzRePwpWGo47gfY/oaH1Gb5ShbYzJ3ULDGIR5E6EvmsnLzD0ban0mmWhtI3/4/XKC+zAmWrJCLQI1pjsyJuZfLbikIjjALsRHvUZ7DdLSU/Ckd0DzThBNqBdnrB+XnDb+2w52ycHCH0irE9ZJuyA+pQO2rXdPiP0m2gu5/oGcoB4V7R9tir1OkCfPHyVwpn4JBETNSCP0s/V876kqjI8PnRxebBeph0lEzOCm2K5CXbuyZdEgeNSNIM8CmrQsCbhqBuGL/I3BO8CowDTFO1XFS4YUb3iDtchvby/wGT8TomaMcE7SEYjCpwTlyiXw0exdujGi9Q1eTdPci+YJjy4q2c8GaN3dRA/KxAgLzUZVikQNDTyyBsuBCIsfX6Y1FZiLDD3XZOeQA8+0ugRGP3k2NS4XgDqZowMT637tf7HuVtQp55lX7RPiMsSYgHlhZII4XV/cXt+CU5e3rk3LPY19Mh736M1nTc0bBJ+iE67Vtcpj74QYpGxbQTFjkWONzuo7GQvM7rupeDBIbaOiotkGEiHP5INt/SLexGOgHT0+G0x/RbCKOmb7haazDh6iODhzcd57VUZ+xxzC23iKTx3nfWfV7Bgqx+aQDi65J6eOl87qtpR25Ds56nAVxXQDaenydOzs9XM5tS4HTGT9zkoG++6zvaVZCx7D/c9ngj7nCtPgtxH6XrzxUgaUUtnqYUntqOwF8oDSV8nody25CZrJpJyIc46YOS3C2TmD3iS4ZYH7FNSnrRjf5D38Tcgm/iVwd34+taTFfsGKa8T/Ke1OiwwiGIKvSiesiaI4ZIrk5Ci4CQJw7yKJjiexk2ap2IpBzRZ3mUFhCYgktd0znaTciUBW1BK747kHZynJOyNYMpWZ5xBASUm/B3nmQ39r+W0bldAKS0g8SgNvWEn4SpURisyJmEgLG0VIbAZ/7b80Dv0QxVXP0rdo7hVDKpA4v+BiTTfsANTDFdKVCc/RHH+pwuq98+s8jc+vXWjOEI304sOO2bWM/QkCfUh3enltDNU7dZAsLyx8249ZOP+Rjtxtkq3OlkhsAYotlz8D82BI99zzs9k5kCIkEal8fI21XFUUwV31zITpLAyLXM3SpzTWwKuQ+019mXL0DlWLI4r3ZxfWccQTWr9u+UspW5kDNDPZo9ULi9tU8dt7ywauQ1qOy0oiCFtVdyRplW68CUA2qvMl4aT8YbsvYWPTprukjGBcXooKChT4n5lr4MvtSqB1ex9/SRkyj79qwvBWNuHcm5mmxTZC9q8AilRvLMbwWF5XXXTrD+ztogITy7xb04a+1wTC6ruclJxRXfScL5HZV4NuwSPNoQlPkoMMNZxl1jdpCLOorCJvxKtCNe+ZdiO+F526Jz04x8P5xj2i3CnqFibEJup0kCidbo1vcetRczZiCmUXw9V+QlHemRWy6QQbHg/7W8DM01AhU4IuKIKkglDWX+uVSpXueRnDou+3Ke3Nzq7foit9xFqo4qJqJ8MrAayhzwGzL4gyvFgzGb0BbljM/8zKDAAnjCi2NDoNG1wTmJsbNSmW1koVYXETBIR5z9MDPFreZnzSBlLXl1MZPjPE6rf2H9/MI8FvQ4fa/NOYHNoU2i8IrO4J7xgtHGs8SQsRAlI0Gl8CIsGItGJvfq9qQIiLenMv06aoM9GY4mJWVeMnB+5M9GAKx4hiT6vBm+J5rA5+7DigbjiG2q5MT0daspzAx+wbIty13kPafF8ZFHPr6xx8A6FySlqFkVadLFl5NpFcI07EMi6oyCzQ0uQWPtAd7AqgdOM0r0m7UEQ9vYAIAmwi2JRKXpzgsC0xWzxUSbG5I7QR//OxPX6jhUys2CB5ZVs06AAIe0g3SdalpNMJs/ds1RcdWrs5zkpeC/pVybHXLR7cDGbUADMi/lrOFVK2WS4Q4yZayrnKQ6qlmjKoL78PDRiZ/+liYQVPqXEBVs3E2AryExaZzvWtXToXS1M+RgsBmaClIzWJEMuaoWukp6hhK5IurQh/+R9Y/XxRijH8XuP/0ZDs5slHZqnuwqGxdVFVnAq7iysBNziAnMYp/QYUatG0fHg+dnS3R1BlkVeM5m9ng0qGEcJP+ys8ol3NILRk30OXBNH71WezoYhdo5k6OQcSgVqOwSfnElQ3N5vme64M9RLvWyIQXvYQDPiAVCW4k7B7qkhlQgTSevS6M7JyBJIkFjTKD/CZ5K3knVLKUvtmWZ1LuVyhAWJNmy9yEBppzx1lmPvBCXV8G8xidg+myhDNai9XBI42bCaWjVwTxVkHQETmSklJ4pb7izLIv2ESRL3NKvvoE4OrBRdA9DZGTWY9zGcE6yefK/2X7caz/p+fUVVKz4k7sd09bY8ruQtiUcqcsG9GMkUxBCla8fFxA3Z/BDMQiJ4pC90IV48vTDkLfeu+nSjG3J5Ds5+DIa/ZLhpx3ZQaEhAQVva2S5DdaDSBLle0NmsF0U55EfPohHJi2AJU1EC+R4jxkYNjDxscErahZwVzHODjtamzRpojjmGL5T9rXR1cgRvvDeerOMQYE5770iJbm+eukP3lVwmrdD3LEFkiSPawgw68rS0iEIVWrJhTVdhW5G3KtIopaZmC4/4ZHfHtp9/zBjdQmybGpkB8o6m8H4LtAEUwBB2fRzJf1gAxiNXGT+IrDTOZGHtIeAn6YeGvm78cAMTigndzy+sueavz/6m25aeuBrpxVd+iRld6zL7CNGiXVHvAFhgI5HySGvT0K5Ciu6dcqsDrUc1CYraJIs9dQnjK0WHcE82Yx2Ls31riNR/v/oMUiVre8wM01xYWpztUf5rRFpJPbuFQJfTgSFEVj0pUDBNmSzmW+jOpEgR99q+ecB7zAuwUC4FEwcghQUSqvuXrA5RGH+wM+SVdfuIRUr0LCYqF+QRwq0Ko8VnCJGqMc/E42wsoxEzV7ibmCGwLgA4Zf1UrTb9UMZQUq/EeRkzdh9nU+XbE5roTzdGyaIkKDnf0llLQQFdH+uws6LcZcYqM8g0JXMNTiodIe0hUeMnNfH/Zy0hJkLtDDHe7Vr9eG8fIyC+NZRqL20tN1QjZNHTSw1OTaVIRuwYYhOSCsGUoEof5iEsoRHLxgOgmw66j17lqxgnCeuAznoxDLyuw5Sd8FWwqSl+eCnXZhXYeT5UU92iVSXw6pRiksO93DVobiWsc9xBZ1SFdNZqUKJzAta1ok/NtcAHTT+i0fC6NE/2Vfu2pDyNBWHqwoFIxAMnl1bOsIceY1ngDpB/YwoiSPDRN4xFnGt26cn3uaXOmkRdo+b3fmShSHIagc/moF78xVNbiJ/DzVH1hxCjOijLsWMyaZ1MmP6gwVE0U1u5TQT+sqfQFCj9KacgblY1mQiq1GJ7+AI9CZyBUc7ldWBVr2YGHU4uQVKb1S9kjCooGjDks0vX39zyRaU35FVQ6MKFBMCkKNg6S53tkBb4tVetAnFxX80AyyDJQ9957RzEkTO3TFtwgK5G1SN+9SZCBGZhWCrSE3pVXX/xpUrjUKv22ggBpc1LzmWcNQfkEA4aU1jyOQ7hSmUs5z0LvCbIqu4GQkvNjTqKzHwgsqz2Ih/TrfOw2rBnIhzmbwONsJKHen+9O3uCQ11iVF69g9JPZm/ATJYwPyLHPgRpUjgbObdweLv3/EjvX4ZF3IDSLguUCUBaNSyFlvrK9CV57AsgbeIPut2tPTJL1g9IsybgIcaU/gWGzZiPvEWOGR13sHML7mtMdCCrTRIeAO21mBXALJ9Avb2gVizi1OAFYmKzHk/evv5Q5ET3EVW5ko0ye3g+3zC9LKmfexh9aoqdRIPUNzAD+MML0KUA5n96milJ8+977yGsyTPSkH3ze93tmz2SQSR15w/lH4cIHdYjAT6tapyeYNxNqJvqrA4Nyew7avYCYrlGtEXHpzI9jYNav/rkRUtNj8spJp2YTo7tSrFhkd9Jx97bByQHMLRlKLsbnIzGR4vjSPqA+ufdVBsJpz3ifPAYwpEJyhrSV66kjPtj2RQs3AWBf1XT8lwuV00kam8NItlE0JBC45GnHf+psaS2KLB30UCxg8IQl4CgMUtrxNv1DU10Dxc8FCfg1IoKjv9+UW2iDo1SSKWYpGpoWDAnaeoSHoPoDIguaOrWJPrhseed2dDHu5w1Ah7jqX8p8mbiRNhUX5TAQvuYSw7kMvRZfS4MLN5vu1wG/D/TQAl4OhjpVGUBIH4FzAn4feINxKrS/TKjmuh6Rsfyv8zJhnssSroK7NnQVuuQdcyPQJoj9qd1VR4vW2T2BjJY19k9xkvSlqXTFJxcenvbydK6Wi5Bum15oQwPv5SIej9GBboiWPJ7OqP9uOMroSWWw91ijXp2Bd7hjpffBtYSM5dxGpeXjljDMazZLju19iXa9nGYCfuzU/lYhsoG1lOfkL5BgB5njvWl+0ofnl+ZUHzP/gqsvG9WSKcLPYGRj6xzzZ/E3CEAMNhwsO4nEH4Y3AC+wJEJoOdYxvWjqrSJapcAjSIX++hNkCVCE+QjigbJaXAv4ipdZCuyQUI9m4HVniA4oTPqzkW1lQ48iiYmhpIA1FsQ2XJHei1deafDhf6SK8wr5iFXWF9mp+kqb5kJGG6qlbsnBevjkljB6qGivQ2RWFaUeixNvEwCNqR3BHFeKUAHPNlXe3ncKhnZPNpTxw529JcWORxt9FPiyGN9NHJblOjgtMXHgW+AjZDDVi71PpqsIaoI/VQCw/yQOujvWji6ybZ/xHSfM/n408rTLfmCryjGZHo+WiUl8vwezGZa+b6US/hIdBxNUySps2VpckIJZDnUyyxEuCgHZSeiokYj/VVYpb2DKp8Q/bgzzwiKHJ+0wB6VZCQY69f+tjG2lJx8duW00G/4=

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 90; cat log_reg.txt
```

## [112] tool

/workspace/exact_regret.py:45: Pandas4Warning: Starting with pandas version 4.0 all arguments of mean will be keyword-only.
  print(R.round(2)); print("mean over truths:", R.mean(0).round(2)); print("max:", R.max(0).round(2))
/workspace/exact_regret.py:45: Pandas4Warning: Starting with pandas version 4.0 all arguments of max will be keyword-only.
  print(R.round(2)); print("mean over truths:", R.mean(0).round(2)); print("max:", R.max(0).round(2))
        A2     B     D     E   Geo   Med
T=A2  0.00  7.39  1.58  1.77  1.74  1.63
T=B   4.57  0.00  1.67  1.50  1.41  1.53
T=D   1.22  2.14  0.00  0.17  0.07  0.05
T=E   1.35  1.88  0.17  0.00  0.06  0.04
mean over truths: A2     1.78
B      2.85
D      0.86
E      0.86
Geo    0.82
Med    0.81
dtype: float64
max: A2     4.57
B      7.39
D      1.67
E      1.77
Geo    1.74
Med    1.63
dtype: float64


## [113] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; setsid nohup python3 mcmc_gen.py '{"out":"dE2.npz","rhos":[0.15,0.25,0.4,0.6,0.85,1.2,1.7,2.5,4,6.5],"nus":[1,1.3,1.7,2.2,3,4,5.5,8,12,20,35,60,120],"eta":25,"base":"lognu","T":80000,"seed":77}' > log_E2.txt 2>&1 < /dev/null & sleep 2; echo launched E2
```

## [114] tool

launched E2


## [115] assistant

**[reasoning]**

> rt1.1.s5pxsTevEHf4XfDOZEHTVWp5+E2woIzeOPz+ouy066Pu5q7jhKCR7fSvFj/zVd487mdwVsDVeKfmshsqgQQjMGLIHZgg/8Vd0CFR9HCntiwYvDHnm3lY/9eT4RuJ0DI/nZl1Od8nGLsyGTB4PT0BX7O9k2q5lJwvI5s3nohZCGh4DgovcvssuclbwyfTzq7zRdZvvOrOKc4VnVdI3B2Orix83DNR8ozIwU67qMwoNTIM0Q6F6s0CGgHtiNioy+ZKstJlQGOjDx1nA7Qkme3xNVl6fGPP1ShWKrUGEJTNQS9FlBt4cWuD0ZimNzRg/kkuN3tgSwGDBQo6HfpSyMnXsZZY0X+Ow/f37ehJ1GApvZVN1NzlX7BFGbMAgdOUZLHe89SFTyBmkq2mGuHi3ld56WqirwJUTVpN5dkP

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; setsid nohup python3 - > log_int.txt 2>&1 <<'EOF' &
exec(open('exact_q.py').read())
import numpy as np, pandas as pd
dd=load('dE.npz')
res={}
for lv in [0.01,0.02,0.025,0.975,0.98,0.99]:
    res[lv]=exact_pop_quantile(dd,0.95,lv)
    print(lv, np.round(res[lv][:5],2), flush=True)
np.savez('E_int_levels.npz', **{str(k):v for k,v in res.items()})
EOF
sleep 45; cat log_int.txt
```

## [116] tool

0.01 [ 35.68  48.17  28.6  -12.6    6.16]
0.02 [39.25 50.68 33.69 -9.74  7.43]
0.025 [40.58 51.57 35.45 -8.72  7.91]
0.975 [188.67 190.19 224.16  99.79  58.32]
0.98 [198.27 199.18 237.44 106.67  61.36]
0.99 [228.46 228.07 280.41 129.08  70.88]


## [117] assistant

**[reasoning]**

> rt1.1.qfR+VpKA0ml+9sUAcFc5TGlAyQpx2kRkEuJrS+TWvs/If9+z3tA3bcDuSk0UJyJsb/sEBMA4uEi0x8vdbciovTM4YqhKUVQhwj3AK+fTt6UhdskVlBDgvRSoayCRJwBsWCDfAN2ERaKouOOkGmA6JMozgQjMt1lkteNf2ZyEukToCcsX8Bone3cIr3Pzc0MIM0CMrxi5yppLkv5J2Egaqsu8Du0dSrHc6YGMoO246wtea4d0NtvHS9QmuxHib19rPYII7rEXLbbrYiRQHQkEo5wscP+3iQInvcB6TPTTy+FaiurNYvtkuUNR0GV+qwoGTZ6i93DjzVpg/IcyAhzKH0JGQ6vfo4SxLgNkEk2xmDiWe6dF7s1oalb/wQkBW/l91D1Jz+FV+RAtCDRElg3hEodGhgAuhPfd3EQwXKVaYDfYuSYWXxQRJ3ZbUx9pcVQX71HJERXvh/pb9UAAkdGg5vIisUD+/E474eukOnc0tvBpDtlpYWOAKdJc

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import numpy as np, pandas as pd
exec(open('coverage.py').read().split("# align")[0])
dd={c:load(f'd{c}.npz') for c in ['A2','B','D','E']}
il=np.load('E_int_levels.npz')
EX=pd.read_csv('ex_E.csv').set_index('block')
sets={'2.5-97.5':(EX['lo'].values,EX['hi'].values),
      '2-98':(il['0.02'],il['0.98']),
      '1-99':(il['0.01'],il['0.99'])}
for name,(lo,hi) in sets.items():
    row=[]
    for T in ['A2','B','D','E']:
        H=Hfun(dd[T],0.95)
        row.append(round((H(hi)-H(lo)).mean(),3))
    print(f"interval {name}: coverage under truths A2,B,D,E = {row}")
EOF
```

## [118] tool

interval 2.5-97.5: coverage under truths A2,B,D,E = [np.float64(0.933), np.float64(0.951), np.float64(0.949), np.float64(0.95)]
interval 2-98: coverage under truths A2,B,D,E = [np.float64(0.945), np.float64(0.962), np.float64(0.96), np.float64(0.96)]
interval 1-99: coverage under truths A2,B,D,E = [np.float64(0.969), np.float64(0.982), np.float64(0.98), np.float64(0.98)]


## [119] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 100; ls -la dE2.npz 2>/dev/null; tail -n 3 log_E2.txt 2>/dev/null
```

## [120] tool

  lm_new=special.logsumexp(ld_new.sum(axis=2)+np.log(pi)[None,:],axis=1)
/workspace/mcmc_gen.py:51: RuntimeWarning: divide by zero encountered in log
  lg=ld.sum(axis=2)+np.log(pi)[None,:]


## [121] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat > final_predict.py <<'EOF'
import numpy as np, pandas as pd
exec(open('exact_q.py').read())
def pool(files):
    ds=[np.load(f) for f in files]
    blocks=ds[0]['blocks']; m=ds[0]['m']; RHO=ds[0]['RHO']; NU=ds[0]['NU']
    assert all(np.array_equal(d['blocks'],blocks) and np.array_equal(d['m'],m) and np.array_equal(d['RHO'],RHO) and np.array_equal(d['NU'],NU) for d in ds)
    cat=lambda key: np.concatenate([d[key] for d in ds],axis=0)
    return dict(mu=cat('mu'),ls=cat('ls'),g=cat('g'),RHO=RHO,NU=NU,m=m,blocks=blocks)
dd=pool(['dE.npz','dE2.npz'])
o=pd.DataFrame({'block':dd['blocks']})
o['q90']=exact_pop_quantile(dd,0.90,0.90)
o['q95']=exact_pop_quantile(dd,0.95,0.95)
o['q99']=exact_pop_quantile(dd,0.99,0.99)
o['lo']=exact_pop_quantile(dd,0.95,0.02)
o['hi']=exact_pop_quantile(dd,0.95,0.98)
o.to_csv('predictions.csv',index=False)
print(o.describe().round(3))
print(o.head(10).round(3).to_string(index=False))
EOF
echo written
```

## [122] tool

written


## [123] assistant

**[reasoning]**

> rt1.1.T+fxGJP86bgb2s5Y41GEAXI6BA0oXsrcQtwPkE6UUFSmByJGFXFyljtAnQ3rc1gZsCZGMrWvtsHnq/9dePWF3hQjDut25YFK/16EFmDoyUXTsqHrqDpxPX6DWG4391plfzp8SO7xPpctVnDH7rOCGUFIUrjvqBBizXDS7vr2hLLoKVJj/qaSIcNdY/n7mznd82231qVbf87+7KgL2WCqFtpnvsmoS94haCgpHpkTwqT2rW5MMXiPPiClYCNRYWm1dhPGTdCCh/PvNzcWD07pmbC7oeHarffkXnOT8JNsxpVJTQ1/C4W0KpotbPQog+poiG31S0VxddHxVF6xmR8Nv2rBeGPKwI7iJO3hUR8SF+ebR1tdWNZkIjAA5MEO5oBJnQrbfeVkG4SSRbid9Ouo6sRzCj+Z8HKF3DGHe/sXY3LqMvnf29D0KxjrqsCwV5/jCg6gOjWV2mdwP/AhSDL6iLY6Nsn7b/2rjvcLKDDsQCezB3TH9N6ikQ4F4n0kEpPc1bGhaD27le96QbP2zSjtkuHZR1RnY9Dqch71tml0tKZ+y9h+bC6iCkh+Req8Ru9csxTLa1+kNPGoDE4jAKPbgunURdfZHxXWtCpEfe9VjjGpRbEYORWhO5VhqEZWHqla7yyBa+i/ZoHvN6b4kPyHYKvvgqxyiKU34zUYNlmNEcD96CPaLXISFFEWqKJK2OeTLrV4ld/94aKwZsvolHJNLcCapyFEtDocESYYjkLayzc0ZPAnLgr/lmMl+EUcjGuFY1c+aBUrTvUsQQJ9MYE9uDFgvdjxg0uTumpGK9i+yOtLaOuIeD8s0AHS0hMsX4DyxLtgIZbVrxv0q04M2NidocTEfZs91u0NJlsMTf9R80waRD/BQvQY0OE3jeLg9RjhXLmlxv8BDtqfHSIledyroSriCD6PMhdORtu5ZlxhFaDC67EeoAy+qjiezfxt2WC9X2SdX6sB1ZQd4tLrzlNNFo0BmJgXm5Ntz0yTSL+aULmkcbe9VcRcDHzlTrFiMX4tFnNPkwYTDp5nYkXr+yMfX1y/7Qaew2IITNk2pChJgP0L8GCWowRkDIaym+Z5PhIwXN2/eRYg6e9JIFNv7THnHIEHxF+QIwWPYBUUcNyanJNGzDT9ev0RigczzSLKGUYDDpIayWors+40yYD4XYwFZwpBkuganPzS+DyCMYM1Sg8mnEirzbA19c7dBuK9UvYqyj7eKjkwZYjj2Zz4ylDFclKbvgkA1VacTK/2mLprauMnBv4c2FloU6OPCOaWqkV2hlBfCc9Q5xttUQ1yARnJ2M2dl7dL4+Z6mWncnpUoa0VCa9lN+gCtlGZO2AMlZiSM6BteKnnL8L34ZZA9HE3gKPHJo1I5Ro9gzjvpPMo4W++JXXCOig8CvXWR5SpK2Qw8UijtHG3DlPyHpPiev3D+PQp+dHPYdXF+fN8SHrrkMGhYbVURxPme4ic35w6q2zEShz4KSwRyC0dUq9lSCWz++IG7vaDUAGvRS3Bn91nZbYrwNrfd7r/D8ioVyDWpYn1KF7Vk6AqdTTJxav+zVCzyN0u8P4JG+zUeOJfVlgMFzGTnWgQLRZFRUL9hDtrwMMNQC9M+C4AfGuQVMKcCI0geT6w8eBSerfCewyWDTFxwdCf+BN6q/KhCFFDgFvSmFFPXauoBF54TdLj8syu6LJeSL+EsthlnSlKxOtsWhpobeFQZEFjOZVK3W62Cp0lPkT7UEbxoNyrW1Vxh2dJ9bRg/CDM7UByxuY0ahj/Nu1UtZoIVEnTG2Pr1R5F6N3zVgjgsNR+wCySO3NI2yYG5g0AK6DrNmWj4cwRicBtx1sdYcddGyv9iBAkYzaul6G9YZwPXPPv/tSlR+m9fMEppwz93x5ADQIGZnDbNno4UIqvEGf0h03lEpcRxNS8jWsLcmAUABmfmxT7ys3I+1ruSKIpozARrlIePYb2Q+cAQrd/NW6E2Q/j7SmVsaXh55aM8wWs6/oxFQz8bHwigGIHvNhK1ffU5W9UUZxbHt61YK9mIAMSIIPCHE9VURxUiDraEfsvpEKO2yRUzn5FKeO3QKjLxvpu+F7t9Lt5NF+Mb09oSFphCzZckhCzeXbQy1CTW4WOHSR1cdY9h1uy0BJOQGpjjC9K9/hPvfBxWskeLv6ai5SDWw8kPEoK9KOEntkXoBLqYS6x4nz44pxVU4bz4zLC5/JzcyVeFznKx3NtDZQUWAM1DR6H6AQBpR4L+ouMR53gtiqzp4bdGY7iR7GXWWCF0y0tj43H25kJ0iUHLxlxGwAhd7xszjuFwypC5j7pur/VlKDkFslbi1SbH3RzF8PUFHFrQB7lgtFjelufTEjp5Q3Pt4JHU1epGL4DtvA15qt3K18tAJ5EdT29WGlgtlpwc2K1VoBKS/xT12+U57LoV8w6nRtDJ0AYg17rRkKLzSRDck93dWJYF8bTleELtT2BdekKdWPDK40RhYf/ZiREPXbyq68t4vWth6JLx9NRGWaM7XY116fslsPLnFAzaknsfrw6yhED/401W+mp7p+4u1IYSWVbMCeBgMTdlQcDsbFc+n+rXqr1Zh/kE0K47XJf0CQ5dvI5W/2AxgIV5P8le/gnnAu86N4/2IRJcds2o9r9jqfhXBXTzcYeyZ7o9w547WT80ku07AsYkJxrTq4Cnyj8vSL5TsClaN/C6gj77PL3DooCkG8pmMih4ykAWlI65zizggWvmg1fmGqgAYhx9eP101Y/il5J2cVqJyYR7zyszWseqBCO+DTin4e5PXnXr70+rFNlVrhqEBxDxCe830152FZY7k27uyJYqPGO82JDNviSgChF3rRw+Ij4fjHWoQoQsYVLncNWTYmrqYXY6Y89G1CeZF20htuSOPASOCKyQydXd9PYpGNoCMkNJTwOQM4Q/9DvczQ59l3UzMwr8gLDp4YBjpq3cC841p2pgKweVAk3Vn62ufDpT3Ae1fHWs9Gp/P08CAAlx2I4c7+xYTsj2KNuX8KFAWelO7WxxsvZdPYtLYbMHzkSzEX4VPFjKFVuJ22oJsJTu4igZOTScUSpOuyR+Sm37eu54jeyslX6os1NMMB6B3IouMYm1BnHEnvjiJZ7JPX3cMoazx+1LP2bLLcJZHhLvcKbYhUoJ01FefL8r9UOaEsN6xrMeKqMYBjE6dAVEvPM+yQKoJ6YNKiFvX52hZ8YmGgN2/HI6FfC3yRHhqKSr7sxUOeLsD/6H0VWwyN890GyMDVo5Yx7rGVejtEZofEduiJscqyfZ3z8gK29pnaUUAvyI37Ysv9DXNP1jMJJLBno97QfaWwZQfgAw9NE/MrZfsiT/CgT8YBMWpP2zvKv+N9+LomJXuBb3bDRpqjX+XcLi+vGIQXnuPttCWBOuoCD1slGjDhq2KJQvLcrTI9tH1Sctrvx3T/eqcsIa9k1R2vKMpd+OMPjaURf5Da8vfo4ivwhHF9vq/BXAVT9UTku+LWaoaXCptg0z+ahwUy0Ri+fDYnT4ONz0kF/BEsWxDr4hUPTPuuTcVOlg6AISYlOJ7+7JwRRvmwKVql4eIPPPaa1nUA87C2JnVdgE7huOfP2/iryj7FVbeYUCDFjwo8eD9SyBH/uNbmMuufGAEjux45E/eQKHRV9+ZAFyTUKsjnRhS2MXOc+72tCUXnPrLGy7RYht2jSTk7O3uB9unLBMM3FoSdcEri+tN3YPSOlDahWP+6WQRIVXutTrGnkszqej0Ia2LhbV03yYwSUUPUfgCqf6n1Q89wk8YeKrPNCHAaEcQ2dHFhefB2/Stsq282s/waoguFoN+X4NNiBLOWUlyMl1EUEn2ihVDBu/vfkn3UbZPPxv8+SP76Ckt3qpVXBbkPYFx1fGWfGEUJLP8wEklY9qumNa0Vqwpyplus5KuhOA3ARmbfyniA6F5HdrMnr1BtWMAGi3yEm1PdwZ78uQFidHTsNO6TORYKzlURyXltEtNMRfYe6FD+inZbF0r0DkEVrRqjkunAIFAi2wDfgW8hFQ+X7bosnhIuPQku8mgYjJ11GXrc8OSHzXvVFnsv3TRasb9Yirc1SQ69Gl6knlEc6p0EiJPYnaFRuyag2MOPgnS1OC+J70M/wPJ+eIiFgXzdpEe+hLVGKnfYHkI4TlZrRa4WkrZeIdQQ2l/M7NzU2OB6tRZ9OQkhTg6HK5Ro3m8pcgBqHRbUoUPYJYnAJhfIHpA/1Zh5QgnCne5aEWp0U7BP3KgErc/67/lJh7qUXLrYj4tGtO9b3/2aymcuK4Py3s6jD/AEkNeHJO+P9uujESW1ZNdgICh2AD7KCul2ZUawX5sWmmC/EVLPHDYCWzq3D1HsIJgHCC8MtUwlw3iB/NOWg5oxoqZ9q0izkniJ9gES//voqK0fP23aVnI1TWP1WBb+UWyu4gXM219Q3FFha8TJ7Pn85OWRRtUxzHSrMnq6LoLcPg4RWpRdBPx4s/whBlmbDFZpfhyaBBEtAfaDlsCzs8shuwLFBLJP+v5hnP8SyNe0ruAmLlAKOIIczO+RF7FVSQA2ImscFhg9lFeqBL7nSAEfIW4GzVZm3yuNY2JLFf8XW16FjLFq/GxFm50YotVCsut+56pUE0upRpkz5iZ8y4erp+pAnpw7uMTEyfJ6gCgpKw7wpHdrBTWbuYE0UPS2X/Xyo7yly8HbOCUgPEeUkFNRnZnKkjJYwHQQLytkhEPuD5KJI4FqV+VPhX8pIxglqao156HDgVX6RKBY0sYrJNdjkTxep8KU6ol2qI1cEnsxk25rO80HBe8g+xZfiFplG+/P9CpmQW68S3QcoJEBzihP+Xd2L/Kek6WA0rAgA0d9tPD0qxeC9JOOcJU/xaj+RLGCR0T5ft2q2mkqSU5+J/foChiJoSijBLExvVtnZ8enObL+TkkcMqvlDWBhDiYK2SoNWIdel+ulMk4oda5SrxT3ZMLPZx5S9GAOe1jbSw89Ag98Gay8rzwGik7eocQVD1aSRgdpdF+b4VlI9iVmjndsYhCQZrWTwGrbQ9rAmNMNLl9jGM6QIrxySxCoSBfGSqz3ujNUIAEAmlfGV2PafHSPsKMGn1BBzjdvvnB7ajyYPJTr4RnCtsBUXPPCETGTC5Tf6ZXBrkYqJhU/SDEkq9kKRaLZK+0zt9FUaVmLjAg5i75FciHXEgLNwq2TGO1rr085d+b+yweDVN+a7vxpPQ3EalboRpxyIuTpMvcpepOrD10BbuFI0C3gO3p8HJma5YICGwwfkdjlTeYzi3fpe0J1KwjT2WKJfXe5Z4CiiP+2BlfRi2tjfh9jJH50Lpf612mKoz1WD7pBxfKWelGvqwmXDzPpgCECIVQTX9N/vUu7KjlKo8bmiodunTwuef4yqMhQmTBIkFWo6XPQ64VBjmA8ymLu+N0GZA8LyRKY9bGWBpqNP0JMurhxxBKAqNtDblqf2efnvZqL3GHyD3gEhn6cQHAgIc+TIwdqwau7NFWpZ49Lawu6aNmfjtxyyjl+Ap51WYneYEOQ2EKfq4/OpQP+2Cun+bm4sivw8CDLkXJgW7AXdSzjJm+bnXqE1cBA+ogj1TS6U+nkUwpl7C4FZITbu3/aKnmd3QeHLDg9Umz4E6RnCRMghodfopF9Ybx1UKaFcV5X4=

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 110; ls -la dE2.npz 2>/dev/null; tail -n 2 log_E2.txt 2>/dev/null
```

## [124] tool

/workspace/mcmc_gen.py:51: RuntimeWarning: divide by zero encountered in log
  lg=ld.sum(axis=2)+np.log(pi)[None,:]


## [125] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 115; ls -la dE2.npz 2>/dev/null; tail -n 2 log_E2.txt 2>/dev/null
```

## [126] tool

/workspace/mcmc_gen.py:51: RuntimeWarning: divide by zero encountered in log
  lg=ld.sum(axis=2)+np.log(pi)[None,:]


## [127] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 115; ls -la dE2.npz 2>/dev/null; cat /proc/loadavg
```

## [128] tool

1.16 1.03 0.95 2/368 1056


## [129] assistant

**[reasoning]**

> rt1.1.JOLUUigjhpDp86/siEXg+HsiL9JkA07KBcQhJLb068TO5yJ71rS0gOkOOc9GyWEnMz2WUbGYfzKMwIPI2CS5PT5eWXhvyDHJ96BEZqxA3YS9yXhuDsvupCKrg1qlxM2DIH5+JkJWbjww4vbtGRJgv0S7NKeEC4yQ3fuZjS1+v5SpRj/ExDacgR/qyAVuMuxwEJYATgiQCW9oz39hFgA1hecIyRqG1orQH/VKL9pcfqDQCMh8U98thsPXxnblAHT8918TN4ewGIzKCVsiBSYEHCLsCVQ0fkbU8nIamJtcVSBkpmOesngwlEmz96PUhdFxqOyngBuENKMAaxUmufOzSgd8aQ0aFXDDcHHMF6v8ocSrheWJHi+TURRRG4tZQcpsyT6cVPQOM6bbFlVcj0ji4+g1JjA8sFWEuT/vwAm6MlW+DjGBexEza7QQpr5wp913450l3NR2bl14O3e0gAx9lwsSGhsljIQ+78vjAzUkBzs9JOFvQJTh441RMHYQ48YgOUnTid0Ymbd3nZWRMFowrDH4HYCWxIFUfppVb57az7mPYVLqHEkjsbWr/j5BpFdEcBoGP1/78tc5fsErsQZod0cB5VoXHdAFHhjqwaaiuZjT0Nv7wMTWFeGA4/aDjy6WAK2KXj+MeKu2vBeiC9RXH2RsBc8jqFaoSapU/9JnAjNnJE0KxC//OZZ2vTsaiha5bpLTAcuOJAQKhrGLLc9Y24SjcIhO+xdbEek9OJyVyGAwSoMSaHPXXRjCPICAFZMZMGk7Xptm0DPyapIeK4JhzkJfwVtUVluLoNfusVC5WL6WgzJD1+H4HPgOJ++RZMSPjS1W4Rh5qaEa4vi1yx0tWY1vwBGaQohjtQa8DS95XDC1IJpKkpHLJguIIKovVV4JYgx8tpmwC7YmUP3O/BogkkBcEd3wX3FqB22Joz4JEwQyuRjObG8cQE00V8OtY+S6V28UTLW/G1dQxrXV+fGoNb57H18ov5pndodzC5vOB0KFNS8NRtO7rkK9Hzk0Is+hKfos3g7X2nGMlNpjG0ylCKHf/+KF9K2OFVUFBlDyLHBVYM0v7IH5u8igEuPojdB8immj9ksxEu9THBmOz7CRTvuCqWAg6taQ2gR6FtWQHohYQC5lCmN4CEnVIytsL6t+s/D19/n9NO6A5Zhr9B9E0eiXGkJLMtYX8fPYUdAKiWFZ6y6uC7p1sYDPdJFKlQZWMbsOVDW25llrA5balAi7x7RotDMR0NOz

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 115; ls -la dE2.npz 2>/dev/null; cat /proc/loadavg
```

## [130] tool

1.02 1.02 0.96 2/366 1067


## [131] assistant

**[reasoning]**

> rt1.1.T8R3k7pV/jmN/nUHyAwtEXmGjlQK8VAOO1x1lwQKKhLSSTtBRlE4D7ePxKcCf5Rosyg1rclXWywhVtV/rQKdTfjd0brXr/nk+4EeJQqOmN2sGhb4b/iD+9bdMrG686QirU67y4qn732p12eHCEO8f8szufQoRVN9XcCUVwnFdWRzC5Xj+kXfq8asnSia+4EkuvlN/wGQ9WzeTcJYE2he7ReDd2EWzdDXpE136Ei2CYx3yoMSJi7J8oWr/QEZbHrLJoXPfdycpDN1f0BLW0xS7dVi5X9wUUU2229ElI2R8enTOUmXr73QjFeBFEKexcyCpaSr/btscGIJXUyRxJPt0haHJD366M6rDgJpQFU+O0IY2RVNgCPJYFDFJPbD1CbrmqJPPrJLiuXnlP1fzLqmXzaHFggSevJvtfoeG+CzjBLHpoYesAL3vR7rooyTLS1xCcfDTiapYS6HwQmSpWZ3GE93gv1L/8h+myop/nrw59vggohdKnyfM9otZ1SdZeWRXHXErpO4jwPsd0bQJ8t1EtczDVDFrSAk8zxKoPyK3RiCHj5l7mzDndc48VGjHuOGsTP4iqDakRUZaGwfnw86LtXPLENZLp6tCiDofPwmjnuiq70QseVQOM2OXxS7DzpUoc9YU49FfKcI7tDV7XrhaJ0gKRHahvVj4isCj36umLUw08lG

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 115; ls -la dE2.npz 2>/dev/null; cat /proc/loadavg
```

## [132] tool

1.05 1.06 0.99 2/367 1077


## [133] assistant

**[reasoning]**

> rt1.1.00d/GokqElbMBVr9Z/GPrTJAYU0ZapFBT9Xk0GYd5OTkbX/eq66iK//bAoV3IIxvjvn27C5uQ275ryKBEa2/2Qg6/5G29IXvRTQ6qzIQpH2oezrNXgYs0t4BL6fx5jYn7tICA83al0OqVvzBbt4zsaxOonOD2y3ZVjAJzolnKxugwzcy0jv8KC3SsJm29nb5GIqK+Jfq9jsTQ1+ThUqyljbjfeUQ7KjnWQsxtYZR8bqkHR5m5mybEY4P4hR+AKwz9KWI0bOHcfDIsec0c57jUrrMfDLLoZYwngPH5UVucMtubQEo0L7HB3xTp4rM/1x6CKz8dcvVmnUQtfEB41zTk1ZgBzne2i8+rXbUh/eAuzoNnO+tYrCsBGqz0J5i2vaaWLvj8daohhJ77ji91/a82ToD0idepuZKmPnaUXB6WZRPS5qVX+uo/8qsghfmrMkuy5hLeNe6qcS9wwI3UllrAH60YfrquoBrzTKRBWnDNiG8ac9e

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; ls -la log_E2.txt; date
```

## [134] tool

-rw-r--r-- 1 root root 416 Dec 15 20:15 log_E2.txt
Tue Dec 15 20:29:34 UTC 2026


## [135] assistant

**[reasoning]**

> rt1.1.JfVkycC3Bt1JQ0K4OWOmyD84QVoSNTHzBeyi01ycbzy+qdYtbV6yXynoMYn3r1znbSbe1OwQlztuJ7SGhbkshdtwDzSpj/H554NwI74pOHz7ZnkoKdQiSdXFgqaJGIesxQNB6QdV4lKfCTLuugnr+lwZcPxOP6IP2aftM1gkIC4Si6i66ND8XZGZS6TUFdPHq8K2trin0kK1Xg+OLn4A6W0jrk+bOrrDnK9T+QHZf0fnM+sVsGuhxWWFruxsOcMmZ99/UY5LvoNK1tT826S0w9LUleXzd7h2FvkIOlzmi5NE7nif0rcGMZMZycA=

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 115; ls -la dE2.npz 2>/dev/null; cat /proc/loadavg
```

## [136] tool

-rw-r--r-- 1 root root 9606636 Dec 15 20:29 dE2.npz
0.16 0.72 0.88 1/362 1098


## [137] assistant

**[reasoning]**

> rt1.1.ARAmcvH/kvjtwCIbYayGuzoX5/iBCbCP55yCmwp4dB4GI5b/XkyGbloHlaC+6wuHpOzgmhweOMydDiR7LuPgY5w3IQEbKrcy1wK1Rc/Uof2l+AeMEfg/cEY8Gccfm7jfmZEBrs7bRkDov9jApXjRQZmUmRQrSUY2lRnbteXSp42GjuY7ywxHXDNGezSvmZBozrNj+eHBTqXtmNM/HEnB8W7xfOBngF1giIfhxr/7YUmWL5b5P3OcJdUb1EYFB7YUY4cE/FPB78YQit5VezglcbIXKsnEc+tqmnjmXfN1vNZFrVU0uvarPiy2k/LHeejD/M3Vz0RzHRkefHtfrj6G+vC85sJa8+pCSq68jAnBiqmuEZrWuGbHkoSSJMwn7TP6ANvEPbQbSFuCBWmvd7Dox3Ljo7Rzs/UOOz2OMHrJRxflC5VEBuzWunY8tw+pRD1SzQK/sJqs4W7CsE9/3Yr1KjofGEDsg4qVdz2MfEiDFZb6xknDZ4BhpHC2uKba26yqG0MBHq2roahY2unolw+0rvr5JG4e5XGZGT+3BrXxkBZJssZHJH4vdsp8hD8vDcbOv8728bSoASZHnvmSBUZuwng8er1ubz/SX/IdYpcHr70/mWwwySZ+5hpnnW46lNsjNMk8LfUv3fVD62I+X7KFMFEmt/zaqDnO5NXnM5KboS4Kxz3NLrEVgz5/Yz4JuCsGvPmRNicWjcxE8W/YFBbyxSqWt+G+74TvnX0+UT0XxfmDShWiESR/GgPa771oKNXVeFX9XNKj4FvBVhmTXJbGS4IyhaLrNHgiM+EgYsVyhN1rGGV0U8Lzo+HKULd/Uq/ZQy/DIQZ6jC7Vi7CKDHmminwVL8ZjaSeQ9nZ7i2e/xp+Q8dANh+uZFPgRHXgfkH+W5kJSJyinCO1kmN2HInK9nJ9Hb96vFlUyj8EaCbJVaU7UdJXQvPRNb9k3wBvLJai1vWEhnJ3GAEM3YcYfpnbS5q91GHrULdsjAlpBJBnD4gVDDCEGw40WSPbmm9MySNSMz2rkuaSORMB1gRwjPNz5aawqf/EA0KdZ9IUyn0LWbiI=

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import numpy as np
d=np.load('dE2.npz'); DM,DL=d['mu'],d['ls']
h=DM.shape[0]//2
print("E2 draws:",DM.shape)
print("max |half diff|/sd mu:", np.max(np.abs(DM[:h].mean(0)-DM[h:].mean(0))/(DM.std(0)+1e-12)).round(2),
      " logsigma:", np.max(np.abs(DL[:h].mean(0)-DL[h:].mean(0))/(DL.std(0)+1e-12)).round(2))
d=np.load('dE.npz'); DM,DL=d['mu'],d['ls']; h=DM.shape[0]//2
print("E max |half diff|/sd mu:", np.max(np.abs(DM[:h].mean(0)-DM[h:].mean(0))/(DM.std(0)+1e-12)).round(2),
      " logsigma:", np.max(np.abs(DL[:h].mean(0)-DL[h:].mean(0))/(DL.std(0)+1e-12)).round(2))
EOF
setsid nohup python3 final_predict.py > log_final.txt 2>&1 < /dev/null & sleep 2; echo launched final
```

## [138] tool

E2 draws: (4000, 100)
max |half diff|/sd mu: 0.09  logsigma: 0.09
E max |half diff|/sd mu: 0.14  logsigma: 0.18
launched final


## [139] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; sleep 115; cat log_final.txt 2>/dev/null | tail -20; ls -la predictions.csv
```

## [140] tool

         block       q90       q95        q99       lo        hi
count  100.000   100.000   100.000    100.000  100.000   100.000
mean    50.500    95.366   154.120    699.628   40.298   190.559
std     29.011   181.030   290.944   1293.123   81.719   358.853
min      1.000     0.397     0.669      4.009   -9.908     0.841
25%     25.750     7.956    13.353     72.350    2.822    16.543
50%     50.500    43.797    69.607    308.495   15.714    85.751
75%     75.250   100.738   167.891    786.285   41.601   214.322
max    100.000  1539.561  2454.647  10844.627  712.744  3020.005
 block     q90     q95     q99     lo      hi
     1 100.292 166.435 661.427 39.083 208.430
     2  97.675 159.157 939.313 51.419 195.263
     3 107.584 177.407 827.957 32.973 223.046
     4  33.050  78.107 439.774 -9.908 107.553
     5  27.252  47.592 232.706  7.728  60.306
     6  50.076  69.119 243.224 31.278  80.925
     7   5.465   8.996  42.466  1.954  11.190
     8   8.941  13.425  51.392  4.640  15.929
     9  19.724  30.885 143.308  9.691  37.548
    10  14.972  23.462 100.355  7.030  28.733
-rw-r--r-- 1 root root 9503 Dec 15 20:32 predictions.csv


## [141] assistant

**[reasoning]**

> rt1.1.pGgYhydEF8wf7G2xdM+z/zXnS7aMSR38Ivkn8duz8hW+6vLymiSdrPsbCXo9vaVzYdb8vPS3vq+qtVp/cpzyvNqBdE7mI18Q5MGRb0JO8Ik6EZ0q25jwXZUNaM+qyWXCFh5bvW1NOzOE1Cv+YbWCCKCrZzdzS0VeTRqxqLqM8iMW6bnnwfSpOTmZybQhKbracjOBvVB/9M/9t3bjkx8U2yiJyNxA5H2jBMweQfr4MXL53podzudgsCdCQ4hqO0hylFcXH2H78uprQvzdVKUQCMFquB0omtmrIaCKGs+l

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import pandas as pd, numpy as np
p=pd.read_csv('predictions.csv')
print("shape",p.shape, "columns",list(p.columns))
print("blocks ok:", sorted(p.block.tolist())==list(range(1,101)))
print("NaN:", p.isna().sum().sum())
print("order q90<=q95<=q99:", ((p.q90<=p.q95)&(p.q95<=p.q99)).all())
print("lo<=q95<=hi:", ((p.lo<=p.q95)&(p.q95<=p.hi)).all())
print(p.tail(3).to_string(index=False))
EOF
head -2 predictions.csv; wc -l predictions.csv
```

## [142] tool

shape (100, 6) columns ['block', 'q90', 'q95', 'q99', 'lo', 'hi']
blocks ok: True
NaN: 0
order q90<=q95<=q99: True
lo<=q95<=hi: True
 block        q90        q95         q99        lo         hi
    98  45.213287  65.913698  264.319127 24.174202  80.730671
    99 102.078616 190.698412 1245.127380 21.739045 244.376824
   100  33.075894  57.729295  292.026988  9.591212  71.612519
block,q90,q95,q99,lo,hi
1,100.29171231627203,166.43486633664065,661.4268939217268,39.08251016632428,208.42982085941037
101 predictions.csv


## [143] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; python3 - <<'EOF'
import pandas as pd, numpy as np
P=pd.read_csv('predictions.csv').set_index('block')
E=pd.read_csv('ex_E.csv').set_index('block')
for q in ['q90','q95','q99','lo','hi']:
    r=(P[q]/E[q]).replace([np.inf,-np.inf],np.nan).dropna()
    print(q, "pooled/E ratio: median %.3f  min %.3f  max %.3f"%(r.median(),r.min(),r.max()))
EOF
```

## [144] tool

q90 pooled/E ratio: median 1.003  min 0.968  max 1.043
q95 pooled/E ratio: median 1.002  min 0.956  max 1.051
q99 pooled/E ratio: median 0.998  min 0.854  max 1.149
lo pooled/E ratio: median 0.967  min 0.848  max 1.136
hi pooled/E ratio: median 1.055  min 0.976  max 1.138


## [145] assistant

**[reasoning]**

> rt1.1.mmbgLv9iEjb0yUztWggs8yUz1/CFKLFOTVpUCsu6DhGao1uhxgU3wf2yywwg5ZjqbzbvhSDvKr501PDqGHDmGjWal6hjFCuKQ/8zPtZs9m/fnnHzZhVfMrtoFHauuo/HkDQ1fKv4LpQ1InuUr69/mgt2xX0T+XOL7Yp3njIOjbwkUM1oWaeNP6ugIxLCFMvrAczvzpGY3k3rIrdZqEYrwYAB6YaveljMWxrZxCDRWRKg88+ZAjgmdM7jiA2zxuDKQmYelzko0RAZTzEp3zSfoTjcI8R3T0PTGCBBlA0tnzmFOErZpcVKiQI/ozJHaa0qOekQ12SO/7nkLnE0R8r3tILAPq6AG1eYLExZgEvByBHB+zRKk7v+NRCbmVvXnKE5tr70kla+y0Z/KY5+0+seLI0IoXGqJ800n38rbLND5R8sTrBHs/j6E0UtZsJbAukrsxBBTcK/NTgAlqQSk5xSh3RT6BGiFNcwH4sVr+MCycWNuugkgHSn8PMuv1w1F0G5isN9o5l4H2rnz0sJWEsjQXehBG73n4SzaVNDUvZr7jMiXHlyDFiMPPlRTtKflxpHK9KLJ4tELJ9c/YpV5NVKI8Nt1lsMOIH9Ga2YXSFfkrDtuTTYhtaWolqAMaJMnXDC4ce+HUaLlHf2kGnio2pH+v3hk1eNLCJxleyQx3RZO/4ekopSOBDCfjiAkjYN7rHNAupYp5nRtdh/2Is5kmxVbSGc8HWhVSkRuX2MIPp4eOuNiWvyJ6UMzX7H+2iISTNa00Ge7m9T6QDO0cBJJtTo6PfZoybVek+xBxXdTEU/UwolfIXRMfRO/Ke5v5hm8HRT1wqn3shCifjW6iUoQic6zjGi1J/f7TFq/PI1O7ubvx/LMJEcr02CYxO6schCDgdwih/tUURFQEEcj8mnOhd6AWLuHxYk6dmGxHPDDcS6r+skjSVy8mHs23MWy2a2Xd0RI91+Qz1FArj2uozpKonRN2I/D7Dhw53Z/ergv7OczeKF05tKoWYl/Q==

**tool call: bash**

```
cd /workspace 2>/dev/null || cd .; cat predictions.csv
```

## [146] tool

block,q90,q95,q99,lo,hi
1,100.29171231627203,166.43486633664065,661.4268939217268,39.08251016632428,208.42982085941037
2,97.67503282391112,159.15743338078533,939.3127945496102,51.4194363605957,195.2625260144306
3,107.58403397355725,177.40664090666155,827.9565236657718,32.97275272101443,223.0460752095713
4,33.05048573492834,78.10689146990777,439.77415955888443,-9.908234707311706,107.55282354483083
5,27.251529379640235,47.59195142287996,232.7057198575101,7.727871567699099,60.30582604376853
6,50.076082803794165,69.11925301553754,243.22387727133025,31.27791100158692,80.92473105237652
7,5.465458425086571,8.9959183397306,42.46630012107866,1.9536583155959932,11.19033066021516
8,8.940527364386577,13.425023296069195,51.392482908858604,4.640457765544312,15.928683837550176
9,19.723936829633335,30.885324993149315,143.3084396221939,9.690523686976043,37.547647516734415
10,14.972326671134105,23.462252221587413,100.35450770491933,7.030360047829317,28.73258252900746
11,5.477338047542591,7.738997197893316,32.57721653656622,3.3003940553000266,9.252102191766447
12,4.2270569522549035,8.114993192844093,56.920626862909884,1.4651609030680033,10.400956970334683
13,311.43269709630556,482.9726455947451,2095.00578031616,142.9455954745133,580.9060494157334
14,113.94247237654577,199.5438291652422,1223.3441635404922,37.62321369121235,249.75969093824358
15,49.47482953409515,81.2290372666495,354.1684908203591,18.608523781020754,99.76155377366217
16,2.853843510246727,4.552119162955982,21.89832778152922,1.278176071566947,5.637197972590053
17,93.59772543359242,160.43263282999735,796.2314697109832,32.36739688697003,201.70730019478012
18,67.669344059308,114.23149557768453,660.2916861590588,25.04417836169864,146.40834073233492
19,379.50625926581193,598.4848450233244,1989.4035917130582,177.10276357697467,728.7897177598584
20,9.442957314169227,15.973011392484246,85.65322375801126,3.679613798016071,20.099666147922218
21,68.3438860247875,106.53209031024478,456.9344257480856,34.4271462048286,130.5816006570953
22,80.80553543626698,107.29013090194903,376.19302008502893,54.64961427056856,125.41650909255009
23,1.6912383234113724,2.290198443038091,7.977637418405012,1.1153203627500812,2.651454963284529
24,187.7332036296281,290.98725128688386,1187.4604396626987,82.95014325522678,348.33543995142816
25,78.72500781771808,122.82440313708008,412.0846612059546,34.26266249721735,152.37665799929982
26,2.167715602889584,3.288276181552554,17.820247554437568,1.0647812896556792,4.037934286313684
27,386.8937394658802,646.6285654005051,2389.0769678932966,129.54658433675104,804.699786786564
28,123.4533097224525,226.82158443308367,1783.4663121531516,22.159092206509058,284.63111089551273
29,61.50946724078139,102.11679703473138,617.9938420587674,27.483078569239794,130.79331336790904
30,2.571238739100559,3.79529935408499,12.17496901773276,1.3941603326039829,4.554909599314948
31,34.107438562022736,50.23057472561973,178.31594048772325,18.58551829395046,60.466095658203145
32,11.935997433646687,17.821232126707514,69.74178193218043,6.128977540732541,21.599871352451267
33,50.26241241253983,77.95312989807556,298.95460466007023,22.970608579373366,96.53906303241175
34,73.36972630801144,116.80412057911015,475.5983708652011,30.013110167824724,146.35052687130275
35,3.373168613872421,5.520456898141861,22.029068820433,1.0741287709525573,6.9227005557574515
36,4.919570258459659,8.074596176268436,32.12282490166012,1.86734799794728,10.082767161139053
37,117.88030428715079,147.0406312972309,427.6511360224903,89.58093809010393,164.83882507648576
38,10.865065755246045,21.204195579816634,198.46955152882245,4.233107026152069,27.07343239362548
39,60.29053646091944,106.81030571855435,605.0529657172602,20.497112348713742,144.20917970900416
40,1.2181352400523315,1.5628300202619023,4.7613292667349,0.8966502392886075,1.781697288275312
41,122.34095536761697,186.09279946408026,769.537123579076,63.15432561082626,227.3409889951505
42,174.6074770283338,247.27576907803626,832.5980374592496,104.65326071262241,292.4271606546008
43,111.56700672495398,199.53570770794397,885.8767847090367,31.016785052113406,249.14279335151804
44,4.229334640466681,6.1224493631605315,24.100432990435486,2.548184943720498,7.167505473041679
45,254.66327336657628,464.03826728233065,2439.326905979995,63.260896029131004,591.387590696434
46,0.39711362151937457,0.6694429408570766,4.050538137744733,0.14827300512388875,0.8414600555678279
47,6.624436321071819,13.05249518913541,97.8705333886652,2.6239751175467734,16.583705636682485
48,16.600233614026543,26.62454837407936,104.90638819795909,6.195129607838325,33.05502215332021
49,13.572689562870446,23.624728788742622,138.5865278355645,4.009445453362467,30.13306893135642
50,88.50462244625601,137.0592951963401,552.2078592269436,41.277050832765454,164.39020246367926
51,13.839968616748497,23.842570320177174,98.92084133280395,4.964035260798937,30.027183330784197
52,10.640552367458099,15.946056923609511,73.21957705753337,5.254095312360617,19.441346750692105
53,5.313152850767821,8.057291599616946,35.253844796777244,2.846167985339328,9.939565110324159
54,12.13280251662564,20.78374642099326,93.79649996827781,3.770673873639601,26.359375139797322
55,121.63737694978516,183.6862747919994,775.1257303357804,61.63375269707069,223.34436482159217
56,266.7997052754639,444.1535890460466,2118.7924038400943,99.52345162190642,562.6344959369005
57,191.3800559214347,280.3171136654961,1009.247967035555,100.91329168077337,337.31565998714757
58,42.38167137391367,70.09479165891187,341.49526654819283,17.745960025673277,90.57652855512497
59,324.14586965633777,507.6648438444482,2112.6523176474857,152.15489435601052,618.7351744643985
60,19.80090449079884,32.41653041932863,159.78816263746455,7.440881360818797,39.845159986477924
61,7.992168385898038,13.136912872877096,65.05414012776724,3.668835414031368,16.42016882412952
62,161.87421272151,250.46455543926697,1061.512127230807,77.38078925798547,305.26666440187824
63,57.56705151831464,97.93777452027082,529.8619984031129,23.18039398743016,123.57087699152585
64,96.79895945319511,172.26041269448876,782.9700449341009,28.480013975564088,223.14102591013187
65,242.8251593553838,380.1320452535398,1505.231525791292,107.1122144191777,467.6836454928832
66,4.570064759107664,6.991449736925846,34.10211495887839,2.169637353975724,8.521370861092171
67,73.85742822038085,104.78318822412331,351.3664802299906,43.79624376084242,124.85353068960185
68,324.4296103049728,511.1438038385387,2145.3678322237156,159.52400926980073,631.6274166616674
69,4.559027515010411,7.564054226781093,31.92167817415524,1.6035905359869689,9.693335941214059
70,21.294255811251297,39.50551614917262,222.32228549069322,6.546817746168309,51.37502375891603
71,61.950559345802006,112.37059895959058,710.8933921601728,13.682419043519387,143.51976379053488
72,183.90748382191714,290.5698036381044,1181.261767161162,84.56123069451603,352.09222564426545
73,32.17673736533852,53.28942591434854,318.0348417045442,10.852486459169633,67.12642251944445
74,2.952884914579432,4.560731084167399,19.341053936453598,1.436705719471192,5.636771063810778
75,7.84708106788999,13.738698095294744,82.41856261871767,1.8433165629235524,17.29549781013595
76,22.192093120157526,37.429246837330396,194.06810425968425,8.54109260272521,46.7721456384194
77,87.59637677216614,164.2794594874208,1159.2137169595858,9.031103219682581,211.4136821572062
78,402.7714482312053,661.7757581052399,3191.4987614222946,151.17819898081956,829.5255141020732
79,63.08611140400022,103.1476761981381,471.52821573964815,25.54011475072152,128.4419613781239
80,1.6940383974572217,2.319391315703253,7.611410273672917,1.106347798045383,2.697303169705894
81,12.488921997669156,23.87955992424177,166.91980718813363,2.747982140813228,30.886842978408797
82,4.242134020317199,7.1085201096075465,44.81838096198183,1.7959253925660499,9.053324046802034
83,6.363135042751823,12.513619487897675,83.89417351481288,2.1851082197113794,16.410888316123913
84,64.24734667984796,95.29162285461932,366.38140152376735,31.09090882637872,113.97364816211338
85,2.3806612957857443,4.587033455763162,20.954818044334274,0.3359525749625318,5.832071560644012
86,452.4238590076394,734.1274808860112,3879.9531569990477,208.8456328458346,905.6344225923812
87,0.6659513379516613,1.056223415949358,4.008820267271401,0.2559168316059486,1.3006761711338661
88,18.488862622825103,26.50407393965002,104.75109620350909,10.526227255679103,31.428876699644448
89,87.71952897093277,120.19089815650642,408.3707180833012,56.11580597105822,140.54561678677945
90,9.342349829217543,15.464646629949165,82.4900032576218,3.31123922877456,19.331698827362892
91,60.96798043755718,99.63260169513276,595.8925578836236,25.782090248865913,120.98191457945171
92,1539.561438893796,2454.6465665544156,10844.626716678638,712.7440435078014,3020.0046430272555
93,0.9910517012953894,1.7038154013172941,8.15857056792781,0.2980353698849125,2.1771738277150177
94,31.255434273129964,52.73028637659362,225.77038484197715,10.93162639887617,65.5374850620253
95,3.8042097508164527,5.971209604142125,22.855081793314675,1.7101417492706288,7.307543973489478
96,82.55693838894999,126.43196041672319,608.9421401004907,42.57244018357267,154.4396942228846
97,450.80460996402815,783.8896570031318,3388.277588465022,122.49426152400457,987.347174514894
98,45.213287344186796,65.91369758420602,264.31912665798154,24.174202017430677,80.730671071541
99,102.07861575536603,190.6984121004768,1245.1273804854727,21.739044513909235,244.37682386449848
100,33.07589413606342,57.729295380980616,292.0269879327686,9.591211589209056,71.61251922828464


## [147] assistant

**[reasoning]**

> rt1.1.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

**tool call: submit**

```
Predictions written to predictions.csv (100 blocks, columns block,q90,q95,q99,lo,hi). Method: hierarchical Bayesian model per block, y = mu + sigma * Z with Z a two-piece Student-t (separate left/right scales, shared tail index), tail-index and skewness partially pooled across all 100 blocks via a Dirichlet mixture over a shape grid; MCMC posterior (5500 draws), population percentiles obtained through the exact Beta order-statistic distribution for each block's population size m, and point estimates taken as the tau-quantile of each percentile's posterior (the pinball-loss-optimal rule). The lo/hi interval is the central 96% posterior interval for the population 95th percentile.

block,q90,q95,q99,lo,hi
1,100.29171231627203,166.43486633664065,661.4268939217268,39.08251016632428,208.42982085941037
2,97.67503282391112,159.15743338078533,939.3127945496102,51.4194363605957,195.2625260144306
3,107.58403397355725,177.40664090666155,827.9565236657718,32.97275272101443,223.0460752095713
4,33.05048573492834,78.10689146990777,439.77415955888443,-9.908234707311706,107.55282354483083
5,27.251529379640235,47.59195142287996,232.7057198575101,7.727871567699099,60.30582604376853
6,50.076082803794165,69.11925301553754,243.22387727133025,31.27791100158692,80.92473105237652
7,5.465458425086571,8.9959183397306,42.46630012107866,1.9536583155959932,11.19033066021516
8,8.940527364386577,13.425023296069195,51.392482908858604,4.640457765544312,15.928683837550176
9,19.723936829633335,30.885324993149315,143.3084396221939,9.690523686976043,37.547647516734415
10,14.972326671134105,23.462252221587413,100.35450770491933,7.030360047829317,28.73258252900746
11,5.477338047542591,7.738997197893316,32.57721653656622,3.3003940553000266,9.252102191766447
12,4.2270569522549035,8.114993192844093,56.920626862909884,1.4651609030680033,10.400956970334683
13,311.43269709630556,482.9726455947451,2095.00578031616,142.9455954745133,580.9060494157334
14,113.94247237654577,199.5438291652422,1223.3441635404922,37.62321369121235,249.75969093824358
15,49.47482953409515,81.2290372666495,354.1684908203591,18.608523781020754,99.76155377366217
16,2.853843510246727,4.552119162955982,21.89832778152922,1.278176071566947,5.637197972590053
17,93.59772543359242,160.43263282999735,796.2314697109832,32.36739688697003,201.70730019478012
18,67.669344059308,114.23149557768453,660.2916861590588,25.04417836169864,146.40834073233492
19,379.50625926581193,598.4848450233244,1989.4035917130582,177.10276357697467,728.7897177598584
20,9.442957314169227,15.973011392484246,85.65322375801126,3.679613798016071,20.099666147922218
21,68.3438860247875,106.53209031024478,456.9344257480856,34.4271462048286,130.5816006570953
22,80.80553543626698,107.29013090194903,376.19302008502893,54.64961427056856,125.41650909255009
23,1.6912383234113724,2.290198443038091,7.977637418405012,1.1153203627500812,2.651454963284529
24,187.7332036296281,290.98725128688386,1187.4604396626987,82.95014325522678,348.33543995142816
25,78.72500781771808,122.82440313708008,412.0846612059546,34.26266249721735,152.37665799929982
26,2.167715602889584,3.288276181552554,17.820247554437568,1.0647812896556792,4.037934286313684
27,386.8937394658802,646.6285654005051,2389.0769678932966,129.54658433675104,804.699786786564
28,123.4533097224525,226.82158443308367,1783.4663121531516,22.159092206509058,284.63111089551273
29,61.50946724078139,102.11679703473138,617.9938420587674,27.483078569239794,130.79331336790904
30,2.571238739100559,3.79529935408499,12.17496901773276,1.3941603326039829,4.554909599314948
31,34.107438562022736,50.23057472561973,178.31594048772325,18.58551829395046,60.466095658203145
32,11.935997433646687,17.821232126707514,69.74178193218043,6.128977540732541,21.599871352451267
33,50.26241241253983,77.95312989807556,298.95460466007023,22.970608579373366,96.53906303241175
34,73.36972630801144,116.80412057911015,475.5983708652011,30.013110167824724,146.35052687130275
35,3.373168613872421,5.520456898141861,22.029068820433,1.0741287709525573,6.9227005557574515
36,4.919570258459659,8.074596176268436,32.12282490166012,1.86734799794728,10.082767161139053
37,117.88030428715079,147.0406312972309,427.6511360224903,89.58093809010393,164.83882507648576
38,10.865065755246045,21.204195579816634,198.46955152882245,4.233107026152069,27.07343239362548
39,60.29053646091944,106.81030571855435,605.0529657172602,20.497112348713742,144.20917970900416
40,1.2181352400523315,1.5628300202619023,4.7613292667349,0.8966502392886075,1.781697288275312
41,122.34095536761697,186.09279946408026,769.537123579076,63.15432561082626,227.3409889951505
42,174.6074770283338,247.27576907803626,832.5980374592496,104.65326071262241,292.4271606546008
43,111.56700672495398,199.53570770794397,885.8767847090367,31.016785052113406,249.14279335151804
44,4.229334640466681,6.1224493631605315,24.100432990435486,2.548184943720498,7.167505473041679
45,254.66327336657628,464.03826728233065,2439.326905979995,63.260896029131004,591.387590696434
46,0.39711362151937457,0.6694429408570766,4.050538137744733,0.14827300512388875,0.8414600555678279
47,6.624436321071819,13.05249518913541,97.8705333886652,2.6239751175467734,16.583705636682485
48,16.600233614026543,26.62454837407936,104.90638819795909,6.195129607838325,33.05502215332021
49,13.572689562870446,23.624728788742622,138.5865278355645,4.009445453362467,30.13306893135642
50,88.50462244625601,137.0592951963401,552.2078592269436,41.277050832765454,164.39020246367926
51,13.839968616748497,23.842570320177174,98.92084133280395,4.964035260798937,30.027183330784197
52,10.640552367458099,15.946056923609511,73.21957705753337,5.254095312360617,19.441346750692105
53,5.313152850767821,8.057291599616946,35.253844796777244,2.846167985339328,9.939565110324159
54,12.13280251662564,20.78374642099326,93.79649996827781,3.770673873639601,26.359375139797322
55,121.63737694978516,183.6862747919994,775.1257303357804,61.63375269707069,223.34436482159217
56,266.7997052754639,444.1535890460466,2118.7924038400943,99.52345162190642,562.6344959369005
57,191.3800559214347,280.3171136654961,1009.247967035555,100.91329168077337,337.31565998714757
58,42.38167137391367,70.09479165891187,341.49526654819283,17.745960025673277,90.57652855512497
59,324.14586965633777,507.6648438444482,2112.6523176474857,152.15489435601052,618.7351744643985
60,19.80090449079884,32.41653041932863,159.78816263746455,7.440881360818797,39.845159986477924
61,7.992168385898038,13.136912872877096,65.05414012776724,3.668835414031368,16.42016882412952
62,161.87421272151,250.46455543926697,1061.512127230807,77.38078925798547,305.26666440187824
63,57.56705151831464,97.93777452027082,529.8619984031129,23.18039398743016,123.57087699152585
64,96.79895945319511,172.26041269448876,782.9700449341009,28.480013975564088,223.14102591013187
65,242.8251593553838,380.1320452535398,1505.231525791292,107.1122144191777,467.6836454928832
66,4.570064759107664,6.991449736925846,34.10211495887839,2.169637353975724,8.52137086109217
67,73.85742822038085,104.78318822412331,351.3664802299906,43.79624376084242,124.85353068960185
68,324.4296103049728,511.1438038385387,2145.3678322237156,159.52400926980073,631.6274166616674
69,4.559027515010411,7.564054226781093,31.92167817415524,1.6035905359869689,9.693335941214059
70,21.294255811251297,39.50551614917262,222.32228549069322,6.546817746168309,51.37502375891603
71,61.950559345802006,112.37059895959058,710.8933921601728,13.682419043519387,143.51976379053488
72,183.90748382191714,290.5698036381044,1181.261767161162,84.56123069451603,352.09222564426545
73,32.17673736533852,53.28942591434854,318.0348417045442,10.852486459169633,67.12642251944445
74,2.952884914579432,4.560731084167399,19.341053936453598,1.436705719471192,5.636771063810778
75,7.84708106788999,13.738698095294744,82.41856261871767,1.8433165629235524,17.29549781013595
76,22.192093120157526,37.429246837330396,194.06810425968425,8.54109260272521,46.7721456384194
77,87.59637677216614,164.2794594874208,1159.2137169595858,9.031103219682581,211.4136821572062
78,402.7714482312053,661.7757581052399,3191.4987614222946,151.17819898081956,829.5255141020732
79,63.08611140400022,103.1476761981381,471.52821573964815,25.54011475072152,128.4419613781239
80,1.6940383974572217,2.319391315703253,7.611410273672917,1.106347798045383,2.697303169705894
81,12.488921997669156,23.87955992424177,166.91980718813363,2.747982140813228,30.886842978408797
82,4.242134020317199,7.1085201096075465,44.81838096198183,1.7959253925660499,9.053324046802034
83,6.363135042751823,12.513619487897675,83.89417351481288,2.1851082197113794,16.410888316123913
84,64.24734667984796,95.29162285461932,366.38140152376735,31.09090882637872,113.97364816211338
85,2.3806612957857443,4.587033455763162,20.954818044334274,0.3359525749625318,5.832071560644012
86,452.4238590076394,734.1274808860112,3879.9531569990477,208.8456328458346,905.6344225923812
87,0.6659513379516613,1.056223415949358,4.008820267271401,0.2559168316059486,1.3006761711338661
88,18.488862622825103,26.50407393965002,104.75109620350909,10.526227255679103,31.428876699644448
89,87.71952897093277,120.19089815650642,408.3707180833012,56.11580597105822,140.54561678677945
90,9.342349829217543,15.464646629949165,82.4900032576218,3.31123922877456,19.331698827362892
91,60.96798043755718,99.63260169513276,595.8925578836236,25.782090248865913,120.98191457945171
92,1539.561438893796,2454.6465665544156,10844.626716678638,712.7440435078014,3020.0046430272555
93,0.9910517012953894,1.7038154013172941,8.15857056792781,0.2980353698849125,2.1771738277150177
94,31.255434273129964,52.73028637659362,225.77038484197715,10.93162639887617,65.5374850620253
95,3.8042097508164527,5.971209604142125,22.855081793314675,1.7101417492706288,7.307543973489478
96,82.55693838894999,126.43196041672319,608.9421401004907,42.57244018357267,154.4396942228846
97,450.80460996402815,783.8896570031318,3388.277588465022,122.49426152400457,987.347174514894
98,45.213287344186796,65.91369758420602,264.31912665798154,24.174202017430677,80.730671071541
99,102.07861575536603,190.6984121004768,1245.1273804854727,21.739044513909235,244.37682386449848
100,33.07589413606342,57.729295380980616,292.0269879327686,9.591211589209056,71.61251922828464
```

## [148] tool

Predictions written to predictions.csv (100 blocks, columns block,q90,q95,q99,lo,hi). Method: hierarchical Bayesian model per block, y = mu + sigma * Z with Z a two-piece Student-t (separate left/right scales, shared tail index), tail-index and skewness partially pooled across all 100 blocks via a Dirichlet mixture over a shape grid; MCMC posterior (5500 draws), population percentiles obtained through the exact Beta order-statistic distribution for each block's population size m, and point estimates taken as the tau-quantile of each percentile's posterior (the pinball-loss-optimal rule). The lo/hi interval is the central 96% posterior interval for the population 95th percentile.

block,q90,q95,q99,lo,hi
1,100.29171231627203,166.43486633664065,661.4268939217268,39.08251016632428,208.42982085941037
2,97.67503282391112,159.15743338078533,939.3127945496102,51.4194363605957,195.2625260144306
3,107.58403397355725,177.40664090666155,827.9565236657718,32.97275272101443,223.0460752095713
4,33.05048573492834,78.10689146990777,439.77415955888443,-9.908234707311706,107.55282354483083
5,27.251529379640235,47.59195142287996,232.7057198575101,7.727871567699099,60.30582604376853
6,50.076082803794165,69.11925301553754,243.22387727133025,31.27791100158692,80.92473105237652
7,5.465458425086571,8.9959183397306,42.46630012107866,1.9536583155959932,11.19033066021516
8,8.940527364386577,13.425023296069195,51.392482908858604,4.640457765544312,15.928683837550176
9,19.723936829633335,30.885324993149315,143.3084396221939,9.690523686976043,37.547647516734415
10,14.972326671134105,23.462252221587413,100.35450770491933,7.030360047829317,28.73258252900746
11,5.477338047542591,7.738997197893316,32.57721653656622,3.3003940553000266,9.252102191766447
12,4.2270569522549035,8.114993192844093,56.920626862909884,1.4651609030680033,10.400956970334683
13,311.43269709630556,482.9726455947451,2095.00578031616,142.9455954745133,580.9060494157334
14,113.94247237654577,199.5438291652422,1223.3441635404922,37.62321369121235,249.75969093824358
15,49.47482953409515,81.2290372666495,354.1684908203591,18.608523781020754,99.76155377366217
16,2.853843510246727,4.552119162955982,21.89832778152922,1.278176071566947,5.637197972590053
17,93.59772543359242,160.43263282999735,796.2314697109832,32.36739688697003,201.70730019478012
18,67.669344059308,114.23149557768453,660.2916861590588,25.04417836169864,146.40834073233492
19,379.50625926581193,598.4848450233244,1989.4035917130582,177.10276357697467,728.7897177598584
20,9.442957314169227,15.973011392484246,85.65322375801126,3.679613798016071,20.099666147922218
21,68.3438860247875,106.53209031024478,456.9344257480856,34.4271462048286,130.5816006570953
22,80.80553543626698,107.29013090194903,376.19302008502893,54.64961427056856,125.41650909255009
23,1.6912383234113724,2.290198443038091,7.977637418405012,1.1153203627500812,2.651454963284529
24,187.7332036296281,290.98725128688386,1187.4604396626987,82.95014325522678,348.33543995142816
25,78.72500781771808,122.82440313708008,412.0846612059546,34.26266249721735,152.37665799929982
26,2.167715602889584,3.288276181552554,17.820247554437568,1.0647812896556792,4.037934286313684
27,386.8937394658802,646.6285654005051,2389.0769678932966,129.54658433675104,804.699786786564
28,123.4533097224525,226.82158443308367,1783.4663121531516,22.159092206509058,284.63111089551273
29,61.50946724078139,102.11679703473138,617.9938420587674,27.483078569239794,130.79331336790904
30,2.571238739100559,3.79529935408499,12.17496901773276,1.3941603326039829,4.554909599314948
31,34.107438562022736,50.23057472561973,178.31594048772325,18.58551829395046,60.466095658203145
32,11.935997433646687,17.821232126707514,69.74178193218043,6.128977540732541,21.599871352451267
33,50.26241241253983,77.95312989807556,298.95460466007023,22.970608579373366,96.53906303241175
34,73.36972630801144,116.80412057911015,475.5983708652011,30.013110167824724,146.35052687130275
35,3.373168613872421,5.520456898141861,22.029068820433,1.0741287709525573,6.9227005557574515
36,4.919570258459659,8.074596176268436,32.12282490166012,1.86734799794728,10.082767161139053
37,117.88030428715079,147.0406312972309,427.6511360224903,89.58093809010393,164.83882507648576
38,10.865065755246045,21.204195579816634,198.46955152882245,4.233107026152069,27.07343239362548
39,60.29053646091944,106.81030571855435,605.0529657172602,20.497112348713742,144.20917970900416
40,1.2181352400523315,1.5628300202619023,4.7613292667349,0.8966502392886075,1.781697288275312
41,122.34095536761697,186.09279946408026,769.537123579076,63.15432561082626,227.3409889951505
42,174.6074770283338,247.27576907803626,832.5980374592496,104.65326071262241,292.4271606546008
43,111.56700672495398,199.53570770794397,885.8767847090367,31.016785052113406,249.14279335151804
44,4.229334640466681,6.1224493631605315,24.100432990435486,2.548184943720498,7.167505473041679
45,254.66327336657628,464.03826728233065,2439.326905979995,63.260896029131004,591.387590696434
46,0.39711362151937457,0.6694429408570766,4.050538137744733,0.14827300512388875,0.8414600555678279
47,6.624436321071819,13.05249518913541,97.8705333886652,2.6239751175467734,16.583705636682485
48,16.600233614026543,26.62454837407936,104.90638819795909,6.195129607838325,33.05502215332021
49,13.572689562870446,23.624728788742622,138.5865278355645,4.009445453362467,30.13306893135642
50,88.50462244625601,137.0592951963401,552.2078592269436,41.277050832765454,164.39020246367926
51,13.839968616748497,23.842570320177174,98.92084133280395,4.964035260798937,30.027183330784197
52,10.640552367458099,15.946056923609511,73.21957705753337,5.254095312360617,19.441346750692105
53,5.313152850767821,8.057291599616946,35.253844796777244,2.846167985339328,9.939565110324159
54,12.13280251662564,20.78374642099326,93.79649996827781,3.770673873639601,26.359375139797322
55,121.63737694978516,183.6862747919994,775.1257303357804,61.63375269707069,223.34436482159217
56,266.7997052754639,444.1535890460466,2118.7924038400943,99.52345162190642,562.6344959369005
57,191.3800559214347,280.3171136654961,1009.247967035555,100.91329168077337,337.31565998714757
58,42.38167137391367,70.09479165891187,341.49526654819283,17.745960025673277,90.57652855512497
59,324.14586965633777,507.6648438444482,2112.6523176474857,152.15489435601052,618.7351744643985
60,19.80090449079884,32.41653041932863,159.78816263746455,7.440881360818797,39.845159986477924
61,7.992168385898038,13.136912872877096,65.05414012776724,3.668835414031368,16.42016882412952
62,161.87421272151,250.46455543926697,1061.512127230807,77.38078925798547,305.26666440187824
63,57.56705151831464,97.93777452027082,529.8619984031129,23.18039398743016,123.57087699152585
64,96.79895945319511,172.26041269448876,782.9700449341009,28.480013975564088,223.14102591013187
65,242.8251593553838,380.1320452535398,1505.231525791292,107.1122144191777,467.6836454928832
66,4.570064759107664,6.991449736925846,34.10211495887839,2.169637353975724,8.52137086109217
67,73.85742822038085,104.78318822412331,351.3664802299906,43.79624376084242,124.85353068960185
68,324.4296103049728,511.1438038385387,2145.3678322237156,159.52400926980073,631.6274166616674
69,4.559027515010411,7.564054226781093,31.92167817415524,1.6035905359869689,9.693335941214059
70,21.294255811251297,39.50551614917262,222.32228549069322,6.546817746168309,51.37502375891603
71,61.950559345802006,112.37059895959058,710.8933921601728,13.682419043519387,143.51976379053488
72,183.90748382191714,290.5698036381044,1181.261767161162,84.56123069451603,352.09222564426545
73,32.17673736533852,53.28942591434854,318.0348417045442,10.852486459169633,67.12642251944445
74,2.952884914579432,4.560731084167399,19.341053936453598,1.436705719471192,5.636771063810778
75,7.84708106788999,13.738698095294744,82.41856261871767,1.8433165629235524,17.29549781013595
76,22.192093120157526,37.429246837330396,194.06810425968425,8.54109260272521,46.7721456384194
77,87.59637677216614,164.2794594874208,1159.2137169595858,9.031103219682581,211.4136821572062
78,402.7714482312053,661.7757581052399,3191.4987614222946,151.17819898081956,829.5255141020732
79,63.08611140400022,103.1476761981381,471.52821573964815,25.54011475072152,128.4419613781239
80,1.6940383974572217,2.319391315703253,7.611410273672917,1.106347798045383,2.697303169705894
81,12.488921997669156,23.87955992424177,166.91980718813363,2.747982140813228,30.886842978408797
82,4.242134020317199,7.1085201096075465,44.81838096198183,1.7959253925660499,9.053324046802034
83,6.363135042751823,12.513619487897675,83.89417351481288,2.1851082197113794,16.410888316123913
84,64.24734667984796,95.29162285461932,366.38140152376735,31.09090882637872,113.97364816211338
85,2.3806612957857443,4.587033455763162,20.954818044334274,0.3359525749625318,5.832071560644012
86,452.4238590076394,734.1274808860112,3879.9531569990477,208.8456328458346,905.6344225923812
87,0.6659513379516613,1.056223415949358,4.008820267271401,0.2559168316059486,1.3006761711338661
88,18.488862622825103,26.50407393965002,104.75109620350909,10.526227255679103,31.428876699644448
89,87.71952897093277,120.19089815650642,408.3707180833012,56.11580597105822,140.54561678677945
90,9.342349829217543,15.464646629949165,82.4900032576218,3.31123922877456,19.331698827362892
91,60.96798043755718,99.63260169513276,595.8925578836236,25.782090248865913,120.98191457945171
92,1539.561438893796,2454.6465665544156,10844.626716678638,712.7440435078014,3020.0046430272555
93,0.9910517012953894,1.7038154013172941,8.15857056792781,0.2980353698849125,2.1771738277150177
94,31.255434273129964,52.73028637659362,225.77038484197715,10.93162639887617,65.5374850620253
95,3.8042097508164527,5.971209604142125,22.855081793314675,1.7101417492706288,7.307543973489478
96,82.55693838894999,126.43196041672319,608.9421401004907,42.57244018357267,154.4396942228846
97,450.80460996402815,783.8896570031318,3388.277588465022,122.49426152400457,987.347174514894
98,45.213287344186796,65.91369758420602,264.31912665798154,24.174202017430677,80.730671071541
99,102.07861575536603,190.6984121004768,1245.1273804854727,21.739044513909235,244.37682386449848
100,33.07589413606342,57.729295380980616,292.0269879327686,9.591211589209056,71.61251922828464


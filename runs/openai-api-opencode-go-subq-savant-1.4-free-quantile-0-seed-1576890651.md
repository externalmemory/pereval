# openai-api/opencode-go/subq-savant-1.4-free — quantile (id=quantile-0)

- 100/100 blocks answered; pinball regret 0.0653 (degenerate 0.1149) (p90 0.0197, p95 0.0210, p99 0.0246); hit rate 0.660; MAE 0.691; coverage 0.980; Winkler 8.12; spread 19.70
- messages 101 | limit None | seed 1576890651
- log 2026-12-17T13-48-49-00-00_quantile_49aTrb6aWkpAeY6x5usvoD.eval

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

I'll start by reading the task description and the data.



**tool call: bash**

```
cd /home/user 2>/dev/null || cd ~; pwd; ls; echo ---; cat data/task.txt 2>/dev/null | head -100
```

**tool call: bash**

```
find / -name task.txt -path '*data*' 2>/dev/null | head
```

## [3] tool

/root
---


## [4] tool

/workspace/data/task.txt


## [5] assistant

**tool call: bash**

```
cd /workspace && cat data/task.txt && echo '---' && head -15 data/blocks.csv && wc -l data/blocks.csv
```

## [6] tool

You are given 100 independent estimation problems.

Each block below is a SAMPLE of 10 values drawn uniformly at random, WITHOUT
replacement, from a POPULATION of m values (m is given per block, and ranges
250 to 592). Each population is the set of year-over-year percent changes of
one undisclosed macroeconomic time series over an undisclosed date range,
multiplied by an undisclosed positive constant that differs from block to block.
Values are rounded to 4 significant figures and listed in random order.

The blocks come from DIFFERENT series with DIFFERENT unknown scale factors, so
they cannot be pooled. Treat each as a separate problem.

For each block, estimate the 90th, 95th and 99th percentiles OF THE POPULATION
the 10 values were drawn from. These are not the percentiles of the 10 values
you can see, and you should not assume they lie within their range. Also give a
95% interval for the population 95th percentile.

Block 1 (population size m = 427):
  0.4199, -0.05856, 0.3091, -0.2301, -0.2406, -0.1926, 0.6063, 0.293, 0.2182, 0.1933

Block 2 (population size m = 250):
  -28.25, -70.03, 1.828, -244, 24.33, 13.4, -48.04, -5.882, 17.41, -77.13

Block 3 (population size m = 357):
  8.749, 15.12, 91.98, 1.913, 9.718, -11.66, 118.5, 0.8005, 8.97, 3.398

Block 4 (population size m = 261):
  3.111, 0.6252, 2.534, -0.9964, 2.519, 0.2844, 0.5043, 3.089, 2.7, 1.99

Block 5 (population size m = 328):
  0.1185, -3.761, 1.226, 1.026, 0.7993, 0.9779, 1.359, 0.9965, 1.66, 1.383

Block 6 (population size m = 370):
  0.3858, -1.053, 3.387, 2.593, 1.62, -1.317, -0.1283, -2.568, -0.4582, 4.53

Block 7 (population size m = 325):
  0.1805, 0.0551, 2.002, 4.784, -0.3617, -2.761, -0.4379, 1.844, 1.512, -2.357

Block 8 (population size m = 363):
  -227.4, -86.07, 163, -148.5, 348.6, 9.333, 288.7, 637.1, 418.4, 232.2

Block 9 (population size m = 318):
  94.54, 98.03, 45.98, 54.5, 65.24, 102.8, 53.24, 127.6, 62.02, 47.17

Block 10 (population size m = 291):
  0, 5.447, -2.392, 10.77, 0.1208, 20.45, -1.786, -9.886, -0.3899, 2.168

Block 11 (population size m = 319):
  -3.656, 30.39, -22.24, -10.25, -14.98, -11.48, -15.08, 2.279, -1.842, -17.29

Block 12 (population size m = 362):
  0.0269, -7.212, 2.243, -18.36, 3.615, 19.79, 12.61, 12.38, 13.8, 18.79

Block 13 (population size m = 511):
  -0.09071, 12.01, 22.64, 5.333, 4.919, 9.94, 1.97, 12.64, 11.16, 4.086

Block 14 (population size m = 297):
  -0.6754, 1.427, 2.683, -1.145, 2.162, 3.112, 2.569, 3.236, -0.4853, 0

Block 15 (population size m = 526):
  3.324, 3.028, 7.269, 1.948, 8.062, 7.683, -1.706, 0.5974, 3.753, 0.7016

Block 16 (population size m = 362):
  27.84, -20.29, 734.3, 779.8, 6.975, -33.31, -62.06, 183.6, -22.72, 119.7

Block 17 (population size m = 431):
  5.806, 46.38, -2.887, -4.475, 0.5038, 18.89, 16.45, 3.22, 4.999, -2.213

Block 18 (population size m = 285):
  2.827, 1.656, 1.574, -1.066, 6.992, 6.007, 6.029, 3.298, 5.172, 4.069

Block 19 (population size m = 250):
  467.8, -200.4, -269.1, 355, 164.3, -135.8, -126.5, 1.993, 336.1, 427.7

Block 20 (population size m = 257):
  36.45, -26.96, -16.05, 6.472, 12.67, 15.55, -27.81, 44.36, 12.07, 30.71

Block 21 (population size m = 252):
  6.715, 2.765, 0.01297, 2.497, 1.614, 1.164, 1.835, 0.5996, 2.928, -0.6667

Block 22 (population size m = 276):
  8.897, 10.82, 10.97, 12.94, 14.03, 10.8, 83.58, 32.3, 11.57, 5.826

Block 23 (population size m = 434):
  26.45, 11.68, 17.27, 79.35, 35.65, -85.89, 55.43, -3.844, -99.47, 10.31

Block 24 (population size m = 303):
  2.536, 0.9585, -2.965, -3.094, 1.66, 5.823, 8.494, 0.1234, 2.501, -0.9481

Block 25 (population size m = 252):
  -71.21, -127.7, 112.2, -187.3, -129.7, -56.53, -153.1, 136, 108, 124.5

Block 26 (population size m = 274):
  52.47, 106.2, 82.77, 73.32, 63.01, 34.37, 28.54, 55.99, 36.34, 43.8

Block 27 (population size m = 374):
  6.685, 0.4383, -2.455, 5.209, -1.891, 3.296, 1.66, 1.417, -0.8621, -0.1459

Block 28 (population size m = 399):
  0.06108, -0.05881, 0.07593, 0.05183, -0.7074, 0.3545, 0.05529, -2.444, 0.1005, -0.003282

Block 29 (population size m = 425):
  22.48, -90.33, 2.955, 53.04, 6.747, 24.06, -72.63, -19.7, -16.98, -14.59

Block 30 (population size m = 399):
  2.165, -4.375, 1.131, -2.504, 19.4, 1.372, -8.128, -6.797, 4.023, -6.655

Block 31 (population size m = 360):
  74.44, 74.73, -58.97, 5.602, 129.1, 67.99, 64.06, -29.75, 44.63, -66.21

Block 32 (population size m = 367):
  1.827, 7.591, 32.16, 16.6, 4.418, 105.7, 42.52, 13.9, 262.6, 11.36

Block 33 (population size m = 279):
  -1.244, 1.795, -8.449, -1.22, -5.044, -1.026, -1.761, -2.393, -19.42, 22.18

Block 34 (population size m = 250):
  1.728, 4.277, 12.56, 3.908, 10.27, 0.05292, 3.472, -11.07, -7.403, 3.976

Block 35 (population size m = 253):
  0.06116, -0.2213, 0.7816, 0.5891, 0.5623, -0.8294, 0.258, -0.7563, 0.274, -0.273

Block 36 (population size m = 254):
  2.485, 0.7731, -3.019, 2.377, 3.969, 6.102, 10.47, 0.4033, 9.942, 3.81

Block 37 (population size m = 348):
  42.39, 79.72, 68.83, 10.6, 87.27, 63.87, 17.23, 25.91, 44.88, 16.31

Block 38 (population size m = 375):
  0.8909, -2.444, 2.474, 2.303, 3.98, -0.4135, -0.2047, 0.8669, 3.264, 5.095

Block 39 (population size m = 270):
  -1.095, 1.591, -0.7605, -1.943, -1.983, -0.7077, -1.171, -0.4173, 1.722, 0.8457

Block 40 (population size m = 332):
  4.656, -8.615, -9.308, 6.48, 28.18, 16.23, -20.05, 1.967, -16.51, -14.79

Block 41 (population size m = 311):
  -155.2, -14.43, 387.6, -357.1, 129.9, 239.2, -107.1, 44.05, -92.41, 68

Block 42 (population size m = 295):
  56.5, -18.05, 42.53, 109.9, 137.5, -7.342, 169.1, -211.9, 74.01, 10.87

Block 43 (population size m = 288):
  -0.05385, 1.161, -0.1032, -2.497, 4.58, 7.27, -1.88, 2.743, 4.542, 0.7511

Block 44 (population size m = 340):
  31.61, 30.18, 9.532, 18.3, 26.01, 40.66, 37.3, 37.6, 19.18, 11.01

Block 45 (population size m = 256):
  -21.7, 86.91, 9.339, -75.3, 51.46, 3.043, 16.22, 18.92, 100.5, -47.22

Block 46 (population size m = 410):
  -141.3, -14.97, -17.37, -57.54, -51.8, 30.64, 215.7, -5.299, -26.8, -42.04

Block 47 (population size m = 261):
  114.8, 6.76, -27.68, 52.44, 17.48, 18.77, 108.9, 40.77, 121.4, 0

Block 48 (population size m = 279):
  8.22, -19.17, -41.3, 57.74, 1.117, 11.74, -32.4, 3.844, -32.8, 17.21

Block 49 (population size m = 278):
  1.427, 5.339, 4.152, 3.689, 4.375, 2.24, 1.389, 2.671, 3.102, 5.143

Block 50 (population size m = 317):
  -7.871, 10.07, 8.116, 10.38, -13.15, 5.459, 6.183, -17, 6.882, 6.1

Block 51 (population size m = 321):
  7.491, 8.653, 6.739, -10.12, -23.81, 14.91, 5.784, 21.17, -1.311, 22.85

Block 52 (population size m = 447):
  10.12, 52.61, 20.26, 61.52, 19.54, -3.858, 3.179, 64.4, 90.24, 50.06

Block 53 (population size m = 258):
  36.15, -5.584, 52.65, 34.63, -51.09, -10.93, 44.22, 7.096, 1.241, -24.16

Block 54 (population size m = 464):
  -0.5147, -1.079, -1.835, 4.488, 6.955, -4.217, 7.306, -2.064, -1.478, -2.232

Block 55 (population size m = 350):
  0.3699, -11.45, -2.775, 12.88, 36.18, -16.09, -8.934, -4.952, -24.23, -0.8384

Block 56 (population size m = 309):
  1.302, 0.1607, 0.3906, 1.18, 0.2627, -0.04225, 0.3615, 0.2739, 0.7757, 1.277

Block 57 (population size m = 408):
  7.383, 8.669, 33.75, 21.15, 16.01, 7.438, 11.35, 2.465, -7.324, -5.25

Block 58 (population size m = 290):
  142.5, 13.58, -38.22, -26.74, 127.4, -46.07, -83.67, 55.29, 90.04, 16.11

Block 59 (population size m = 284):
  2.173, -0.5132, -1.782, 1.643, 1.537, 3.605, 0.7898, 2.667, 2.774, -1.027

Block 60 (population size m = 288):
  5.259, 7.213, -7.178, 6.983, 3.385, 4.883, 7.339, 4.057, 4.464, 3.289

Block 61 (population size m = 470):
  14.31, 18.4, 12.03, 6.053, 9.705, 19.08, 10.35, 17.26, 19.1, 14.58

Block 62 (population size m = 273):
  0.1751, 1.784, -0.4165, -0.02762, -0.7439, -0.01955, -3.535, -0.5266, 6.02, 0.233

Block 63 (population size m = 452):
  19.9, 102.9, -60.38, 80.48, 104.1, 277.1, 78.4, 0.1182, -195.3, 43.45

Block 64 (population size m = 449):
  -1.275, 2.403, 19.56, -5.706, 15.33, -0.6163, -2.427, 5.252, 5.901, 2.855

Block 65 (population size m = 343):
  101.5, 24.47, 30.29, 7.303, 52.17, 108.1, 8.415, -4.192, 5.077, 70.74

Block 66 (population size m = 254):
  9.368, -0.1569, 4.82, 8.732, 4.369, 1.004, 5.897, 7.391, 11.69, 12.18

Block 67 (population size m = 395):
  10.32, 39.48, -46.4, 41.33, -51.17, 48.91, 25.9, 5.181, 12.69, 18.01

Block 68 (population size m = 346):
  -32.92, 26.05, 21, -50.54, -24.19, 0, -12.68, -70.89, 21.07, 33.31

Block 69 (population size m = 414):
  11.83, -7.158, -16.8, 28.34, 12.39, -9.741, 3.219, -2.326, 41.96, -1.89

Block 70 (population size m = 301):
  52.16, 45.91, 27.23, 0.2155, -11.28, 19.73, -19.59, 43.32, -20.33, 10.12

Block 71 (population size m = 335):
  0.7604, 1.486, 2.352, -0.09508, 0.05846, -1.067, 1.534, -0.6536, -0.8482, 1.075

Block 72 (population size m = 250):
  70.59, 75.59, 40.56, 21.53, 62.71, 161.4, 135, 86.77, 69.56, 85.97

Block 73 (population size m = 387):
  -5.685, 3.711, 0.7959, 12.9, 0.08294, -2.478, 3.057, 13.48, 13.58, 19.35

Block 74 (population size m = 334):
  2.6, 3.672, 15.52, -22.8, 23.77, 5.096, 25.38, 23.05, 67.65, 21.61

Block 75 (population size m = 256):
  -3.927, -7.536, 0.05926, 0.3222, 3.354, 2.205, -13.08, 4.005, -2.121, 2.341

Block 76 (population size m = 267):
  4.16, -4.465, 6.297, 8.716, -4.785, -7.57, -13.97, 1.795, 0, -13.56

Block 77 (population size m = 323):
  25.13, -3.411, 15.96, -4.259, -3.485, 4.503, 18.85, -5.651, 10.99, 13.33

Block 78 (population size m = 369):
  6.913, 9.489, 8.712, 2.717, 7.984, 6.662, 4.584, 3.236, 2.914, 8.598

Block 79 (population size m = 268):
  110.8, -55.05, 21.57, -7.898, 38.36, -48.18, -20.08, 11.28, -73.83, 9.013

Block 80 (population size m = 374):
  7.393, 0.1874, 0.2211, 5.043, -1.646, 1.141, -1.059, 0.03206, 4.982, -3.114

Block 81 (population size m = 363):
  1.272, -1.221, 4.741, 3.526, 9.243, -5.669, 8.309, -1.62, -16.33, 17.57

Block 82 (population size m = 252):
  -46.32, 6.672, -66.68, -56.35, -48.54, -19.72, 5.101, 20.78, -9.22, -3.779

Block 83 (population size m = 592):
  -0.4913, -2.889, -2.746, 9.968, 6.464, 13.15, 1.289, -1.399, 3.911, -1.023

Block 84 (population size m = 387):
  -0.1158, 2.385, -1.414, -2.851, -2.637, 3.292, 2.206, 0.5431, 4.395, 4.218

Block 85 (population size m = 431):
  2.676, 1.325, 1.952, -0.2083, 0.8401, 1.873, 2.14, 1.394, 1.548, 2.199

Block 86 (population size m = 374):
  -0.1622, 3.579, 0.9988, 6.539, 0.4742, 11.07, 2.114, 0.311, 0.7416, 1.939

Block 87 (population size m = 555):
  10.4, 3.742, 4.46, 8.927, 3.228, 0.5242, 2.404, 17.05, 13.36, 6.767

Block 88 (population size m = 253):
  3.11, -23.15, 16.37, -4.907, 15.37, -189.7, -257.7, -22.22, 25.26, -2.137

Block 89 (population size m = 289):
  -34.76, 34.43, -26.42, -62.54, 44.26, -16.64, 38.82, 66.02, -35.49, -22.39

Block 90 (population size m = 274):
  4.781, 6.992, -2.425, 2.161, 4.142, 2.834, -1.939, -0.357, 0.8917, 2.34

Block 91 (population size m = 530):
  2.099, 11.4, 13.15, 1.493, -9.451, 16.79, 21.82, 9.403, -18.56, 56.24

Block 92 (population size m = 250):
  1.073, 1.191, 0.9704, 0.4301, 0.6784, 1.333, 1.188, 2.188, -0.1018, 0.3121

Block 93 (population size m = 364):
  8.234, 3.243, 11.33, 10.2, 3.381, 5.66, 6.814, 3.986, 8.619, 2.402

Block 94 (population size m = 405):
  27.88, 21.42, 20.77, 26.35, 15.96, 32.71, 17.84, 28.29, 13.3, 18.71

Block 95 (population size m = 259):
  100.6, -36.34, -65.06, 85.11, 51.12, 30.86, 97.86, 71.21, -26.37, 14.68

Block 96 (population size m = 268):
  78.43, -27.2, 14.25, -21.36, 17.74, -28.59, -0.6496, 72.53, -8.224, 64.12

Block 97 (population size m = 457):
  24.33, -88.95, 206.3, 70.38, 200.5, -75.44, 14.34, 59.51, 48.01, -83.79

Block 98 (population size m = 356):
  -4.207, -8.642, -1.164, -2.82, 14.62, 4.019, 4.613, -8.923, -9.094, -0.4836

Block 99 (population size m = 327):
  0.7208, 2.345, 2.586, 1.26, -5.303, 1.631, 3.67, 8.629, 3.735, 0.8092

Block 100 (population size m = 379):
  17.43, 14.14, 67.55, 19.55, 3.696, 14.77, 12.78, -13.92, -2.571, -24.99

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
---
block,x
1,0.4199
1,-0.05856
1,0.3091
1,-0.2301
1,-0.2406
1,-0.1926
1,0.6063
1,0.293
1,0.2182
1,0.1933
2,-28.25
2,-70.03
2,1.828
2,-244
1001 data/blocks.csv


## [7] assistant

**[reasoning]**

> rt1.1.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

I have the task. Let me explore the data structure first with a quick script.



**tool call: bash**

```
cd /workspace && python3 -c "
import pandas as pd, numpy as np
df=pd.read_csv('data/blocks.csv')
print(df.groupby('block').size().describe())
g=df.groupby('block')['x']
print(g.min().head(), g.max().head())
print('m range from task: 250..592')
# robust standardization
def std(v):
    q1,q3=np.percentile(v,[25,75])
    s=(q3-q1)/1.349
    if s<=0: s=np.std(v)
    return (v-np.median(v))/s
pool=[]
for b,v in df.groupby('block')['x']:
    pool.append(pd.Series(std(v.values)))
p=pd.concat(pool)
print('pooled robust-z quantiles', np.percentile(p,[1,5,10,25,50,75,90,95,99]).round(3))
print('std of pooled', p.std())
print('skew', p.skew(), 'kurt', p.kurt())
"

```

## [8] tool

count    100.0
mean      10.0
std        0.0
min       10.0
25%       10.0
50%       10.0
75%       10.0
max       10.0
dtype: float64
block
1     -0.2406
2   -244.0000
3    -11.6600
4     -0.9964
5     -3.7610
Name: x, dtype: float64 block
1      0.6063
2     24.3300
3    118.5000
4      3.1110
5      1.6600
Name: x, dtype: float64
m range from task: 250..592
pooled robust-z quantiles [-4.085 -1.805 -1.295 -0.677  0.     0.726  1.382  2.15   5.1  ]
std of pooled 2.1616127810827384
skew 1.4944943111453517 kurt 90.48448723637414


## [9] assistant

**[reasoning]**

> rt1.1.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

The data are 100 blocks × 10 values. Let me set up a hierarchical scale-family fit: each block has its own location/scale, with a shared shape. First I'll compare candidate shape families by profile likelihood.



**tool call: bash**

```
mkdir -p /workspace/work && cat > /workspace/work/explore1.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats, optimize
rng=np.random.default_rng(0)
df=pd.read_csv('/workspace/data/blocks.csv')
blocks=[np.sort(v.values) for b,v in df.groupby('block')['x']]
print(len(blocks))

def profile_block(x, logpdf):
    # optimize mu, log sigma
    def neg(par):
        mu,ls=par; s=np.exp(ls)
        return -np.sum(logpdf((x-mu)/s)-ls)
    best=None
    med=np.median(x); iqr=(np.percentile(x,75)-np.percentile(x,25))/1.349
    mad=np.median(np.abs(x-med))*1.4826
    sd=np.std(x)
    starts=[(med,s) for s in [iqr if iqr>0 else sd, mad if mad>0 else sd, sd if sd>0 else 1.0]]
    starts.append((np.mean(x), sd if sd>0 else 1.0))
    for mu0,s0 in starts:
        if not np.isfinite(s0) or s0<=0: continue
        r=optimize.minimize(neg,[mu0,np.log(s0)],method='Nelder-Mead',
                            options=dict(xatol=1e-8,fatol=1e-10,maxiter=2000))
        if best is None or r.fun<best.fun: best=r
    return -best.fun, best.x

def total_ll(logpdf):
    return sum(profile_block(x,logpdf)[0] for x in blocks)

res={}
res['normal']=total_ll(lambda z: stats.norm.logpdf(z))
for nu in [2,3,4,5,7,10]:
    res[f't{nu}']=total_ll(lambda z,nu=nu: stats.t.logpdf(z,nu))
print({k:round(v,2) for k,v in res.items()})
EOF
cd /workspace && python3 work/explore1.py
```

## [10] tool

100
{'normal': np.float64(-3772.85), 't2': np.float64(-3793.76), 't3': np.float64(-3781.18), 't4': np.float64(-3778.07), 't5': np.float64(-3777.03), 't7': np.float64(-3776.41), 't10': np.float64(-3776.09)}


## [11] assistant

**[reasoning]**

> rt1.1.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

Normal fits the pooled profile likelihood better than t. Let me check shape heterogeneity across blocks and look at the tail behavior in more detail.



**tool call: bash**

```
cat > /workspace/work/explore2.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats, optimize
df=pd.read_csv('/workspace/data/blocks.csv')
blocks=[v.values for b,v in df.groupby('block')['x']]
def prof(x,logpdf):
    def neg(par):
        mu,ls=par; s=np.exp(ls)
        return -np.sum(logpdf((x-mu)/s)-ls)
    best=None
    med=np.median(x); iqr=(np.percentile(x,75)-np.percentile(x,25))/1.349
    mad=np.median(np.abs(x-med))*1.4826; sd=np.std(x)
    for mu0,s0 in [(med,max(iqr,1e-12)),(med,max(mad,1e-12)),(np.mean(x),max(sd,1e-12))]:
        r=optimize.minimize(neg,[mu0,np.log(s0)],method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-11,maxiter=4000))
        if best is None or r.fun<best.fun: best=r
    return -best.fun,best.x
nu=[]
for x in blocks:
    f=lambda nu: prof(x, lambda z: stats.t.logpdf(z,nu))[0]
    r=optimize.minimize_scalar(lambda t: -f(t), bounds=(1.5,60), method='bounded')
    nu.append(r.x)
nu=np.array(nu)
print('per-block t nu_hat: median',np.median(nu),'q10,q25,q75,q90',np.percentile(nu,[10,25,75,90]).round(2))
print(np.round(np.sort(nu),1))
# skewness of each block (robust)
sk=[]
for x in blocks:
    q=np.percentile(x,[10,25,50,75,90]); s=(q[3]-q[1])/1.349
    sk.append((q[4]-q[2])/max(q[2]-q[0],1e-12))
print('robust right/left spread ratio: median',np.median(sk),'quantiles',np.percentile(sk,[10,25,50,75,90]).round(2))
# standardized extremes: how many blocks have |z|>3
z=[]
for x in blocks:
    med=np.median(x); mad=np.median(np.abs(x-med))*1.4826
    if mad==0: mad=np.std(x)
    z.append((x-med)/mad)
z=np.concatenate(z)
print('pooled robust z: frac |z|>2',np.mean(np.abs(z)>2),'>3',np.mean(np.abs(z)>3),'>5',np.mean(np.abs(z)>5),'>8',np.mean(np.abs(z)>8))
print('normal expected |z|>2:0.0455 >3:0.0027')
print('pooled z sorted extremes', np.round(np.sort(z)[:12],1), np.round(np.sort(z)[-12:],1))
EOF
cd /workspace && python3 work/explore2.py
```

## [12] tool

per-block t nu_hat: median 59.999994954708136 q10,q25,q75,q90 [ 1.5   4.03 60.   60.  ]
[ 1.5  1.5  1.5  1.5  1.5  1.5  1.5  1.5  1.5  1.5  1.5  1.5  1.5  1.5
  1.7  1.8  2.1  2.1  2.2  2.3  2.3  2.4  3.1  3.1  3.1  4.3  5.5 10.3
 19.5 19.9 60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.
 60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.
 60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.
 60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.
 60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.  60.
 60.  60. ]
robust right/left spread ratio: median 1.0385110937775779 quantiles [0.45 0.62 1.04 1.89 3.14]
pooled robust z: frac |z|>2 0.107 >3 0.055 >5 0.024 >8 0.009
normal expected |z|>2:0.0455 >3:0.0027
pooled z sorted extremes [-32.5 -11.4  -9.9  -8.9  -6.5  -6.   -5.8  -5.3  -5.3  -4.7  -4.4  -4.1] [ 6.4  6.5  6.7  7.   7.4  7.6  7.9  8.5  9.1 11.2 13.8 24.1]


## [13] assistant

**[reasoning]**

> rt1.1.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

Shapes are heterogeneous: ~20 blocks look heavy-tailed, most look light-tailed. Before building a full model, let me quantify how much the shape choice actually changes the tail predictions, using a profile-likelihood fit with a Laplace posterior for each block's location/scale.





**tool call: bash**

```
cat > /workspace/work/explore3.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats, optimize
df=pd.read_csv('/workspace/data/blocks.csv')
blocks=[v.values for b,v in df.groupby('block')['x']]
rng=np.random.default_rng(1)

def fit_block(x, logpdf):
    def neg(par):
        mu,ls=par; s=np.exp(ls)
        return -np.sum(logpdf((x-mu)/s)-ls)
    med=np.median(x); iqr=(np.percentile(x,75)-np.percentile(x,25))/1.349
    mad=np.median(np.abs(x-med))*1.4826; sd=np.std(x)
    best=None
    for mu0,s0 in [(med,max(iqr,1e-12)),(med,max(mad,1e-12)),(np.mean(x),max(sd,1e-12))]:
        r=optimize.minimize(neg,[mu0,np.log(s0)],method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-11,maxiter=4000))
        if best is None or r.fun<best.fun: best=r
    par=best.x
    # numerical hessian
    h=1e-4; H=np.zeros((2,2)); f0=neg(par)
    for a in range(2):
        for b in range(2):
            e1=np.zeros(2); e2=np.zeros(2); e1[a]=h; e2[b]=h
            H[a,b]=(neg(par+e1+e2)-neg(par+e1-e2)-neg(par-e1+e2)+neg(par-e1-e2))/(4*h*h)
    return par, H, -f0

def predictive(x, logpdf, ppf, N=4000):
    par,H,ll=fit_block(x,logpdf)
    C=np.linalg.inv(H); C=(C+C.T)/2
    L=np.linalg.cholesky(C+1e-12*np.eye(2))
    out=[]
    for _ in range(N):
        d=L@rng.standard_normal(2); mu,ls=par+d; s=np.exp(ls)
        z=ppf(rng.random()); out.append(mu+s*z)
    return np.array(out), par, H

shapes={
 'normal':(stats.norm.logpdf, lambda u: stats.norm.ppf(u)),
 't10':(lambda z: stats.t.logpdf(z,10), lambda u: stats.t.ppf(u,10)),
 't5':(lambda z: stats.t.logpdf(z,5), lambda u: stats.t.ppf(u,5)),
 't3':(lambda z: stats.t.logpdf(z,3), lambda u: stats.t.ppf(u,3)),
}
for name,(lp,pp) in shapes.items():
    Q=[]
    for x in blocks[:100]:
        d,par,H=predictive(x,lp,pp,N=2000)
        Q.append(np.quantile(d,[0.9,0.95,0.99]))
    Q=np.array(Q)
    print(name, 'median q90/q95/q99 ratio to block scale:', np.round(np.median(Q/np.array([np.median(np.abs(blocks[i]-np.median(blocks[i])))*1.4826 for i in range(100)])[:,None],axis=0),3))
EOF
cd /workspace && time python3 work/explore3.py
```

## [14] tool


real	1m26.907s
user	1m26.458s
sys	0m0.797s

normal median q90/q95/q99 ratio to block scale: [2.185 2.658 3.653]
t10 median q90/q95/q99 ratio to block scale: [2.205 2.659 4.01 ]
t5 median q90/q95/q99 ratio to block scale: [2.19  2.742 4.257]
t3 median q90/q95/q99 ratio to block scale: [2.135 2.814 4.926]


## [15] assistant

**[reasoning]**

> rt1.1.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

Shape choice barely affects q90/q95 but moves q99 by ~35% (3.65 vs 4.93 MAD units). At τ=0.99 the loss is 99:1 asymmetric, so tail heaviness matters a lot. Let me build a proper library: shape families, per-block Laplace posteriors, predictive sampling, and a scoring function.





**tool call: bash**

```
cat > /workspace/work/est.py <<'EOF'
import numpy as np, pandas as pd
from scipy import stats, optimize, special

# ---------------- data ----------------
def load(path='/workspace/data/blocks.csv'):
    df=pd.read_csv(path)
    blocks=[(b,v.values) for b,v in df.groupby('block')]
    return blocks

def parse_m(path='/workspace/data/task.txt'):
    import re
    txt=open(path).read()
    return {int(b):int(m) for b,m in re.findall(r'Block (\d+) \(population size m = (\d+)\)', txt)}

# ---------------- shape families ----------------
class Shape:
    """two-piece t: params = (log(nu-1.5), a) ; a = log(s_R/s_L), s_R s_L = 1.
       Standardized: median 0, MAD 1."""
    def __init__(self, lognu, a):
        self.lognu=lognu; self.a=a
    @property
    def nu(self): return 1.5+np.exp(self.lognu)
    def _s(self):
        return np.exp(-self.a/2), np.exp(self.a/2)
    def _mad(self):
        sL,sR=self._s(); nu=self.nu
        # solve T(z/sR)=0.75
        u=stats.t.ppf(0.75,nu)
        return sR*u if u>0 else sL*u
    def logpdf(self,z):
        z=np.asarray(z,float); sL,sR=self._s(); nu=self.nu; mad=self._mad()
        zz=z*mad; out=np.empty_like(zz)
        pos=zz>=0
        out[pos]=stats.t.logpdf(zz[pos]/sR,nu)-np.log(sR)+np.log(mad)
        out[~pos]=stats.t.logpdf(zz[~pos]/sL,nu)-np.log(sL)+np.log(mad)
        return out
    def cdf(self,z):
        z=np.asarray(z,float); sL,sR=self._s(); nu=self.nu; mad=self._mad()
        zz=z*mad; out=np.empty_like(zz); pos=zz>=0
        out[pos]=stats.t.cdf(zz[pos]/sR,nu)
        out[~pos]=stats.t.cdf(zz[~pos]/sL,nu)
        return out
    def ppf(self,u):
        u=np.atleast_1d(np.asarray(u,float)); sL,sR=self._s(); nu=self.nu; mad=self._mad()
        w=stats.t.ppf(u,nu); out=np.where(u>0.5,sR*w,sL*w)/mad
        return out
    def rvs(self,size,rng):
        w=rng.standard_t(self.nu,size=size); sL,sR=self._s()
        return np.where(w>0,sR*w,sL*w)/self._mad()

def normal_shape():
    return Shape(np.log(1e6),0.0)

# ---------------- per block fit ----------------
def fit_block(x, shape, prior_sd=None):
    logpdf=shape.logpdf
    def neg(par):
        mu,ls=par; s=np.exp(ls)
        return -np.sum(logpdf((x-mu)/s)-ls)
    med=np.median(x); iqr=(np.percentile(x,75)-np.percentile(x,25))/1.349
    mad=np.median(np.abs(x-med))*1.4826; sd=np.std(x)
    cands=[(med,iqr),(med,mad),(np.mean(x),sd),(med,sd)]
    best=None
    for mu0,s0 in cands:
        if not np.isfinite(s0) or s0<=0: continue
        r=optimize.minimize(neg,[mu0,np.log(s0)],method='Nelder-Mead',
                            options=dict(xatol=1e-9,fatol=1e-12,maxiter=5000))
        if best is None or r.fun<best.fun: best=r
    par=best.x; f0=best.fun
    h=1e-4; H=np.zeros((2,2))
    for a in range(2):
        for b in range(2):
            e1=np.zeros(2); e2=np.zeros(2); e1[a]=h; e2[b]=h
            H[a,b]=(neg(par+e1+e2)-neg(par+e1-e2)-neg(par-e1+e2)+neg(par-e1-e2))/(4*h*h)
    H=(H+H.T)/2
    # ensure PD
    ev=np.linalg.eigvalsh(H)
    if ev.min()<1e-8: H=H+(1e-8-ev.min())*np.eye(2)
    return par,H,-f0

def block_evidence(x, shape, laplace=True):
    par,H,ll=fit_block(x,shape)
    if not laplace: return ll,par,H
    sign,logdet=np.linalg.slogdet(H)
    return ll-0.5*logdet+np.log(2*np.pi), par, H

def predictive_sample(x, shape, rng, N=4000, mu_sd_extra=0.0):
    par,H,ll=fit_block(x,shape)
    C=np.linalg.inv(H); C=(C+C.T)/2
    L=np.linalg.cholesky(C+1e-14*np.eye(2))
    d=(L@rng.standard_normal((2,N))).T
    mus=par[0]+d[:,0]; sig=np.exp(par[1]+d[:,1])
    z=shape.rvs(N,rng)
    return mus+sig*z

# ---------------- scoring ----------------
def pinball_excess(pop, qhat, tau):
    pop=np.sort(pop)
    def loss(q):
        d=pop-q
        return np.mean(np.where(d>=0, tau*d, (tau-1)*d))
    best=loss(np.quantile(pop,tau))
    return loss(qhat)-best
EOF
cd /workspace && python3 -c "
import sys; sys.path.insert(0,'work')
import est, numpy as np
b=est.load(); m=est.parse_m(); print(len(b), len(m), b[0][1])
sh=est.normal_shape(); print(est.block_evidence(b[0][1],sh)[0])
"
```

## [16] tool

100 100 [[ 1.       0.4199 ]
 [ 1.      -0.05856]
 [ 1.       0.3091 ]
 [ 1.      -0.2301 ]
 [ 1.      -0.2406 ]
 [ 1.      -0.1926 ]
 [ 1.       0.6063 ]
 [ 1.       0.293  ]
 [ 1.       0.2182 ]
 [ 1.       0.1933 ]]
-15.831756130784104


## [17] assistant

**[reasoning]**

> rt1.1.MGoqGa5GqdAb8Xim39rcq+bHYzJ18KS9p5hNkXjshDbCpsakGqCDUqLgJfJK+lzIKzr44nFMeph/Q6oyBGW5eSc1UApwcGCLxlmcQublhakwkEAtvxWvt7zeXr6V3ilQ9OfGhL1MDKE6cq0Wjp36zBWv8moMeygHrdUpbxIw8JlJYxUnijAhJDL7jl0xu5/1g7TzjRRUX8YpsUgqR5kHYnbunR+iSC4dR5wivs45WYcIsjY8cQPHqSrDD7U70LpnZB6WrnEAfPqJTzE0RkpbgmJodmQymua3HMkv7DLrHf7e6SQjX7KPdGBJnTSuytdhvSWDwuJ4FzUCxo9wMgwdLLrnjWO4JBC+Cxr6XaM2n26/dcLiR1ejizSHhdUhHL5SF5TWyWZhx9ibUdIuaHCPcY/y+J/YEe6QiYZoZEmfdy5jmcDfvkr/TJGUcXXqGnbM8R5x5Vjr6KfZ4Av0VDHpxzWBW6yiFcN9RnipFodlcilqAlZRsVJA/SfOxsjgjdcJuNekvJtECtSC9WLrMlNM5v7gouYbV71Af7PHhAs4PQKfawj7uoQjdCFI4lC1hnVuhCcTkHx6hVqx+EwxexvQm4ax1zUYSzwh98qPfoj3gUAVaWVg6P+j52SHQAUmzDpi6Nef91ZY4TaSlZewdGNcluBsLwSiBqZxDf49fACmv3tyXjCLRL69IL4Htt1U/laEWdM/jm1BB5csQ+rno7M7HnMTuxYmwg7wR2Czh3EkDUlNONbf/PU9wPYq2fuc18sAHax/pbgMc11RLaF/SpmvlxQm71GHgj9baejgVvYZSQfOqGNPrlXswkAqqAqu7QBEGZjissMtbw7cgJu2qYqMJ3TaNfNjgqqubDDEZDZwnEr5DIOhudfbEl1wpsoh22GsHgo9bZgmdVtQPy6MNjcgS3WJ2qb7ZoJCMN2kXk85DGaIM6ZnI1j+pv/mC3mVarli9ewa3JG17J+asZWB6dkYDzF3lfJ2wd6Vs7fiHbMd4Xu76JrU2cTQoxvzeeGTtJW+hBUUxHdl3mJfAWbtO5W3nnZCKqDsP9EUtmgI9oPWktXJD3xBYsn7fxfeojK11BqEQxrfqk8k2P3aEGoekcacPXGLLW+heIHMZYDHzlwWbuG+K3flpsB3LLXHG4gPRu0nizy6SMFmVoL6wAh0NXol5zLeMg==

The library works. Now let me fit a hierarchical mixture over a grid of shape classes (EM on the per-block Laplace evidences) to learn how heavy the tails are across the 100 blocks.



**tool call: bash**

```
cat > /workspace/work/mix_fit.py <<'EOF'
import sys; sys.path.insert(0,'/workspace/work')
import numpy as np, est, itertools, json
blocks=est.load(); X=[x for b,x in blocks]

NUS=[2.5,4,8,20,1e6]; AS=[0.0]
grid=[est.Shape(np.log(nu-1.5),a) for nu in NUS for a in AS]
K=len(grid)
E=np.zeros((len(X),K))
for i,x in enumerate(X):
    for k,sh in enumerate(grid):
        E[i,k]=est.block_evidence(x,sh)[0]
w=np.ones(K)/K
for it in range(200):
    logp=np.log(w+1e-300)[None,:]+E
    mx=logp.max(1,keepdims=True)
    r=np.exp(logp-mx); r/=r.sum(1,keepdims=True)
    wn=r.mean(0)
    if np.max(np.abs(wn-w))<1e-10: w=wn; break
    w=wn
print('weights',dict(zip([f'nu={n}' for n in NUS],np.round(w,3))))
print('ELBO-ish total evidence', np.round(np.sum(np.log(np.exp(logp).sum(1))+mx[:,0]),2))
np.save('/workspace/work/resp.npy',r); np.save('/workspace/work/E.npy',E)
print('per-block posterior mean of nu class (index):')
idx=(r*np.arange(K)).sum(1)
print(np.round(np.sort(idx),2))
print('blocks with heavy class (>50% on nu<=4):',np.where(r[:,:2].sum(1)>0.5)[0]+1)
EOF
cd /workspace && time python3 work/mix_fit.py
```

## [18] tool


real	2m7.103s
user	2m7.335s
sys	0m0.105s

weights {'nu=2.5': np.float64(0.256), 'nu=4': np.float64(0.0), 'nu=8': np.float64(0.0), 'nu=20': np.float64(0.0), 'nu=1000000.0': np.float64(0.744)}
ELBO-ish total evidence -18330.81
per-block posterior mean of nu class (index):
[0.   0.   0.   0.   0.   0.   0.   0.01 0.02 0.14 0.23 0.39 0.45 0.5
 0.7  1.09 1.39 1.43 1.52 1.55 1.56 1.63 1.66 1.82 1.93 1.94 2.32 2.43
 2.5  2.52 2.71 2.95 3.24 3.27 3.37 3.61 3.62 3.63 3.64 3.66 3.67 3.69
 3.71 3.71 3.79 3.84 3.85 3.85 3.85 3.87 3.87 3.88 3.9  3.9  3.9  3.91
 3.91 3.91 3.91 3.91 3.92 3.92 3.93 3.93 3.93 3.93 3.93 3.93 3.93 3.93
 3.94 3.94 3.94 3.94 3.94 3.94 3.94 3.94 3.94 3.94 3.94 3.94 3.94 3.94
 3.94 3.94 3.94 3.94 3.94 3.94 3.94 3.94 3.94 3.94 3.94 3.94 3.94 3.94
 3.94 3.94]
blocks with heavy class (>50% on nu<=4): [ 2  3  8 12 13 16 17 20 22 23 26 29 31 32 37 41 42 45 46 47 52 63 72 88
 95 97]


## [19] assistant

**[reasoning]**

> rt1.1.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

The mixture splits blocks into ~25% very heavy-tailed and ~75% near-normal. Before trusting it, I need to validate the whole pipeline by simulation. First, let me speed up the per-block fit (the MAD was being recomputed on every likelihood call).





**tool call: bash**

```
cd /workspace && python3 - <<'EOF'
import re
p='/workspace/work/est.py'
s=open(p).read()
s=s.replace("""    def __init__(self, lognu, a):
        self.lognu=lognu; self.a=a""","""    def __init__(self, lognu, a):
        self.lognu=lognu; self.a=a
        self._madc=None""")
s=s.replace("""    def _mad(self):
        sL,sR=self._s(); nu=self.nu""","""    def _mad(self):
        if self._madc is not None: return self._madc
        sL,sR=self._s(); nu=self.nu""")
s=s.replace("""        return sR*u if u>0 else sL*u""","""        self._madc = sR*u if u>0 else sL*u
        return self._madc""")
open(p,'w').write(s)
EOF
cd /workspace && python3 -c "
import sys,time; sys.path.insert(0,'work'); import est,numpy as np
b=est.load(); sh=est.Shape(np.log(1),0.0)
t=time.time()
for i in range(20): est.fit_block(b[i][1],sh)
print('per fit',(time.time()-t)/20)
"
```

## [20] tool

per fit 0.1887061595916748


## [21] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace && python3 - <<'EOF'
p='/workspace/work/est.py'
s=open(p).read()
old=s[s.index("def fit_block"):s.index("def block_evidence")]
new='''def fit_block(x, shape, prior_sd=None):
    logpdf=shape.logpdf
    def neg(par):
        mu,ls=par; s=np.exp(ls)
        return -np.sum(logpdf((x-mu)/s)-ls)
    med=np.median(x); iqr=(np.percentile(x,75)-np.percentile(x,25))/1.349
    mad=np.median(np.abs(x-med))*1.4826; sd=np.std(x)
    cands=[(med,iqr if iqr>0 else sd),(med,mad if mad>0 else sd),(np.mean(x),sd)]
    best=None
    for mu0,s0 in cands:
        if not np.isfinite(s0) or s0<=0: continue
        r=optimize.minimize(neg,[mu0,np.log(s0)],method='BFGS',
                            options=dict(gtol=1e-9,maxiter=500))
        if not np.isfinite(r.fun): continue
        if best is None or r.fun<best.fun: best=r
    par=best.x; f0=best.fun
    h=1e-4; H=np.zeros((2,2))
    for a in range(2):
        for b in range(2):
            e1=np.zeros(2); e2=np.zeros(2); e1[a]=h; e2[b]=h
            H[a,b]=(neg(par+e1+e2)-neg(par+e1-e2)-neg(par-e1+e2)+neg(par-e1-e2))/(4*h*h)
    H=(H+H.T)/2
    ev=np.linalg.eigvalsh(H)
    if ev.min()<1e-8: H=H+(1e-8-ev.min())*np.eye(2)
    return par,H,-f0

'''
s=s.replace(old,new)
open(p,'w').write(s)
EOF
cd /workspace && python3 -c "
import sys,time; sys.path.insert(0,'work'); import est,numpy as np
b=est.load(); sh=est.Shape(np.log(1),0.0)
t=time.time()
for i in range(20): est.fit_block(b[i][1],sh)
print('per fit',(time.time()-t)/20)
# check consistency vs fine NM
from scipy import optimize,stats
x=b[0][1]
def neg(par):
    mu,ls=par; s=np.exp(ls); return -np.sum(sh.logpdf((x-mu)/s)-ls)
r=optimize.minimize(neg,[np.median(x),np.log(np.std(x))],method='Nelder-Mead',options=dict(xatol=1e-10,fatol=1e-12,maxiter=20000))
print('BFGS',est.fit_block(x,sh)[2],'NM',-r.fun)
"
```

## [22] tool

per fit 0.0770824670791626
BFGS -16.209897407818634 NM -16.20989740781863


## [23] assistant

**[reasoning]**

> rt1.1.WP60BpD2KGxSiOUWFLvkMWG4Lh6OAFmYWNisFgSOSzkxgLFBr4lE8AO2zeaPuIwV62QIFLQdzxak4piqDNxmsqgixNwnL3Z5/7iKETYetreneh5cAN7YPCkYbf+FZwChJ6ERW3VMyyuRbLkxzt4+2vNAMtSLVma1nAnuU71BHt03BhMTiBnHbCTh6Z+nGn5cZ5HRHgB1lsiUjd/NDrcNuSbRZaKBC0b6p+UeLM9i1nCLe+zQbgjUoGkY0S4Ejj8jahBpVx6MtNeO5HjpLgEAiwU8SYTWJsAIu+yCRVInpcT+GcKUNt1CYrKO9mPTeqWIoYtmL1oM3mJNiBExof/TLtjrydVyYrox+vR8rZR1CqUG3h2wwmLZYK9gY9LrE6mW9rDO4fUuZtVTK2TaWKDJSolEITg1A1c6YoEABQQ3LrSwZGUI+OUFqmfsjQxuB9+scYlZ2/1u36EgENX2Whnz0bgqbrsGzufD6D0eYWA+91tUFY0fDU6uogGI8HlQBl6kbS30blwv/bONh9E6yrUypYNFisKr9btEON9faOWFjX4buup5e3PQy8b2NEEImPtpT748mvQNoUF/bPcuFctkTiWlS6P1ugi5HE6j9CYuyj0a1FRxMC0m+4CFdnGIyJL20m838PKwoeKqHtTBzk3Vea9qYLXhDyuaI4GKnaEf9RVTABh1K/nSkk8BZnaOWTloaKfUMovEepU9d0sdUmotuHXK3yKYe63DCGUGCJGA2D/OM28G4CPEDy+v6ue6ktmACJ+Ih9v+xDzu4AurlicNZ9/HDpNf3MBZMBRNBKqJ6zGrsGegBHyQ

**tool call: bash**

```
cd /workspace && python3 - <<'EOF'
p='/workspace/work/est.py'
s=open(p).read()
old=s[s.index("    def logpdf(self,z):"):s.index("    def cdf(self,z):")]
new='''    def logpdf(self,z):
        z=np.asarray(z,float); sL,sR=self._s(); nu=self.nu; mad=self._mad()
        zz=z*mad; pos=zz>=0
        side=np.where(pos,sR,sL)
        w=zz/side
        c=special.gammaln((nu+1)/2)-special.gammaln(nu/2)-0.5*np.log(nu*np.pi)
        return c-np.log(side)-(nu+1)/2*np.log1p(w*w/nu)+np.log(mad)
'''
s=s.replace(old,new)
open(p,'w').write(s)
EOF
cd /workspace && python3 -c "
import sys,time; sys.path.insert(0,'work'); import est,numpy as np
b=est.load(); sh=est.Shape(np.log(1),0.0)
t=time.time()
for i in range(20): est.fit_block(b[i][1],sh)
print('per fit',(time.time()-t)/20, est.block_evidence(b[0][1],sh)[0])
"
```

## [24] tool

per fit 0.019298672676086426 -17.967039663405565


## [25] assistant

**[reasoning]**

> rt1.1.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

Now a simulation harness to compare strategies against known truths. Per-block fits are ~19 ms, so this is feasible.



**tool call: bash**

```
cat > /workspace/work/sim.py <<'EOF'
import sys; sys.path.insert(0,'/workspace/work')
import numpy as np, est
from scipy import stats
rng=np.random.default_rng(12345)

# ---- true population generators (location~0, scale~1) ----
def gen(kind, n):
    if kind=='norm':   return rng.normal(size=n)
    if kind=='t5':     return rng.standard_t(5,size=n)
    if kind=='t3':     return rng.standard_t(3,size=n)
    if kind=='skewnorm': return stats.skewnorm.rvs(4,size=n,random_state=rng)
    if kind=='2piece':
        z=rng.normal(size=n); return np.where(z>0, z*np.exp(0.35), z*np.exp(-0.35))
    if kind=='lognorm': return rng.lognormal(0,0.7,size=n)-np.exp(0.245)
    if kind=='mix':
        k=rng.random(n)<0.8; return np.where(k,rng.normal(size=n),rng.normal(0,5,size=n))
    if kind=='mixt2':
        k=rng.random(n)<0.7; return np.where(k,rng.normal(size=n),rng.standard_t(3,size=n)*2)
    if kind=='skewt':
        z=rng.standard_t(6,size=n); return np.where(z>0,z*1.6,z*0.7)
    raise ValueError(kind)

KINDS=['norm','t5','t3','skewnorm','2piece','lognorm','mix','mixt2','skewt']

# ---- estimators: name -> list of (weight, Shape) ----
def make_est(kind, shapes):
    return [(w,est.Shape(np.log(nu-1.5),a)) for w,nu,a in shapes]

EST={
 'normal': make_est('normal',[(1,1e6,0)]),
 't5':     make_est('t5',[(1,5,0)]),
 't3':     make_est('t3',[(1,3,0)]),
 'mixA':   make_est('mixA',[(0.256,2.5,0),(0.744,1e6,0)]),
 'mixB':   make_est('mixB',[(0.3,3.0,0),(0.3,8.0,0),(0.4,1e6,0)]),
 'skewt4': make_est('sk',[(1,4,0.7)]),
}

def estimate(x, comps, N=3000):
    """returns q90,q95,q99, lo, hi (interval for population 95th pct, independent draws approx)"""
    draws=[]
    for w,sh in comps:
        n=max(10,int(round(N*w)))
        draws.append(est.predictive_sample(x,sh,rng,N=n))
    d=np.concatenate(draws)
    return np.quantile(d,[0.9,0.95,0.99]), np.quantile(d,[0.025,0.975])

def run(nrep=40, kinds=KINDS, ests=list(EST), mrange=(250,592), verbose=True):
    out={e:{k:[] for k in kinds} for e in ests}
    cov={e:{k:[] for k in kinds} for e in ests}
    for kind in kinds:
        for rep in range(nrep):
            m=int(rng.integers(*mrange))
            pop=gen(kind,m)
            idx=rng.choice(m,10,replace=False); x=pop[idx]
            for e in ests:
                q,iv=estimate(x,EST[e])
                qs=np.quantile(pop,[0.9,0.95,0.99])
                ex=[est.pinball_excess(pop,q[i],[0.9,0.95,0.99][i]) for i in range(3)]
                out[e][kind].append(ex)
                cov[e][kind].append((iv[0]<=qs[1]<=iv[1]))
    res={}
    for e in ests:
        res[e]={}
        for k in kinds:
            a=np.array(out[e][k])
            res[e][k]=(a.mean(0).sum(), a.mean(0), np.mean(cov[e][k]))
    return res

if __name__=='__main__':
    import time; t=time.time()
    res=run(nrep=30)
    print('time',round(time.time()-t,1))
    hdr='%-8s'%'est'+''.join('%18s'%k for k in KINDS)
    print(hdr)
    for e in EST:
        print('%-8s'%e+''.join('%7.3f/%4.2f/%4.2f '%(res[e][k][0],res[e][k][1][2],res[e][k][2]) for k in KINDS))
    print('columns: total excess loss / excess at q95 / coverage of q95 interval')
EOF
cd /workspace && time python3 work/sim.py
```

## [26] tool


real	0m42.123s
user	0m42.340s
sys	0m0.119s

time 41.1
est                   norm                t5                t3          skewnorm            2piece           lognorm               mix             mixt2             skewt
normal    0.037/0.01/0.80   0.046/0.01/0.73   0.084/0.02/0.77   0.049/0.01/0.40   0.103/0.03/0.53   0.074/0.03/0.50   0.124/0.05/0.67   0.178/0.03/0.70   0.131/0.05/0.57 
t5        0.041/0.01/0.83   0.046/0.01/0.77   0.070/0.02/0.80   0.046/0.01/0.53   0.097/0.02/0.60   0.070/0.02/0.47   0.081/0.05/0.60   0.074/0.02/0.70   0.138/0.04/0.63 
t3        0.048/0.01/0.87   0.053/0.01/0.87   0.067/0.01/0.83   0.044/0.01/0.67   0.104/0.02/0.63   0.075/0.02/0.53   0.063/0.04/0.60   0.059/0.01/0.77   0.146/0.03/0.60 
mixA      0.038/0.01/0.80   0.044/0.01/0.80   0.076/0.02/0.83   0.044/0.01/0.43   0.096/0.02/0.60   0.070/0.02/0.50   0.102/0.05/0.60   0.146/0.02/0.73   0.121/0.04/0.60 
mixB      0.038/0.01/0.80   0.042/0.01/0.80   0.073/0.01/0.83   0.045/0.01/0.50   0.095/0.02/0.60   0.068/0.02/0.50   0.088/0.05/0.63   0.119/0.02/0.73   0.122/0.04/0.53 
skewt4    0.069/0.02/0.97   0.072/0.02/1.00   0.092/0.02/0.87   0.047/0.01/0.73   0.091/0.02/0.83   0.080/0.02/0.70   0.052/0.02/0.80   0.109/0.01/0.93   0.110/0.03/0.80 
columns: total excess loss / excess at q95 / coverage of q95 interval


## [27] assistant

**[reasoning]**

> rt1.1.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

The Laplace approximation understates scale uncertainty with n=10 (interval coverage ~0.80 even under a correct normal model). Let me replace it with an exact 2-D grid posterior, and add the finite-population order-statistic step for the interval.



**tool call: bash**

```
cd /workspace && cat >> work/est.py <<'EOF'

# ---------------- exact-ish posterior on a grid ----------------
def post_grid(x, shape, ng=61, spread=4.5):
    par,H,ll=fit_block(x,shape)
    C=np.linalg.inv(H); C=(C+C.T)/2
    sd=np.sqrt(np.clip(np.diag(C),1e-12,None))
    mus=np.linspace(par[0]-spread*sd[0], par[0]+spread*sd[0], ng)
    lss=np.linspace(par[1]-spread*sd[1], par[1]+spread*sd[1], ng)
    MU,LS=np.meshgrid(mus,lss,indexing='ij')
    S=np.exp(LS)
    Z=(x[None,None,:]-MU[:,:,None])/S[:,:,None]
    lp=np.sum(shape.logpdf(Z)-LS[:,:,None],axis=2)
    lp-=lp.max(); P=np.exp(lp); P/=P.sum()
    dmu=mus[1]-mus[0]; dls=lss[1]-lss[0]
    return MUSES:=None
EOF
python3 - <<'EOF'
p='/workspace/work/est.py'
s=open(p).read()
s=s.replace("""    dmu=mus[1]-mus[0]; dls=lss[1]-lss[0]
    return MUSES:=None""","""    dmu=mus[1]-mus[0]; dls=lss[1]-lss[0]
    return mus,lss,P,dmu,dls""")
open(p,'w').write(s)
EOF
cd /workspace && python3 -c "
import sys; sys.path.insert(0,'work'); import est,numpy as np
b=est.load(); sh=est.normal_shape()
mus,lss,P,dmu,dls=est.post_grid(b[0][1],sh)
print(P.shape, P.sum()*dmu*dls, np.exp(lss[P.sum(0).argmax()]))
"
```

## [28] tool

Traceback (most recent call last):
  File "<string>", line 4, in <module>
  File "/workspace/work/est.py", line 117, in post_grid
    Z=(x[None,None,:]-MU[:,:,None])/S[:,:,None]
       ~~~~~~~~~~~~~~^~~~~~~~~~~~~
ValueError: operands could not be broadcast together with shapes (1,1,10,2) (61,61,1) 



## [29] assistant

**[reasoning]**

> rt1.1.o3PDZQLal/KE5i1iAJMITuiB8s3kqHmkHxSeHtXKnw3XJ4RUT2pL/Vkt659H5/a67roBbzHePJnTzuNngf9qzDrzg//P9eFgAqTv7rhq1JqtRhgSWPvzkUzl2V/Li/pftf01FZ72BdMh1TSrLveJNDdhaqP83aJKdAeVeqiIDh1g/axXh3GYGGzHaIwO0pTGOx0jVBBRyZ64mJ8Ra8Ku597XxXAlkQd8Zt0SnATodkMkjQ0g1ZUKfal/qR+8Ll2ldJBmJszRF8Db7ANqMmZW0NKnwBTZ2zky3+EuKW64gMUgxTsxem1CsPY9R1rZikM273LsOW+B6NLYen1sBkc78l9MfaZDh+KHU9gUWnvZ9ilb9ZzAQ1BSR+iiZQjNN5BjAIai9kgKfC8itvp7uW0QwHoJMiIIuLEhgoEgjTpIpv8DCt4Ds2h98Oo+lZLS7y2WBEwiMzYrnogO1++Fk5dGovQljDhuoNaH069jY9m+LS1wnjaCRU8WG43zlI2L067mWxsoozo/BM62CMkiiP88EOvL+9E20zh6oaw=

**tool call: bash**

```
cd /workspace && python3 - <<'EOF'
p='/workspace/work/est.py'
s=open(p).read()
s=s.replace("blocks=[(b,v.values) for b,v in df.groupby('block')]","blocks=[(b,v['x'].values) for b,v in df.groupby('block')]")
s=s.replace("""    MU,LS=np.meshgrid(mus,lss,indexing='ij')
    S=np.exp(LS)
    Z=(x[None,None,:]-MU[:,:,None])/S[:,:,None]""","""    MU,LS=np.meshgrid(mus,lss,indexing='ij')
    S=np.exp(LS)
    x=np.asarray(x,float).ravel()
    Z=(x[None,None,:]-MU[:,:,None])/S[:,:,None]""")
open(p,'w').write(s)
EOF
cd /workspace && python3 -c "
import sys,time; sys.path.insert(0,'work'); import est,numpy as np
b=est.load(); sh=est.normal_shape(); print(b[0][1])
t=time.time()
for i in range(20): mus,lss,P,dmu,dls=est.post_grid(b[i][1],sh)
print('grid time',(time.time()-t)/20, 'mass', P.sum()*dmu*dls)
"
```

## [30] tool

[ 0.4199  -0.05856  0.3091  -0.2301  -0.2406  -0.1926   0.6063   0.293
  0.2182   0.1933 ]
grid time 0.01709702014923096 mass 0.038389858953952485


## [31] assistant

**[reasoning]**

> rt1.1.Rt5D/DuFWmxJiBKprMqOy9mNbgPLIvXjhhvu8FDPdR5An/X3WoaOLohI95mRtNcrwSlBhKSh6dGIl36tW9aR/z1ZRs+pZQjJNZBB2Lklpd7htRGphpuDaMaGqOD8wPMB7hrygjkjnDVN5hkvIDm+1dpZVwr2PV5ZGADsSju0tHp66RUopm69hogstVQd3HuvSyN+CpdHO2Xwi2Inv65ebuT5RXMZWZuskGeVoepwsy02qdFbdnsAkyEY1Ljf7LgjUtGrVNZMj6vRtPfvCJpcoK1g618nnbaGSl35nzJxoGNItnQLnQml3XSesPuHhI0KppiOKElSR58woYhYB2GlKHQ+2Rkc2xpWtmKcWvQiS7an8MKgSlAxy7LFgmNue6OziElj+9UYSUqu6a+plBmsHD13iQn90yb+FjU4SReKWGERJX5AtiqHCRlCJ3tIHp1uCO1ijnJcvVz/p+6/uWGvv0RliaGDrCjtnJbEP2K1IWhrhzBIG/PCiAt3n99dQ58APs98veEd8o0+RrH+ODDUtr3FRwCcN85HJ1wXMV8RHOR/y7CNs808H0tZT8QJfxAhZsUFEugn3MmfsdyVmYjzklVsgZI7cPWY5Kig9sCviZUFe45JftgCIE2ua6PCTmUKVT6L9QIRLyEkAar92Herx51M5oXQrjrlJJ64ny5u/4sLSE7FuBOW2RScdHdDY/9/EKms6MDCTDmlqh8z6T3jDCng+uHkltMv+eA7pT8pg6QohxB8fjfARwCovyPHoBnZcjSWcMZol1cGw3XeAOVbG7JZ953i/Slfm3ZgkUI2g4DgGb6GUUElAeSoePQnSvvIi3Ng7d9pUf4BD0zOoA6N4Med3Dk1LW+VPCxx+8Xo5NM8nrL3BOPFZNoILFQDCdloBzmRpDFUTqGQVJ5sxIG4EMekI2xHpCh1P88cGYuofxi30uxBAEzi89KgZbZMg6rG28MF+aRY1x8m3lj/P+yg33oJp2fq3z9adg983NMKYUeoPUoDOzP1dfx0Uc4ke3qG3EMEzgA9I/pFDGE9jzMnk3xfs2G26VLjNeg3xcxLhaMc6mylgrmkullfADQwX8DQtyjU9JtmB2C+16tmYwSZEGFAC3SglaffMxpT2cU0VDaT30TPTEY1Ptf6yXs+PG35lU4qlgyrq78g+NFZ1HZQlz0Q6PjtPKqjzl5xaU5tsS4vbhuDntn1BSYO5Bo9tJNVJdbViRWlOp9iy7yx8HMs2oOchJ30iWWdywH8L+Xnwp7xQXY3XAUCQGuGuFgKBrzI0Ut5FzBeH01aRWB4tZhFvULbt8LB3hsprWp5wEN+EIH6YSNWUtAWR7BGojeXXkqPLTbe7astWg0IFICLa1HYHJYuFJ+VjBtydYmNv8i8UGSAKb71Y451Kxos+XzAoawTH7kXcxxzUSh6S+1A2kFQ3un1Rj/kLXeFCpfFX9qOyLDSnaP+DBAELSXblZ7FyesFompqYU7IgpMD3SA72YvJLaCCkkAsQELlIzSoib8Q82PPv2CCeAx7GRepZVgkb7/XV8p1LapYulYqQhIEwavemsxkbBQQlb9gEo4X4KptCj9/XdYNsT5u4lYpRIE14E/RsCRe0rmrHtOys7KogMgbE/mj30yBOMUDilI7pk4+QdNONVS4JMB3mpsUICkWK+JkiFU3hZqxhzk1NKqybbQbdi2HDSqjXNha7D2PVn5lQ+hV

**tool call: bash**

```
cd /workspace && python3 - <<'EOF'
p='/workspace/work/est.py'
s=open(p).read()
old=s[s.index("def predictive_sample"):s.index("# ---------------- scoring")]
new='''def predictive_sample(x, shape, rng, N=4000, m=None, beta_step=False):
    mus,lss,P,dmu,dls=post_grid(x,shape)
    MU=np.repeat(mus,len(lss)); LS=np.tile(lss,len(mus))
    idx=rng.choice(P.size,size=N,p=P.ravel())
    mu=MU[idx]; sig=np.exp(LS[idx])
    if beta_step and m is not None:
        k=np.clip(np.round(0.95*m),1,m); u=rng.beta(k,m+1-k,size=N)
        z=shape.ppf(u)
    else:
        z=shape.rvs(N,rng)
    return mu+sig*z

def mixture_predictive(x, comps, rng, N=4000, m=None, beta_step=False):
    ds=[]
    for w,sh in comps:
        n=max(20,int(round(N*w)))
        ds.append(predictive_sample(x,sh,rng,N=n,m=m,beta_step=beta_step))
    return np.concatenate(ds)

def pinball_excess_pop(pop, qhat, tau):
    pop=np.sort(pop)
    def loss(q):
        d=pop-q
        return np.mean(np.where(d>=0, tau*d, (tau-1)*d))
    return loss(qhat)-loss(np.quantile(pop,tau))

'''
s=s.replace(old,new)
open(p,'w').write(s)
EOF
cd /workspace && python3 -c "
import sys; sys.path.insert(0,'work'); import est,numpy as np
b=est.load(); rng=np.random.default_rng(0); sh=est.normal_shape()
d=est.predictive_sample(b[0][1],sh,rng,m=427,beta_step=True)
print(np.quantile(d,[0.025,.5,.9,.95,.975,.99]).round(3))
d2=est.predictive_sample(b[0][1],sh,rng,m=427,beta_step=False)
print(np.quantile(d2,[0.025,.5,.9,.95,.975,.99]).round(3))
"
```

## [32] tool

[0.392 0.63  0.885 0.977 1.067 1.183]
[-0.565  0.144  0.573  0.717  0.853  0.992]


## [33] assistant

**[reasoning]**

> rt1.1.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

The beta step targets the population quantile's posterior (right for the interval), not the loss-minimizing point estimate. Let me restructure the simulation to separate these and re-evaluate with the exact grid posterior.



**tool call: bash**

```
cat > /workspace/work/sim2.py <<'EOF'
import sys; sys.path.insert(0,'/workspace/work')
import numpy as np, est
from scipy import stats

def gen(kind, n, rng):
    if kind=='norm':   return rng.normal(size=n)
    if kind=='t5':     return rng.standard_t(5,size=n)
    if kind=='t3':     return rng.standard_t(3,size=n)
    if kind=='skewnorm': return stats.skewnorm.rvs(4,size=n,random_state=rng)
    if kind=='2piece':
        z=rng.normal(size=n); return np.where(z>0, z*np.exp(0.35), z*np.exp(-0.35))
    if kind=='lognorm': return rng.lognormal(0,0.7,size=n)-np.exp(0.245)
    if kind=='mix':
        k=rng.random(n)<0.8; return np.where(k,rng.normal(size=n),rng.normal(0,5,size=n))
    if kind=='mixt2':
        k=rng.random(n)<0.7; return np.where(k,rng.normal(size=n),rng.standard_t(3,size=n)*2)
    if kind=='skewt':
        z=rng.standard_t(6,size=n); return np.where(z>0,z*1.6,z*0.7)
    raise ValueError(kind)
KINDS=['norm','t5','t3','skewnorm','2piece','lognorm','mix','mixt2','skewt']

SHAPES={}
def S(nu,a=0.0):
    key=(round(np.log(nu-1.5),6),round(a,6))
    if key not in SHAPES: SHAPES[key]=est.Shape(key[0],key[1])
    return SHAPES[key]
EST={
 'normal':[(1,S(1e6))],
 't5':[(1,S(5))],
 't3':[(1,S(3))],
 'mixA':[(0.256,S(2.5)),(0.744,S(1e6))],
 'mixB':[(0.3,S(3)),(0.3,S(8)),(0.4,S(1e6))],
 'skewt4':[(1,S(4,0.7))],
 'skewt8':[(1,S(8,0.5))],
}
TAUS=[0.9,0.95,0.99]

def run(kinds=KINDS, ests=EST, nrep=30, seed=7, hedge=1.0, beta_iv=True, mixknown=True, N=3000):
    rng=np.random.default_rng(seed)
    loss={e:{k:np.zeros(3) for k in kinds} for e in ests}
    cov={e:{k:0 for k in kinds} for e in ests}
    for kind in kinds:
        for rep in range(nrep):
            m=int(rng.integers(250,593)); pop=gen(kind,m,rng)
            idx=rng.choice(m,10,replace=False); x=pop[idx]
            qs=np.quantile(pop,TAUS)
            for e in ests:
                d=est.mixture_predictive(x,EST[e],rng,N=N)
                if mixknown:
                    w=10/m; dd=np.concatenate([x, d])
                    # quantile of mixture: solve numerically
                    qq=[]
                    for t in TAUS:
                        lo,hi=dd.min()-1,dd.max()+1
                        for _ in range(60):
                            mid=(lo+hi)/2
                            cdf=w*np.mean(x<=mid)+(1-w)*np.mean(d<=mid)
                            if cdf<t: lo=mid
                            else: hi=mid
                        qq.append((lo+hi)/2)
                    qq=np.array(qq)
                else:
                    qq=np.quantile(d,TAUS)
                qq=np.where(np.arange(3)==2, qq*hedge + (1-hedge)*np.median(d), qq)
                for i,t in enumerate(TAUS):
                    loss[e][kind][i]+=est.pinball_excess_pop(pop,qq[i],t)/nrep
                di=est.mixture_predictive(x,EST[e],rng,N=N,m=m,beta_step=True) if beta_iv else d
                lo,hi=np.quantile(di,[0.025,0.975])
                cov[e][kind]+= (lo<=qs[1]<=hi)/nrep
    return loss,cov

if __name__=='__main__':
    import time; t=time.time()
    loss,cov=run(nrep=25)
    print('time',round(time.time()-t,1))
    for e in EST:
        tot=sum(loss[e][k].sum() for k in KINDS)/len(KINDS)
        print('%-8s mean-total %.4f  '%(e,tot)+' '.join('%s:%.3f(q99 %.3f,cov %.2f)'%(k,loss[e][k].sum(),loss[e][k][2],cov[e][k]) for k in KINDS))
EOF
cd /workspace && time python3 work/sim2.py
```

## [34] tool


real	1m40.093s
user	1m37.930s
sys	0m2.464s

time 99.1
normal   mean-total 0.0841  norm:0.029(q99 0.004,cov 0.96) t5:0.074(q99 0.011,cov 0.80) t3:0.073(q99 0.015,cov 0.84) skewnorm:0.021(q99 0.005,cov 0.92) 2piece:0.113(q99 0.022,cov 0.72) lognorm:0.138(q99 0.046,cov 0.52) mix:0.107(q99 0.041,cov 0.72) mixt2:0.098(q99 0.022,cov 0.72) skewt:0.103(q99 0.029,cov 0.76)
t5       mean-total 0.0695  norm:0.034(q99 0.008,cov 0.96) t5:0.051(q99 0.008,cov 0.92) t3:0.053(q99 0.010,cov 0.88) skewnorm:0.021(q99 0.004,cov 0.96) 2piece:0.121(q99 0.020,cov 0.88) lognorm:0.114(q99 0.037,cov 0.72) mix:0.079(q99 0.038,cov 0.88) mixt2:0.055(q99 0.016,cov 0.88) skewt:0.096(q99 0.021,cov 0.84)
t3       mean-total 0.0680  norm:0.045(q99 0.014,cov 0.96) t5:0.052(q99 0.011,cov 0.96) t3:0.051(q99 0.010,cov 0.92) skewnorm:0.023(q99 0.005,cov 1.00) 2piece:0.126(q99 0.021,cov 0.88) lognorm:0.111(q99 0.030,cov 0.76) mix:0.061(q99 0.028,cov 0.96) mixt2:0.048(q99 0.012,cov 0.96) skewt:0.095(q99 0.016,cov 0.88)
mixA     mean-total 0.0786  norm:0.031(q99 0.006,cov 0.96) t5:0.068(q99 0.009,cov 0.92) t3:0.066(q99 0.013,cov 0.92) skewnorm:0.020(q99 0.004,cov 0.96) 2piece:0.112(q99 0.021,cov 0.84) lognorm:0.130(q99 0.043,cov 0.76) mix:0.094(q99 0.036,cov 0.84) mixt2:0.084(q99 0.018,cov 0.84) skewt:0.100(q99 0.025,cov 0.80)
mixB     mean-total 0.0744  norm:0.032(q99 0.007,cov 0.96) t5:0.063(q99 0.009,cov 0.92) t3:0.063(q99 0.011,cov 0.92) skewnorm:0.020(q99 0.004,cov 0.96) 2piece:0.115(q99 0.021,cov 0.80) lognorm:0.123(q99 0.040,cov 0.72) mix:0.083(q99 0.034,cov 0.88) mixt2:0.073(q99 0.016,cov 0.88) skewt:0.097(q99 0.022,cov 0.84)
skewt4   mean-total 0.0880  norm:0.065(q99 0.021,cov 0.96) t5:0.092(q99 0.019,cov 0.96) t3:0.087(q99 0.013,cov 0.92) skewnorm:0.027(q99 0.008,cov 1.00) 2piece:0.120(q99 0.021,cov 0.88) lognorm:0.090(q99 0.025,cov 0.80) mix:0.122(q99 0.025,cov 0.92) mixt2:0.101(q99 0.016,cov 0.92) skewt:0.089(q99 0.014,cov 0.88)
skewt8   mean-total 0.0780  norm:0.044(q99 0.011,cov 0.96) t5:0.070(q99 0.012,cov 0.96) t3:0.067(q99 0.009,cov 0.88) skewnorm:0.020(q99 0.005,cov 0.92) 2piece:0.109(q99 0.018,cov 0.84) lognorm:0.103(q99 0.032,cov 0.76) mix:0.117(q99 0.026,cov 0.88) mixt2:0.100(q99 0.016,cov 0.92) skewt:0.073(q99 0.014,cov 0.92)


## [35] assistant

**[reasoning]**

> rt1.1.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

Coverage is much better with the exact posterior. Losses are dominated by q99, and skewed truths hurt symmetric estimators. To choose the shape prior sensibly, let me calibrate which truth families match the observed data, using scale-free per-block statistics.





**tool call: bash**

```
cat > /workspace/work/calib.py <<'EOF'
import sys; sys.path.insert(0,'/workspace/work')
import numpy as np, est
from scipy import stats
from sim2 import gen, KINDS
rng=np.random.default_rng(99)
blocks=est.load(); X=[x for b,x in blocks]
def stats_of(x):
    med=np.median(x); mad=np.median(np.abs(x-med))*1.4826
    if mad<=0: mad=np.std(x)
    q=np.percentile(x,[10,50,90])
    return [(x.max()-med)/mad, (x.min()-med)/mad, (x.max()-x.min())/mad, (q[2]-q[1])/max(q[1]-q[0],1e-12)]
obs=np.array([stats_of(x) for x in X])
qs=[10,25,50,75,90]
print('observed (Tmax, Tmin, range, right/left spread) quantiles across 100 blocks:')
print(np.round(np.percentile(obs,qs,axis=0),2))
for kind in KINDS:
    sim=[]
    for i in range(100):
        m=int(rng.integers(250,593)); pop=gen(kind,m,rng)
        x=rng.choice(pop,10,replace=False); sim.append(stats_of(x))
    sim=np.array(sim)
    print('%-9s'%kind, np.round(np.percentile(sim,qs,axis=0),2).tolist())
EOF
cd /workspace && python3 work/calib.py
```

## [36] tool

observed (Tmax, Tmin, range, right/left spread) quantiles across 100 blocks:
[[ 0.94 -3.9   2.21  0.45]
 [ 1.23 -2.55  2.61  0.62]
 [ 1.86 -1.44  3.49  1.04]
 [ 2.7  -1.06  5.29  1.89]
 [ 4.74 -0.87  8.94  3.14]]
norm      [[0.89, -2.84, 2.17, 0.5], [1.1, -2.15, 2.54, 0.68], [1.49, -1.58, 3.24, 0.91], [1.88, -1.22, 4.4, 1.39], [3.26, -1.0, 5.11, 1.96]]
t5        [[0.92, -3.9, 2.42, 0.45], [1.34, -2.57, 2.92, 0.7], [1.84, -1.66, 3.81, 1.21], [2.62, -1.22, 5.2, 1.66], [4.24, -0.9, 7.47, 2.74]]
t3        [[1.06, -4.37, 2.72, 0.4], [1.44, -2.8, 3.19, 0.61], [1.95, -1.95, 4.4, 1.1], [3.21, -1.29, 5.93, 1.69], [4.49, -1.08, 7.56, 2.93]]
skewnorm  [[1.12, -2.58, 2.35, 0.65], [1.55, -1.9, 2.87, 0.88], [2.23, -1.3, 3.63, 1.48], [3.13, -0.96, 4.87, 2.05], [4.08, -0.82, 6.05, 2.49]]
2piece    [[1.17, -2.25, 2.18, 0.85], [1.56, -1.56, 2.66, 1.07], [2.16, -1.2, 3.24, 1.83], [3.26, -0.89, 4.71, 2.76], [4.52, -0.8, 6.9, 3.79]]
lognorm   [[1.47, -1.77, 2.77, 0.81], [2.06, -1.4, 3.24, 1.22], [2.94, -1.1, 3.98, 1.91], [4.44, -0.89, 5.63, 3.3], [7.79, -0.77, 8.87, 5.01]]
mix       [[1.01, -7.02, 2.88, 0.39], [1.46, -4.3, 4.21, 0.59], [2.81, -2.61, 6.16, 1.05], [4.83, -1.42, 8.74, 2.35], [6.92, -1.12, 13.8, 4.23]]
mixt2     [[0.98, -4.98, 2.56, 0.38], [1.34, -3.21, 3.01, 0.61], [1.83, -2.07, 4.38, 0.91], [2.8, -1.39, 6.33, 1.38], [4.2, -1.05, 8.53, 2.55]]
skewt     [[1.18, -2.37, 2.35, 0.82], [1.65, -1.61, 2.94, 1.24], [2.57, -1.22, 4.11, 2.09], [4.01, -0.96, 5.75, 3.68], [6.46, -0.77, 9.06, 4.83]]


## [37] assistant

**[reasoning]**

> rt1.1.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

Calibration against observed statistics points to something like a t₅ population shape with heterogeneity across blocks. Now let me fit a 15-class mixture over (tail index × skew) on the real data and cache the evidences.



**tool call: bash**

```
cat > /workspace/work/grid_fit.py <<'EOF'
import sys; sys.path.insert(0,'/workspace/work')
import numpy as np, est, itertools, pickle
blocks=est.load(); X=[x for b,x in blocks]
NUS=[2.5,4,8,20,1e6]; AS=[-0.7,0.0,0.7]
grid=[est.Shape(np.log(nu-1.5),a) for nu in NUS for a in AS]
E=np.zeros((len(X),len(grid)))
for i,x in enumerate(X):
    for k,sh in enumerate(grid):
        E[i,k]=est.block_evidence(x,sh)[0]
pickle.dump(dict(E=E,nus=NUS,As=AS),open('/workspace/work/E15.pkl','wb'))
for alpha in [0.0,0.2,0.5]:
    w=np.ones(len(grid))/len(grid)
    for it in range(500):
        logp=np.log(w+1e-300)[None,:]+E
        mx=logp.max(1,keepdims=True); r=np.exp(logp-mx); r/=r.sum(1,keepdims=True)
        wn=(r.sum(0)+alpha)/(len(X)+alpha*len(grid))
        if np.max(np.abs(wn-w))<1e-11: w=wn; break
        w=wn
    print('alpha',alpha)
    for k,(nu,a) in enumerate(zip(np.repeat(NUS,3),np.tile(AS,5))):
        print('   nu=%-8g a=%+.1f  w=%.3f'%(nu,a,w[k]))
    print('   total evidence',np.round(np.sum(np.log(np.exp(logp).sum(1))+mx[:,0]),2))
EOF
cd /workspace && time python3 work/grid_fit.py
```

## [38] tool


real	0m54.486s
user	0m54.640s
sys	0m0.109s

alpha 0.0
   nu=2.5      a=-0.7  w=0.202
   nu=2.5      a=+0.0  w=0.000
   nu=2.5      a=+0.7  w=0.090
   nu=4        a=-0.7  w=0.000
   nu=4        a=+0.0  w=0.000
   nu=4        a=+0.7  w=0.000
   nu=8        a=-0.7  w=0.000
   nu=8        a=+0.0  w=0.000
   nu=8        a=+0.7  w=0.000
   nu=20       a=-0.7  w=0.073
   nu=20       a=+0.0  w=0.000
   nu=20       a=+0.7  w=0.000
   nu=1e+06    a=-0.7  w=0.078
   nu=1e+06    a=+0.0  w=0.000
   nu=1e+06    a=+0.7  w=0.557
   total evidence -7182.38
alpha 0.2
   nu=2.5      a=-0.7  w=0.149
   nu=2.5      a=+0.0  w=0.012
   nu=2.5      a=+0.7  w=0.081
   nu=4        a=-0.7  w=0.025
   nu=4        a=+0.0  w=0.011
   nu=4        a=+0.7  w=0.030
   nu=8        a=-0.7  w=0.029
   nu=8        a=+0.0  w=0.012
   nu=8        a=+0.7  w=0.050
   nu=20       a=-0.7  w=0.061
   nu=20       a=+0.0  w=0.013
   nu=20       a=+0.7  w=0.025
   nu=1e+06    a=-0.7  w=0.065
   nu=1e+06    a=+0.0  w=0.013
   nu=1e+06    a=+0.7  w=0.423
   total evidence -7211.91
alpha 0.5
   nu=2.5      a=-0.7  w=0.111
   nu=2.5      a=+0.0  w=0.024
   nu=2.5      a=+0.7  w=0.079
   nu=4        a=-0.7  w=0.039
   nu=4        a=+0.0  w=0.022
   nu=4        a=+0.7  w=0.051
   nu=8        a=-0.7  w=0.042
   nu=8        a=+0.0  w=0.024
   nu=8        a=+0.7  w=0.082
   nu=20       a=-0.7  w=0.059
   nu=20       a=+0.0  w=0.025
   nu=20       a=+0.7  w=0.049
   nu=1e+06    a=-0.7  w=0.062
   nu=1e+06    a=+0.0  w=0.026
   nu=1e+06    a=+0.7  w=0.305
   total evidence -7244.55


## [39] assistant

**[reasoning]**

> rt1.1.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

The unregularized mixture overfits (it picks extreme skew classes for every block). Rather than trust it, let me test candidate estimators head-to-head in simulation with caching so many mixtures can be compared cheaply.



**tool call: bash**

```
cat > /workspace/work/sim3.py <<'EOF'
import sys; sys.path.insert(0,'/workspace/work')
import numpy as np, est, pickle
from scipy import stats
from sim2 import gen, KINDS

def S(nu,a=0.0): return est.Shape(np.log(nu-1.5),a)

# estimators as list of (weight, shape)
def prior_mix(nuc=5.0, nusd=0.8, asd=0.4, nnu=7, na=5):
    nus=np.exp(np.linspace(np.log(nuc)-2*nusd,np.log(nuc)+2*nusd,nnu))
    As=np.linspace(-2*asd,2*asd,na)
    w=[]
    for nu in nus:
        wn=stats.norm.pdf(np.log(nu),np.log(nuc),nusd)/nu
        for a in As:
            w.append((wn*stats.norm.pdf(a,0,asd), S(min(nu,1e6),a)))
    tot=sum(x[0] for x in w)
    return [(x[0]/tot,x[1]) for x in w]

EST={
 't5':[(1,S(5))],
 't3':[(1,S(3))],
 'mixB':[(0.3,S(3)),(0.3,S(8)),(0.4,S(1e6))],
 'prior5':prior_mix(5,0.7,0.4),
 'prior5s':prior_mix(5,0.7,0.0),
 'prior3':prior_mix(3,0.7,0.3),
}
TAUS=[0.9,0.95,0.99]
N=2500

def run(kinds=KINDS, ests=EST, nrep=25, seed=7, hedge=1.0, mixknown=True, mrange=(250,592)):
    rng=np.random.default_rng(seed)
    allshapes={}
    for e in ests:
        for w,sh in EST[e]: allshapes[(round(sh.lognu,8),round(sh.a,8))]=sh
    allshapes=list(allshapes.values())
    loss={e:{k:np.zeros(3) for k in kinds} for e in ests}
    cov={e:{k:0.0 for k in kinds} for e in ests}
    for kind in kinds:
        for rep in range(nrep):
            m=int(rng.integers(*mrange)); pop=gen(kind,m,rng)
            idx=rng.choice(m,10,replace=False); x=pop[idx]
            qs=np.quantile(pop,TAUS)
            grids={}
            for sh in allshapes:
                key=(round(sh.lognu,8),round(sh.a,8))
                mus,lss,P,dmu,dls=est.post_grid(x,sh)
                MU=np.repeat(mus,len(lss)); LS=np.tile(lss,len(mus))
                idxs=rng.choice(P.size,size=N,p=P.ravel())
                grids[key]=(MU[idxs],np.exp(LS[idxs]))
            for e in ests:
                mus=[];sgs=[];ws=[]
                for w,sh in EST[e]:
                    key=(round(sh.lognu,8),round(sh.a,8)); mu,sg=grids[key]
                    n=max(20,int(round(N*w))); ii=rng.choice(len(mu),n,replace=False)
                    mus.append(mu[ii]); sgs.append(sg[ii]); ws.append(np.full(n,sh))
                MU=np.concatenate(mus); SG=np.concatenate(sgs); SH=ws
                z=np.empty(len(MU))
                start=0
                for k,(w,sh) in enumerate(EST[e]):
                    n=len(MU[start:]) if k==len(EST[e])-1 else 0
                # draw z per shape group
                zs=[sh.rvs(n,rng) for (w,sh) in EST[e] for n in [max(20,int(round(N*w)))]]
                z=np.concatenate(zs)[:len(MU)]
                d=MU+SG*z
                if mixknown:
                    w10=10/m; dd=np.sort(np.concatenate([x,d])); cw=np.concatenate([np.full(10,w10),np.full(len(d),1-w10)])
                    cdf=np.cumsum(cw[np.argsort(np.concatenate([x,d]))])
                    qq=np.array([np.interp(t,cdf[dd.argsort()] if False else np.cumsum(cw[np.argsort(np.concatenate([x,d]))]),np.sort(np.concatenate([x,d]))) for t in TAUS])
                else:
                    qq=np.quantile(d,TAUS)
                if hedge!=1.0:
                    med=np.median(d)
                    qq[2]=med+(qq[2]-med)*hedge
                for i,t in enumerate(TAUS):
                    loss[e][kind][i]+=est.pinball_excess_pop(pop,qq[i],t)/nrep
                # interval
                kk=int(np.clip(round(0.95*m),1,m))
                u=rng.beta(kk,m+1-kk,size=N)
                nz=np.concatenate([[sh.ppf(u[n*0:n*0+n2]) for (w,sh),n2 in zip(EST[e],[max(20,int(round(N*w))) for w,sh in EST[e]])]])
                di=MU+SG*nz[:len(MU)]
                lo,hi=np.quantile(di,[0.025,0.975])
                cov[e][kind]+=(lo<=qs[1]<=hi)/nrep
    return loss,cov

if __name__=='__main__':
    import time,sys; t=time.time()
    hedge=float(sys.argv[1]) if len(sys.argv)>1 else 1.0
    loss,cov=run(nrep=20,hedge=hedge)
    print('time',round(time.time()-t,1),'hedge',hedge)
    for e in EST:
        print('%-9s mean-total %.4f | '%(e,np.mean([loss[e][k].sum() for k in KINDS]))+' '.join('%s:%.3f/%.2f'%(k,loss[e][k].sum(),cov[e][k]) for k in KINDS))
EOF
cd /workspace && time python3 work/sim3.py 1.0
```

## [40] tool

/workspace/work/sim3.py:6: RuntimeWarning: invalid value encountered in log
  def S(nu,a=0.0): return est.Shape(np.log(nu-1.5),a)
/usr/local/lib/python3.12/site-packages/scipy/stats/_distn_infrastructure.py:2079: RuntimeWarning: invalid value encountered in divide
  x = np.asarray((x - loc)/scale, dtype=dtyp)
Traceback (most recent call last):
  File "/workspace/work/sim3.py", line 89, in <module>
    loss,cov=run(nrep=20,hedge=hedge)
             ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/work/sim3.py", line 47, in run
    mus,lss,P,dmu,dls=est.post_grid(x,sh)
                      ^^^^^^^^^^^^^^^^^^^
  File "/workspace/work/est.py", line 127, in post_grid
    par,H,ll=fit_block(x,shape)
             ^^^^^^^^^^^^^^^^^^
  File "/workspace/work/est.py", line 73, in fit_block
    par=best.x; f0=best.fun
        ^^^^^^
AttributeError: 'NoneType' object has no attribute 'x'

real	0m1.096s
user	0m1.283s
sys	0m0.095s



## [41] assistant

**[reasoning]**

> rt1.1.B5jKun1KmcBN1UOHhk3lje+UobT1IRxs406rWdXsvpLMIVEy/FCe7RPg8cz2zU3GSkb44plMTN5qp+P4RrGUjRGvZj10inyQP5ad3wVrdU5qEHHFV9nBrMHcmYE8z0RjH5jnozAPf5PHZHKkAf7VWyzWepoAjHVPTrOmHZDeiVYCTmZXnGKcOfq7NmlXI14vfYmEO/d9uYVpkQSg/XFQcAG9nHy4jR0Y3WaeiKZlGfgfksxoWLzFtLjHnb9i02xDqMrviAcN/5cF3KDYg3n3x/bNk/YXBVSxH+tNcJvzW8KjL49Wt0uby+o1OzYSQxh9+2QdpEuI3033WECVr833HIMqg7mHW+GoiwdAajV6yQzchmQYFk00slSkidtrx/j3BoWdLUWIjKN5X8ndhJvtDpas6ubdlJzjMiy5mlxnbCzKqsX2YvEDRIC/oW3VRHEX3rr1SfECoonCfCFTtGxFEDI7ozIiHESDhRQbnpwgsH6VoR2/omWb6MWXhT37fuZ5ema+hiC2iCCYSdulRZHWCzN6wpo3ObI=

**tool call: bash**

```
cd /workspace && python3 - <<'EOF'
p='/workspace/work/sim3.py'
s=open(p).read()
s=s.replace("nus=np.exp(np.linspace(np.log(nuc)-2*nusd,np.log(nuc)+2*nusd,nnu))",
            "nus=np.clip(np.exp(np.linspace(np.log(nuc)-2*nusd,np.log(nuc)+2*nusd,nnu)),2.0,1e6)")
old=s[s.index("                mus=[];sgs=[];ws=[]"):s.index("                if mixknown:")]
new='''                parts=[]
                for k,(w,sh) in enumerate(EST[e]):
                    key=(round(sh.lognu,8),round(sh.a,8)); mu,sg=grids[key]
                    n=max(20,int(round(N*w)))
                    if k==len(EST[e])-1: n=len(mu)
                    ii=rng.choice(len(mu),n,replace=False)
                    parts.append((mu[ii],sg[ii],sh.rvs(n,rng)))
                MU=np.concatenate([p[0] for p in parts]); SG=np.concatenate([p[1] for p in parts])
                z=np.concatenate([p[2] for p in parts])
                d=MU+SG*z
'''
s=s.replace(old,new)
old2=s[s.index("                if mixknown:"):s.index("                if hedge!=1.0:")]
new2='''                if mixknown:
                    w10=10/m
                    vals=np.concatenate([x,d])
                    wts=np.concatenate([np.full(10,w10/max(1,len(d))*0+w10),np.full(len(d),(1-w10))])
                    o=np.argsort(vals); cdf=np.cumsum(wts[o]); cdf/=cdf[-1]
                    qq=np.interp(TAUS,cdf,vals[o])
                else:
                    qq=np.quantile(d,TAUS)
'''
s=s.replace(old2,new2)
old3=s[s.index("                kk=int(np.clip"):s.index("                cov[e][kind]")]
new3='''                kk=int(np.clip(round(0.95*m),1,m))
                u=rng.beta(kk,m+1-kk,size=len(MU))
                nz=np.concatenate([sh.ppf(u[sum(max(20,int(round(N*w))) for w,sh in EST[e][:k]):
                                              sum(max(20,int(round(N*w))) for w,sh in EST[e][:k])+max(20,int(round(N*w)))])
                                   for k,(w,sh) in enumerate(EST[e])])
                di=MU+SG*nz[:len(MU)]
                lo,hi=np.quantile(di,[0.025,0.975])
'''
s=s.replace(old3,new3)
open(p,'w').write(s)
EOF
cd /workspace && time python3 work/sim3.py 1.0
```

## [42] tool

/usr/local/lib/python3.12/site-packages/scipy/stats/_distn_infrastructure.py:2079: RuntimeWarning: invalid value encountered in divide
  x = np.asarray((x - loc)/scale, dtype=dtyp)
Traceback (most recent call last):
  File "/workspace/work/sim3.py", line 89, in <module>
    loss,cov=run(nrep=20,hedge=hedge)
             ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/work/sim3.py", line 81, in run
    di=MU+SG*nz[:len(MU)]
          ~~^~~~~~~~~~~~~
ValueError: operands could not be broadcast together with shapes (4000,) (2500,) 

real	0m2.282s
user	0m2.536s
sys	0m0.134s



## [43] assistant

**[reasoning]**

> rt1.1.wbLX7xhuIg9/oBdsSHe5MrEAf/fOm4+7xon07Ut8pMvti298cpHZb5Kjv+VrpDT9X6fHWCAQBF8sEDm4G0WeINs6MMh7rpMoq9nDiooa6eM8o7bGgPAjNqTcpfs2anPoQtqUd0mnGqP+K77w/uSL6uNHTAVeXURu7xqFrn61lgl7jPFQYl5rVm3wp7/e3SGGaztIGE6IN+owv5l/zHfQqzn5dp7u8oSUwDTFOlga4Xksqbin4RdxIx3GRX2Tjf3LZEL++dg2CVAuNRQbIVvoQeyobkHLyc7HwAfUL/WscsMHs/ZroF8I0dX3ImCPE4jHTowUr5MO85fSFyvLJClftOCA9lnPKJ35kgeZPJJ23s4uw61rzAzy3G3SGelIX+IIms02hqPHNa51SHNzdfsaOBak3x3L7LSsKXPsE2ft8inp5Lme1hmYoIdnlfuF

The patching is getting messy; let me rewrite the simulation cleanly.



**tool call: bash**

```
cat > /workspace/work/sim3.py <<'EOF'
import sys; sys.path.insert(0,'/workspace/work')
import numpy as np, est
from scipy import stats
from sim2 import gen, KINDS

def S(nu,a=0.0): return est.Shape(np.log(max(nu,2.0)-1.5),a)

def prior_mix(nuc=5.0, nusd=0.8, asd=0.4, nnu=7, na=5):
    nus=np.clip(np.exp(np.linspace(np.log(nuc)-2*nusd,np.log(nuc)+2*nusd,nnu)),2.0,1e6)
    As=np.linspace(-2*asd,2*asd,na)
    out=[]
    for nu in nus:
        wn=stats.norm.pdf(np.log(nu),np.log(nuc),nusd)/nu
        for a in As: out.append((wn*stats.norm.pdf(a,0,asd), S(nu,a)))
    tot=sum(o[0] for o in out)
    return [(o[0]/tot,o[1]) for o in out]

EST={
 't5':[(1,S(5))],
 't3':[(1,S(3))],
 'mixB':[(0.3,S(3)),(0.3,S(8)),(0.4,S(1e6))],
 'prior5':prior_mix(5,0.7,0.4),
 'prior5s':prior_mix(5,0.7,0.0),
 'prior3':prior_mix(3,0.7,0.3),
}
TAUS=np.array([0.9,0.95,0.99])
N=2500

def alloc(comps,N):
    ws=np.array([c[0] for c in comps]); ns=np.maximum(20,np.round(N*ws/ws.sum()).astype(int))
    ns[-1]=N-ns[:-1].sum(); return ns

def run(kinds=KINDS, ests=EST, nrep=25, seed=7, hedge=1.0, mixknown=True, beta_iv=True, mrange=(250,592)):
    rng=np.random.default_rng(seed)
    allsh={}
    for e in ests:
        for w,sh in EST[e]: allsh[(round(sh.lognu,8),round(sh.a,8))]=sh
    allsh=list(allsh.values())
    loss={e:{k:np.zeros(3) for k in kinds} for e in ests}
    cov={e:{k:0.0 for k in kinds} for e in ests}
    for kind in kinds:
        for rep in range(nrep):
            m=int(rng.integers(*mrange)); pop=gen(kind,m,rng)
            x=pop[rng.choice(m,10,replace=False)]
            qs=np.quantile(pop,TAUS)
            grids={}
            for sh in allsh:
                mus,lss,P,dmu,dls=est.post_grid(x,sh)
                MU=np.repeat(mus,len(lss)); LS=np.tile(lss,len(mus))
                ii=rng.choice(P.size,size=N,p=P.ravel())
                grids[(round(sh.lognu,8),round(sh.a,8))]=(MU[ii],np.exp(LS[ii]))
            for e in ests:
                comps=EST[e]; ns=alloc(comps,N)
                MU=[];SG=[];Z=[];U=[]
                for (w,sh),n in zip(comps,ns):
                    mu,sg=grids[(round(sh.lognu,8),round(sh.a,8))]
                    ii=rng.choice(len(mu),n,replace=False)
                    MU.append(mu[ii]); SG.append(sg[ii]); Z.append(sh.rvs(n,rng)); U.append(sh.ppf(rng.random(n)))
                MU=np.concatenate(MU); SG=np.concatenate(SG); Z=np.concatenate(Z); U=np.concatenate(U)
                d=MU+SG*Z
                if mixknown:
                    w10=10/m; vals=np.concatenate([x,d])
                    wts=np.concatenate([np.full(10,w10),np.full(len(d),1-w10)])
                    o=np.argsort(vals); cdf=np.cumsum(wts[o]); cdf/=cdf[-1]
                    qq=np.interp(TAUS,cdf,vals[o])
                else:
                    qq=np.quantile(d,TAUS)
                if hedge!=1.0:
                    med=np.median(d); qq=qq.copy(); qq[2]=med+(qq[2]-med)*hedge
                for i,t in enumerate(TAUS):
                    loss[e][kind][i]+=est.pinball_excess_pop(pop,qq[i],t)/nrep
                kk=int(np.clip(round(0.95*m),1,m))
                di=MU+SG*(U if beta_iv else Z)
                lo,hi=np.quantile(di,[0.025,0.975])
                cov[e][kind]+=(lo<=qs[1]<=hi)/nrep
    return loss,cov

def show(loss,cov):
    for e in loss:
        print('%-9s mean-total %.4f | '%(e,np.mean([loss[e][k].sum() for k in loss[e]]))+
              ' '.join('%s:%.3f/%.2f'%(k,loss[e][k].sum(),cov[e][k]) for k in loss[e]))

if __name__=='__main__':
    import time,sys; t=time.time()
    hedge=float(sys.argv[1]) if len(sys.argv)>1 else 1.0
    loss,cov=run(nrep=20,hedge=hedge)
    print('time',round(time.time()-t,1),'hedge',hedge); show(loss,cov)
EOF
cd /workspace && time python3 work/sim3.py 1.0
```

## [44] tool

/usr/local/lib/python3.12/site-packages/scipy/stats/_distn_infrastructure.py:2079: RuntimeWarning: invalid value encountered in divide
  x = np.asarray((x - loc)/scale, dtype=dtyp)
Traceback (most recent call last):
  File "/workspace/work/sim3.py", line 86, in <module>
    loss,cov=run(nrep=20,hedge=hedge)
             ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/work/sim3.py", line 57, in run
    ii=rng.choice(len(mu),n,replace=False)
       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "numpy/random/_generator.pyx", line 928, in numpy.random._generator.Generator.choice
ValueError: negative dimensions are not allowed

real	0m2.344s
user	0m2.627s
sys	0m0.148s



## [45] assistant

**[reasoning]**

> rt1.1.jbHSqZ3J805IPGXDUJ7Kf9+VL/ynqYZ/Jh0Cj/UsZ658HUbKog55+DebyEB3Xo0+GZDY/rd0Tq1tt2Rg+9tRWBGD1vZk3LBDWSUxdrJsAw/WIdgCIyvMzxx97Xmx2JvNfjkAXFdoH0SRaHqZXT8YEvR3BOF98KLUx2R27GcO5hWd4R9y+KmS8YfbeEtVMqsMtwsLqp7xbU0qAnWmMKq6Ja4KxtSDRvcRXj7wghDo5jukguvamkbfha8jCNn1N/IRMsvjQgFH6g+KftsexF3OhTiIZDfz1hxvaaD4vc/P65EtpRDNgsDaId3tQru+AwpO1+crjcB0vaiXTM4Dobebk7DmOf4MJ47OmrFTyonRl9scW64Ms5paxRFtzNl9xmr0on6HWq7MsRcWJrtr0aBI0dqk0wV4be1Bq/LjqNNdHdRLLm140aK4nKGyHIa3EcRe7oTjGsWesAf12LfAdVVoGvLxAWSm7MajQpCAmMK098H9Zj3Thffd2ubEn+fp8RMTMUnZuylqo29zsKt/OCl3QOG/qEtZjneiMN6E+3wTBOSMnuvF5JBZmacboTigsjHVvWlgD1+Wm7202d+Lv2LgY8PhkXqO4cdc4wxCi3V4Wm1gXkJF08t1hXmFmlYnwO9FQBAFOC24hQtHRswVZCX2UGsmr5KC3yvGlTMaB+6mTcGG1HL2fbaPbU+L1mpeNhiLyVhxfn7rVohyz0V3vPR4w6TaiF4GFEnGB8Wk2S/kZF0KED77oUr4emr9K/gDYz5vWO94TN5Zsw4lHYpuuIAQchwEI32uKprtoGy+LpHkx+Ei0Lm/mwn0htX32jrT0nRBu4taKS6ruEYBuHny9cFt5bQPU7I3GNVeES5SpBQx/WYClDTCvioLav371ZrLx2LFQJlbJ3SEjtzJPNfgccOv3dSu52JYqrreul1FFHDsnEIzPiVOcQjrRldbg4EDhKJ8YX+J9w6UpRMP/U574OxJ/++N2R8RHS7p3fJfo1UoChFZsZfiCp7iDcIWIm1lEnRdX3U8U+qAFqiF6EUx6PyxykYuQPklOzMZN0UkGLEzBxrxnATQaw3RRl/CuW/zUwWMEppyivGOhj5K5K06Ye9EemArScbcn+lwnbKo+aXi7Snbns0s18jRLNRW2vcZNaFz7o934vjS3mJrJVcozoylIbJAmcBXLHfnMJRlm5cs4+uOVTF88A13UV6t7ajH9dYVeElyOc5v8W+iWg2iDCOOUL5YKV9XuRkKzMnRCJasDDXDQo+MxMVETkuE5RKKVLYN8izq/8X5VtnJSpIqZJcaTniS5FhIVa3M3vK5wYmpzprpnFTfA82M8dN87Tgp26q/nHWwFtBi4fXPp1mvX0XuOhqYW7TmEjoOIs3QMntRzMzEch80ad37p9YMZkGWyDTqjY4ZQSrLu5VA2raIYKIqCenUIDl1tN1ZHo8FUQl/awm2iMNCIA9skefR9y7R75ajBd/NAul9L7FI1YOxcBvaTU0k2IHb1HlmOstedvrGxz84oTEeoFBc

**tool call: bash**

```
cd /workspace && python3 - <<'EOF'
p='/workspace/work/sim3.py'
s=open(p).read()
s=s.replace("""def alloc(comps,N):
    ws=np.array([c[0] for c in comps]); ns=np.maximum(20,np.round(N*ws/ws.sum()).astype(int))
    ns[-1]=N-ns[:-1].sum(); return ns""","""def alloc(comps,N):
    ws=np.array([c[0] for c in comps]); ns=np.floor(N*ws/ws.sum()).astype(int)
    rem=N-ns.sum()
    if rem>0: ns[np.argsort(-ws)[:rem]]+=1
    return np.maximum(ns,0)""")
open(p,'w').write(s)
EOF
cd /workspace && time python3 work/sim3.py 1.0
```

## [46] tool

/usr/local/lib/python3.12/site-packages/scipy/stats/_distn_infrastructure.py:2079: RuntimeWarning: invalid value encountered in divide
  x = np.asarray((x - loc)/scale, dtype=dtyp)
/workspace/work/sim3.py:30: RuntimeWarning: invalid value encountered in cast
  ws=np.array([c[0] for c in comps]); ns=np.floor(N*ws/ws.sum()).astype(int)
/workspace/work/sim3.py:31: RuntimeWarning: overflow encountered in scalar subtract
  rem=N-ns.sum()
Traceback (most recent call last):
  File "/workspace/work/sim3.py", line 88, in <module>
    loss,cov=run(nrep=20,hedge=hedge)
             ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/workspace/work/sim3.py", line 76, in run
    lo,hi=np.quantile(di,[0.025,0.975])
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py", line 4508, in quantile
    return _quantile_unchecked(
           ^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py", line 4522, in _quantile_unchecked
    return _ureduce(a,
           ^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py", line 3892, in _ureduce
    r = func(a, **kwargs)
        ^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py", line 4681, in _quantile_ureduce_func
    result = _quantile(arr,
             ^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py", line 4805, in _quantile
    slices_having_nans = np.isnan(arr[-1, ...])
                                  ~~~^^^^^^^^^
IndexError: index -1 is out of bounds for axis 0 with size 0

real	0m2.330s
user	0m2.558s
sys	0m0.144s



## [47] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace && python3 -c "
import sys; sys.path.insert(0,'work')
import numpy as np
from sim3 import prior_mix, alloc, S
c=prior_mix(5,0.7,0.4)
ws=np.array([x[0] for x in c]); print('weights finite?',np.isfinite(ws).all(), ws.sum(), ws.min())
for w,sh in c[:3]: print(w, sh.nu, sh.a, sh._mad())
print(alloc(c,2500).sum())
" 2>&1 | tail -20
```

## [48] tool

/usr/local/lib/python3.12/site-packages/scipy/stats/_distn_infrastructure.py:2079: RuntimeWarning: invalid value encountered in divide
  x = np.asarray((x - loc)/scale, dtype=dtyp)
weights finite? True 1.0000000000000002 0.00035678296431470517
0.011346847340781962 2.0 -0.8 0.5473140257154155
0.05085304170997706 2.0 -0.4 0.6684908605885546
0.08384249154703999 2.0 0.0 0.8164965809277261
2500


## [49] assistant

**[reasoning]**

> rt1.1.ERLO5pYXhjBJEGSuRe9eJoAdoLQ81cM73vye82MUh8wEC0VAZWYumENSv41qMWA5picboOHyXJxNQlTpTRaV8j+0bOSBHwgV5wdjL1Z1FG3m5cyN29hC1xDXuInRkkkj7sOy+/JNxQO4gfw0LMGiGQ5HFaP+iBYMXwcJr5Sb5LKAEZYKj045LI9vbRCBAtyfDsHHo1x6TvJ8GIyeCT2r6XlyDVE++5nSZ6xN7oZ/Uqq9DgR6P47ae025i7l2e5V/srjGr1I1+mcr56Z5QdgYFLNMCZP3alECScbDnnMADGeRPHVH0EQNQD6iiQDMPYnMWvNP0a/8fgAfYW/LoN3a7Oq3FUFkC51epv7bmx9UqOQtIdq6i4xS5yUqaTCk9YiFHzdO51BsqR8K9/eKpmhmSf6pY7kuMcDj9AoCQvmWWJCxH3OWpwUUEBAJXB87PQP+5dPEeLJcFz7oWyZVxbkYwbxgJWrIJPBtJN0fzwMjfDhgpHmBLtDVS/3sWwcGVDuXi4VyF488mwu1Q13DSIdd2eUgszzGdGTCk2WKmQ/ylE79VTcJHYPyUj7bjWN+N1BaZc/ofnWIIKUR347XpjYSGu4V9Rwi31pdTwFBzCn7bjb+brDw04HAx8OUNGgu2pq8YSRsvRTsy5rPLlx/p1veYpUCH7tHLipTlRXWP1fmE8hAjdcUKMTE1UYc18z+MDqoljPkck3TfBntVDO64TPbIOCGnArV5o3dbooWqJwSSYV5HouASxQCEFSrfJn5Wfl9rby1E2ng2OWsGqI32U0KDfjs7zoJCWXjdpK4NE70OXp1hiMhzH6uRSAgPhymGHEP2izZHR2YAwUqbvzMJ4SP25UBusiew1dH5EcuqysO+wK1ol/3FCocRXN8BcRFmQQ0cKkZvCOMXQUnfsDXnfsgZ9lcuW6hHVfQysYQfSw6IObJMU2dCgm0BS6UYv62dlUEZfe+L3Yk163UKLTj01hNiLc/WDVW04fzD6XHNMhs423HtEXdUyKwbqwt9zMqSkepLiiPRMa/rTms6mHMKTFSgkG4biD7OSM1dYYJIsHIpD9Ky6uEXRdCq/QYJkrmdt7co5Fe/LOiqrXJhZoVsW3IrDCarwqF71yD3Nc5zCTex6eWnlKteHYf6yxYsQgmhn92kwYXq42cWNxUWn2KIpFnOZt+sVADsjH1eSzp5o+2M66lgSmlq47JX7uIl5ixKfUfiPTNRmf2lWJwrz7JQdO02iB651iwIttELDlp0f19sDNmcrZz+SpDi+NCcCiNFT84GRZT8WMVRZsk1RE1WVxy5dzPKLVBBOKiKQfmBnCICEkrX7BNPDiczAVBS0cmhFTkCVL1cn/CQqrTRYBiKCI7IBBJ3+SFwZLw9kL9uqLd4Cdq3zlzEmJutSnMIDw39CLN94HxSQMTs2FZ1TVrLtBUz9pixkSyyySw1Hq6MKECioMwfBHGJdPtmn51nmrtFGDF6sQnyUXYSsI7RGXrJGBY1ZUZaEaYJg151iS4GCFCNffd06q23ce1C8nG8ww/yY00jzVGCtLxq5XUMj+WpMFQxdpoPo1WOPgpodi0PmH9jRq7MWbUKiH/HcWLC3W9R+8lkEkWCH97Q+XU2qdZ/Fp1uw8zbRVvACivUiowMbxhu13BF+EVqIdyjKd9J1TaaxTW0dfgyRuBnegxvEdvK8/e2H13un37+Tz44qYA3kw8XHSPeUhynNJackjMxUUrPvoLu6oFNgruK5GGyGlv3qaYGHD/UcGZ8hqf4qVG3bPe3p7LbtbaANmEDzoibUnGsA7Vh48B9kXYGAnCTx5ZVaOOD/pChENuM9fzChUSj80CLq4dWGwvmck1m30TbmkhMJoLmHlVt9BjU1ug7+GgMlZsEMP+wYE0MDzSCde+GIsDPBs4unYKciN/o1MqFar+66E/JSg9ahuPaMGM8lSkjvZu4ptDaVSzAQJJxlJ1UP7+OfWEcyERvEUhbAWYpclEjGw6N1c5xWjf8kAF05VRUFxwP1c7RaT0n25AJwYbbCAP4Q30clmGSNSyvuB+NGhT3ERRQF+veBnlMaaRpEVuQBb9w82ITUJp4faGDil7rwCtJ1r6UfZP+hEDjMrZkJ9xLZxl9UehP2tovLsf4FqhTHylTK4x7R8X2xJLr/RJ5YVmhT8B/Az3VOJv/ZMWGCgmHPDyRkEjKP2eQv2Dqksmal3kH2eQ1BTGMAuYsYbLcuICMJSiMJKTHRUuvwS0Iz+xZDQysqf3AlohXwhjECfmqCkfzqSC2OEERWXA3WrJ/xRBzM/9sX5RXnNMpWKIrBv3F4VyQ0+oLn0oshAiDEit29VUiJYeY0bCWklckDQq0kZV9RY/EDJgSsvujPlbvpA+wY8FnPRdJxcIvPjaSjHbIhgEOZt6adOtjEVl3OV8e+zpStKb3abHNAb6cU84CdWCOaE=

**tool call: bash**

```
cd /workspace && python3 - <<'EOF'
p='/workspace/work/sim3.py'
s=open(p).read()
s=s.replace("""    As=np.linspace(-2*asd,2*asd,na)""","""    As=np.linspace(-2*asd,2*asd,na) if asd>0 else np.array([0.0])""")
s=s.replace("""        for a in As: out.append((wn*stats.norm.pdf(a,0,asd), S(nu,a)))""","""        for a in As:
            wa=stats.norm.pdf(a,0,asd) if asd>0 else 1.0
            out.append((wn*wa, S(nu,a)))""")
open(p,'w').write(s)
EOF
cd /workspace && time python3 work/sim3.py 1.0 2>/dev/null
```

## [50] tool


real	4m59.082s
user	4m55.007s
sys	0m4.371s

time 298.1 hedge 1.0
t5        mean-total 0.0704 | norm:0.038/0.75 t5:0.026/0.90 t3:0.076/0.75 skewnorm:0.044/0.65 2piece:0.090/0.65 lognorm:0.085/0.45 mix:0.091/0.80 mixt2:0.075/0.95 skewt:0.109/0.65
t3        mean-total 0.0702 | norm:0.050/0.85 t5:0.034/1.00 t3:0.079/0.80 skewnorm:0.041/0.75 2piece:0.084/0.65 lognorm:0.081/0.40 mix:0.078/0.85 mixt2:0.079/0.95 skewt:0.106/0.80
mixB      mean-total 0.0710 | norm:0.036/0.75 t5:0.028/0.80 t3:0.081/0.75 skewnorm:0.040/0.65 2piece:0.088/0.55 lognorm:0.072/0.55 mix:0.111/0.85 mixt2:0.089/0.95 skewt:0.093/0.65
prior5    mean-total 0.0690 | norm:0.054/0.85 t5:0.037/1.00 t3:0.088/0.85 skewnorm:0.044/0.85 2piece:0.086/0.65 lognorm:0.067/0.50 mix:0.073/0.85 mixt2:0.083/0.95 skewt:0.090/0.75
prior5s   mean-total 0.0713 | norm:0.053/0.90 t5:0.036/0.95 t3:0.082/0.85 skewnorm:0.044/0.80 2piece:0.088/0.65 lognorm:0.075/0.50 mix:0.082/0.90 mixt2:0.079/0.95 skewt:0.101/0.75
prior3    mean-total 0.0755 | norm:0.065/0.90 t5:0.047/1.00 t3:0.090/0.85 skewnorm:0.047/0.90 2piece:0.096/0.70 lognorm:0.076/0.55 mix:0.068/0.85 mixt2:0.087/0.95 skewt:0.104/0.85


## [51] assistant

**[reasoning]**

> rt1.1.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

All estimators are within ~10% on point estimates, but interval coverage is the weak spot (~0.8 average). Let me calibrate the interval: measure coverage as a function of the nominal level and effective population size.



**tool call: bash**

```
cat > /workspace/work/ivcal.py <<'EOF'
import sys; sys.path.insert(0,'/workspace/work')
import numpy as np, est
from sim2 import gen, KINDS
from sim3 import prior_mix, alloc
rng=np.random.default_rng(2024)
COMPS=prior_mix(5,0.7,0.4,nnu=5,na=3)
shapes=list({(round(sh.lognu,8),round(sh.a,8)):sh for w,sh in COMPS}.values())
LEVELS=[0.025,0.01,0.005,0.0025]
MEFF=[1.0,0.5,0.25]
N=3000
cov={t:{l:{f:0.0 for f in MEFF} for l in LEVELS} for t in KINDS}
nrep=40
for kind in KINDS:
    for rep in range(nrep):
        m=int(rng.integers(250,593)); pop=gen(kind,m,rng)
        x=pop[rng.choice(m,10,replace=False)]
        q95=np.quantile(pop,0.95)
        MU=[];SG=[]
        for sh in shapes:
            mus,lss,P,dmu,dls=est.post_grid(x,sh)
            M=np.repeat(mus,len(lss)); L=np.tile(lss,len(mus))
            ii=rng.choice(P.size,size=N,p=P.ravel()); MU.append(M[ii]); SG.append(np.exp(L[ii]))
        MU=np.concatenate(MU); SG=np.concatenate(SG)
        U=rng.random(len(MU))
        for f in MEFF:
            me=max(m*f,12); kk=np.clip(round(0.95*me),1,me)
            uu=rng.beta(kk,me+1-kk,size=len(U))
            di=MU+SG*(est.Shape(np.log(5-1.5),0).ppf(uu))
            for l in LEVELS:
                lo,hi=np.quantile(di,[l,1-l])
                cov[kind][l][f]+=(lo<=q95<=hi)/nrep
print('coverage of 95th pct interval; rows=nominal level, cols=m_eff factor')
for l in LEVELS:
    print('level %5.3f '%l, '  '.join('m*%.2f: %s'%(f,' '.join('%s=%.2f'%(k,cov[k][l][f]) for k in KINDS)) for f in MEFF))
print('average across truths:')
for l in LEVELS:
    print('level %5.3f'%l, {f: round(np.mean([cov[k][l][f] for k in KINDS]),3) for f in MEFF})
EOF
cd /workspace && time python3 work/ivcal.py 2>/dev/null
```

## [52] tool


real	3m7.645s
user	3m7.833s
sys	0m0.153s

coverage of 95th pct interval; rows=nominal level, cols=m_eff factor
level 0.025  m*1.00: norm=1.00 t5=0.95 t3=0.98 skewnorm=0.95 2piece=0.93 lognorm=0.88 mix=0.95 mixt2=1.00 skewt=0.93  m*0.50: norm=1.00 t5=0.98 t3=0.98 skewnorm=0.95 2piece=0.93 lognorm=0.88 mix=0.95 mixt2=1.00 skewt=0.93  m*0.25: norm=1.00 t5=0.98 t3=0.98 skewnorm=0.95 2piece=0.93 lognorm=0.88 mix=0.95 mixt2=1.00 skewt=0.95
level 0.010  m*1.00: norm=1.00 t5=0.98 t3=0.98 skewnorm=0.98 2piece=0.93 lognorm=0.93 mix=1.00 mixt2=1.00 skewt=0.98  m*0.50: norm=1.00 t5=0.98 t3=0.98 skewnorm=0.98 2piece=0.98 lognorm=0.93 mix=1.00 mixt2=1.00 skewt=0.98  m*0.25: norm=1.00 t5=0.98 t3=0.98 skewnorm=0.98 2piece=0.95 lognorm=0.93 mix=1.00 mixt2=1.00 skewt=0.98
level 0.005  m*1.00: norm=1.00 t5=0.98 t3=0.98 skewnorm=0.98 2piece=1.00 lognorm=0.93 mix=1.00 mixt2=1.00 skewt=0.98  m*0.50: norm=1.00 t5=0.98 t3=0.98 skewnorm=0.98 2piece=1.00 lognorm=0.93 mix=1.00 mixt2=1.00 skewt=0.98  m*0.25: norm=1.00 t5=0.98 t3=0.98 skewnorm=0.98 2piece=1.00 lognorm=0.93 mix=1.00 mixt2=1.00 skewt=0.98
level 0.003  m*1.00: norm=1.00 t5=1.00 t3=1.00 skewnorm=1.00 2piece=1.00 lognorm=0.93 mix=1.00 mixt2=1.00 skewt=0.98  m*0.50: norm=1.00 t5=1.00 t3=1.00 skewnorm=1.00 2piece=1.00 lognorm=0.93 mix=1.00 mixt2=1.00 skewt=0.98  m*0.25: norm=1.00 t5=1.00 t3=1.00 skewnorm=1.00 2piece=1.00 lognorm=0.93 mix=1.00 mixt2=1.00 skewt=0.98
average across truths:
level 0.025 {1.0: np.float64(0.95), 0.5: np.float64(0.953), 0.25: np.float64(0.956)}
level 0.010 {1.0: np.float64(0.972), 0.5: np.float64(0.978), 0.25: np.float64(0.975)}
level 0.005 {1.0: np.float64(0.981), 0.5: np.float64(0.981), 0.25: np.float64(0.981)}
level 0.003 {1.0: np.float64(0.989), 0.5: np.float64(0.989), 0.25: np.float64(0.989)}


## [53] assistant

**[reasoning]**

> rt1.1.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

The two interval constructions disagree, so let me debug them directly on one population rather than trust either script.





**tool call: bash**

```
cd /workspace && python3 - <<'EOF' 2>/dev/null
import sys; sys.path.insert(0,'work')
import numpy as np, est
from sim2 import gen
from sim3 import prior_mix
rng=np.random.default_rng(5)
COMPS=prior_mix(5,0.7,0.4,nnu=5,na=3)
shapes=list({(round(sh.lognu,8),round(sh.a,8)):sh for w,sh in COMPS}.values())
for kind in ['lognorm','t5','2piece']:
    m=400; pop=gen(kind,m,rng); x=pop[rng.choice(m,10,replace=False)]
    q95=np.quantile(pop,0.95)
    MU=[];SG=[];SH=[]
    for sh in shapes:
        mus,lss,P,dmu,dls=est.post_grid(x,sh)
        M=np.repeat(mus,len(lss)); L=np.tile(lss,len(mus))
        ii=rng.choice(P.size,size=2000,p=P.ravel()); MU.append(M[ii]); SG.append(np.exp(L[ii])); SH+= [sh]*len(ii)
    MU=np.concatenate(MU); SG=np.concatenate(SG)
    # value based
    Z=np.concatenate([sh.rvs(2000,rng) for sh in shapes])
    iv_val=np.quantile(MU+SG*Z,[0.025,0.975])
    # beta based, per-component ppf
    U=np.concatenate([sh.ppf(rng.beta(380,21,size=2000)) for sh in shapes])
    iv_b=np.quantile(MU+SG*U,[0.025,0.975])
    # beta based, t5 ppf
    U2=shapes[0].ppf(rng.beta(380,21,size=len(MU)))
    iv_b2=np.quantile(MU+SG*U2,[0.025,0.975])
    print('%-8s true q95=%7.3f  value-iv=[%7.3f,%7.3f]  beta-iv=[%7.3f,%7.3f] beta(t5)-iv=[%7.3f,%7.3f]  scale(MAD)=%.3f'%(
        kind,q95,iv_val[0],iv_val[1],iv_b[0],iv_b[1],iv_b2[0],iv_b2[1],np.median(np.abs(x-np.median(x)))*1.4826))
EOF
```

## [54] tool

lognorm  true q95=  1.866  value-iv=[ -3.471,  2.283]  beta-iv=[  0.340,  3.349] beta(t5)-iv=[  0.407,  4.337]  scale(MAD)=0.586
t5       true q95=  1.801  value-iv=[ -3.188,  2.023]  beta-iv=[  0.289,  3.389] beta(t5)-iv=[  0.447,  4.032]  scale(MAD)=1.035
2piece   true q95=  2.327  value-iv=[ -3.934,  2.807]  beta-iv=[  0.227,  4.575] beta(t5)-iv=[  0.287,  5.814]  scale(MAD)=0.515


## [55] assistant

**[reasoning]**

> rt1.1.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

The Beta-based interval is the correct one (the earlier low coverage came from using the new-value predictive). Let me verify coverage with the proper per-component construction, then lock it into the library.





**tool call: bash**

```
cd /workspace && cat >> work/est.py <<'EOF'

def interval_q95(x, comps, rng, m, N=4000, level=0.025, meff_factor=1.0):
    """95% interval for the population 95th percentile."""
    ds=[]
    for w,sh in comps:
        n=max(20,int(round(N*w)))
        ds.append(predictive_sample(x,sh,rng,N=n,m=m*meff_factor,beta_step=True))
    d=np.concatenate(ds)
    return np.quantile(d,[level,1-level])
EOF
python3 - <<'EOF'
p='/workspace/work/ivcal.py'
s=open(p).read()
s=s.replace("""        MU=[];SG=[]
        for sh in shapes:
            mus,lss,P,dmu,dls=est.post_grid(x,sh)
            M=np.repeat(mus,len(lss)); L=np.tile(lss,len(mus))
            ii=rng.choice(P.size,size=N,p=P.ravel()); MU.append(M[ii]); SG.append(np.exp(L[ii]))
        MU=np.concatenate(MU); SG=np.concatenate(SG)
        U=rng.random(len(MU))
        for f in MEFF:
            me=max(m*f,12); kk=np.clip(round(0.95*me),1,me)
            uu=rng.beta(kk,me+1-kk,size=len(U))
            di=MU+SG*(est.Shape(np.log(5-1.5),0).ppf(uu))
            for l in LEVELS:
                lo,hi=np.quantile(di,[l,1-l])
                cov[kind][l][f]+=(lo<=q95<=hi)/nrep""","""        MU=[];SG=[];ZZ=[]
        for sh in shapes:
            mus,lss,P,dmu,dls=est.post_grid(x,sh)
            M=np.repeat(mus,len(lss)); L=np.tile(lss,len(mus))
            ii=rng.choice(P.size,size=N,p=P.ravel()); MU.append(M[ii]); SG.append(np.exp(L[ii]))
            ZZ.append(sh.ppf(rng.random(len(ii))))
        MU=np.concatenate(MU); SG=np.concatenate(SG); ZZ=np.concatenate(ZZ)
        for f in MEFF:
            me=max(m*f,12); kk=np.clip(round(0.95*me),1,me)
            off=0
            for sh in shapes:
                n=N; uu=rng.beta(kk,me+1-kk,size=n)
                di=MU[off:off+n]+SG[off:off+n]*sh.ppf(uu)
                for l in LEVELS:
                    lo,hi=np.quantile(di,[l,1-l])
                    cov[kind][l][f]+=(lo<=q95<=hi)/nrep
                off+=n""")
open(p,'w').write(s)
EOF
cd /workspace && time python3 work/ivcal.py 2>/dev/null | tail -8
```

## [56] tool


real	3m19.454s
user	3m18.144s
sys	0m1.545s

level 0.010  m*1.00: norm=14.73 t5=14.23 t3=13.38 skewnorm=13.70 2piece=13.65 lognorm=12.73 mix=12.68 mixt2=13.83 skewt=13.75  m*0.50: norm=14.75 t5=14.40 t3=13.43 skewnorm=13.83 2piece=13.75 lognorm=12.80 mix=12.80 mixt2=14.03 skewt=13.75  m*0.25: norm=14.78 t5=14.55 t3=13.73 skewnorm=13.90 2piece=13.70 lognorm=12.98 mix=12.85 mixt2=14.08 skewt=14.05
level 0.005  m*1.00: norm=14.85 t5=14.65 t3=13.85 skewnorm=14.18 2piece=14.08 lognorm=13.20 mix=13.13 mixt2=14.25 skewt=14.08  m*0.50: norm=14.85 t5=14.65 t3=13.93 skewnorm=14.25 2piece=14.10 lognorm=13.23 mix=13.20 mixt2=14.38 skewt=14.08  m*0.25: norm=14.85 t5=14.65 t3=14.13 skewnorm=14.28 2piece=14.20 lognorm=13.40 mix=13.38 mixt2=14.45 skewt=14.18
level 0.003  m*1.00: norm=14.88 t5=14.65 t3=14.15 skewnorm=14.48 2piece=14.30 lognorm=13.53 mix=13.53 mixt2=14.55 skewt=14.28  m*0.50: norm=14.85 t5=14.65 t3=14.18 skewnorm=14.48 2piece=14.40 lognorm=13.60 mix=13.63 mixt2=14.65 skewt=14.28  m*0.25: norm=14.90 t5=14.73 t3=14.23 skewnorm=14.50 2piece=14.33 lognorm=13.73 mix=13.83 mixt2=14.68 skewt=14.38
average across truths:
level 0.025 {1.0: np.float64(12.839), 0.5: np.float64(12.961), 0.25: np.float64(13.158)}
level 0.010 {1.0: np.float64(13.628), 0.5: np.float64(13.725), 0.25: np.float64(13.844)}
level 0.005 {1.0: np.float64(14.028), 0.5: np.float64(14.072), 0.25: np.float64(14.167)}
level 0.003 {1.0: np.float64(14.258), 0.5: np.float64(14.3), 0.25: np.float64(14.364)}


## [57] assistant

**[reasoning]**

> rt1.1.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

The coverage counter accumulated once per shape component. Let me fix that and run the final calibration with the broader shape prior I intend to use.



**tool call: bash**

```
cd /workspace && python3 - <<'EOF'
p='/workspace/work/ivcal.py'
s=open(p).read()
s=s.replace("cov[kind][l][f]+=(lo<=q95<=hi)/nrep","cov[kind][l][f]+=(lo<=q95<=hi)/nrep/len(shapes)")
s=s.replace("COMPS=prior_mix(5,0.7,0.4,nnu=5,na=3)","COMPS=prior_mix(5,0.8,0.5,nnu=7,na=5)")
open(p,'w').write(s)
EOF
cd /workspace && time python3 work/ivcal.py 2>/dev/null
```

## [58] tool

## [59] assistant

**[reasoning]**

> rt1.1.9IilV6uIpmEBEDf1eFp16fJyfr0mxi7lhbFUYOhaFAbZKCiMGkuEQDvjUpKovoYjU5dMdyOSNPG0wdOJFIz3QLTAHWhL4XS20hDzg/2ImAm1tS7lS/Nn1bOGZRMHwPYdxvkf8mgp/DMlH8lH/SR9eqdL6KlqmtPt+oWOsWUXcyNH9DdXQhqGRcAHQkw+XZ4HmDRfgDj5lPcZyEmDTEFDBstEfl+F9YNNZ9u63WKebdBYuqgoya+Lk+W2yjRlf9Mk2NFCF+dxM5sR8YZCKG9xfM2A6Ojnt+BrxZ4vVG9Zh8QsbXtT/kI25Ns79Yoy+8VpnZtMnCDikRsCJCLrgbY/TrOI2pOOVhTTVWccqmHzNTrnoURhe9bWOEHVtyrirmHNKuIt5TjdxgZHEqYfcJ7oed6TKNlVJxT0cLkEqW1m+OoRV+HjTN2N7H7M+SXlVYZDVw==

**tool call: bash**

```
cd /workspace && sed -i 's/^nrep=40/nrep=25/; s/^N=3000/N=2000/' work/ivcal.py && nohup python3 work/ivcal.py > work/ivcal.out 2>work/ivcal.err &
echo started
```

## [60] tool

started


## [61] assistant

**[reasoning]**

> rt1.1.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

While that runs, let me write the final prediction script so a valid `predictions.csv` exists early and can be refined.



**tool call: bash**

```
cat > /workspace/work/final.py <<'EOF'
import sys; sys.path.insert(0,'/workspace/work')
import numpy as np, pandas as pd, est
from sim3 import prior_mix

NUC,NUSD,ASD = 5.0,0.7,0.4
IV_LEVEL=0.01
HEDGE=1.0
SEED=20240601
N=6000

def predict_block(x,m,comps,rng,level=IV_LEVEL,hedge=HEDGE,N=N):
    d=est.mixture_predictive(x,comps,rng,N=N)
    # optimal point estimate for average pinball loss: quantile of (10/m) empirical + (1-10/m) predictive
    w=10.0/m
    vals=np.concatenate([x,d]); wts=np.concatenate([np.full(len(x),w/len(x)),np.full(len(d),1-w)])
    o=np.argsort(vals); cdf=np.cumsum(wts[o]); cdf/=cdf[-1]
    taus=np.array([0.9,0.95,0.99])
    q=np.interp(taus,cdf,vals[o])
    if hedge!=1.0:
        med=np.median(d); q[2]=med+(q[2]-med)*hedge
    lo,hi=est.interval_q95(x,comps,rng,m,level=level)
    return q,lo,hi

def main(out='/workspace/predictions.csv', nuc=NUC,nusd=NUSD,asd=ASD,level=IV_LEVEL,hedge=HEDGE,seed=SEED,N=N):
    blocks=est.load(); ms=est.parse_m()
    comps=prior_mix(nuc,nusd,asd)
    rng=np.random.default_rng(seed)
    rows=[]
    for b,x in blocks:
        q,lo,hi=predict_block(x,ms[b],comps,rng,level,hedge,N)
        rows.append(dict(block=b,q90=q[0],q95=q[1],q99=q[2],lo=lo,hi=hi))
        rng=np.random.default_rng(seed+b)
    df=pd.DataFrame(rows).sort_values('block')
    df.to_csv(out,index=False,float_format='%.6g')
    print(df.describe().round(3)); print(df.head(8).round(3).to_string()); return df

if __name__=='__main__':
    main()
EOF
cd /workspace && time python3 work/final.py 2>/dev/null
```

## [62] tool


real	4m33.741s
user	4m29.663s
sys	0m4.052s

         block      q90      q95       q99       lo        hi
count  100.000  100.000  100.000   100.000  100.000   100.000
mean    50.500   58.011   80.556   155.801   30.533   180.704
std     29.011  100.372  139.253   270.154   54.941   307.827
min      1.000    0.501    0.769     1.665   -2.666     1.781
25%     25.750    6.570    9.012    17.188    3.344    19.053
50%     50.500   20.198   25.779    52.009   10.166    59.146
75%     75.250   66.075  106.089   183.434   34.453   217.738
max    100.000  588.003  794.674  1608.576  377.526  1711.147
   block      q90      q95       q99       lo        hi
0      1    0.594    0.802     1.665    0.392     1.781
1      2   65.450  107.941   258.972   21.778   344.893
2      3   52.604   74.276   131.348   18.224   162.455
3      4    4.000    4.956     8.368    2.941     9.555
4      5    2.087    2.662     4.680    1.477     6.343
5      6    4.002    5.772    11.523    2.165    12.368
6      7    3.686    5.193    10.532    1.856    12.108
7      8  588.003  794.674  1457.905  377.526  1711.147


## [63] assistant

**[reasoning]**

> rt1.1.8iu746QxFXnMsP8rs3iyCZ1/7rpctDZHjScvikONbC3Q6uCrMFF8jB/sXHzuslZmugFryYFvM2FLmryqxG3suK1HLWDoh/4Uh+YssLFeEG+KLwRITVz4hi0i2Sd8nPyo3IuZWTU6eyiUpXo97MIzvdeekzSemOmGuWRv3nVwz1PGRYswzndkeSJLLZ6jc3A=

A complete `predictions.csv` is now on disk. Let me check the interval calibration run.





**tool call: bash**

```
cd /workspace && cat work/ivcal.out 2>/dev/null | tail -20; echo '--- err:'; tail -2 work/ivcal.err
```

## [64] tool

coverage of 95th pct interval; rows=nominal level, cols=m_eff factor
level 0.025  m*1.00: norm=0.91 t5=0.87 t3=0.82 skewnorm=0.92 2piece=0.87 lognorm=0.83 mix=0.71 mixt2=0.90 skewt=0.82  m*0.50: norm=0.92 t5=0.88 t3=0.82 skewnorm=0.92 2piece=0.87 lognorm=0.83 mix=0.72 mixt2=0.90 skewt=0.83  m*0.25: norm=0.94 t5=0.88 t3=0.84 skewnorm=0.93 2piece=0.88 lognorm=0.85 mix=0.74 mixt2=0.92 skewt=0.83
level 0.010  m*1.00: norm=0.96 t5=0.92 t3=0.87 skewnorm=0.96 2piece=0.91 lognorm=0.90 mix=0.81 mixt2=0.95 skewt=0.87  m*0.50: norm=0.97 t5=0.92 t3=0.88 skewnorm=0.96 2piece=0.91 lognorm=0.90 mix=0.82 mixt2=0.95 skewt=0.88  m*0.25: norm=0.97 t5=0.94 t3=0.90 skewnorm=0.96 2piece=0.92 lognorm=0.90 mix=0.83 mixt2=0.96 skewt=0.88
level 0.005  m*1.00: norm=0.98 t5=0.94 t3=0.91 skewnorm=0.97 2piece=0.93 lognorm=0.92 mix=0.86 mixt2=0.97 skewt=0.90  m*0.50: norm=0.98 t5=0.94 t3=0.91 skewnorm=0.97 2piece=0.93 lognorm=0.92 mix=0.87 mixt2=0.97 skewt=0.91  m*0.25: norm=0.98 t5=0.96 t3=0.93 skewnorm=0.97 2piece=0.94 lognorm=0.93 mix=0.88 mixt2=0.97 skewt=0.92
level 0.003  m*1.00: norm=0.98 t5=0.95 t3=0.94 skewnorm=0.98 2piece=0.96 lognorm=0.95 mix=0.90 mixt2=0.98 skewt=0.92  m*0.50: norm=0.98 t5=0.96 t3=0.93 skewnorm=0.98 2piece=0.96 lognorm=0.95 mix=0.90 mixt2=0.98 skewt=0.93  m*0.25: norm=0.98 t5=0.97 t3=0.95 skewnorm=0.98 2piece=0.96 lognorm=0.96 mix=0.91 mixt2=0.98 skewt=0.94
average across truths:
level 0.025 {1.0: np.float64(0.849), 0.5: np.float64(0.855), 0.25: np.float64(0.867)}
level 0.010 {1.0: np.float64(0.906), 0.5: np.float64(0.911), 0.25: np.float64(0.919)}
level 0.005 {1.0: np.float64(0.931), 0.5: np.float64(0.934), 0.25: np.float64(0.942)}
level 0.003 {1.0: np.float64(0.949), 0.5: np.float64(0.953), 0.25: np.float64(0.96)}
--- err:


## [65] assistant

**[reasoning]**

> rt1.1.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

Coverage calibration: at nominal 95% I get ~85% actual, so the model needs a wider interval. Level 0.005 (99% nominal) gives ~93% actual, 0.003 gives ~95%. Let me set the interval level to 0.005 and now tune the q99 point estimate (hedging, given the 99:1 asymmetry).



**tool call: bash**

```
cat > /workspace/work/hedge.py <<'EOF'
import sys; sys.path.insert(0,'/workspace/work')
import numpy as np, est
from sim2 import gen, KINDS
from sim3 import prior_mix, alloc
rng=np.random.default_rng(31)
COMPS=prior_mix(5,0.7,0.4)
shapes=list({(round(sh.lognu,8),round(sh.a,8)):sh for w,sh in COMPS}.values())
CFG=[(h,mk) for h in [1.0,1.2,1.4,1.6] for mk in [True,False]]
res={c:{k:np.zeros(3) for k in KINDS} for c in CFG}
nrep=30; N=3000
for kind in KINDS:
    for rep in range(nrep):
        m=int(rng.integers(250,593)); pop=gen(kind,m,rng)
        x=pop[rng.choice(m,10,replace=False)]; qs=np.quantile(pop,[0.9,0.95,0.99])
        MU=[];SG=[];Z=[]
        for sh in shapes:
            mus,lss,P,dmu,dls=est.post_grid(x,sh)
            M=np.repeat(mus,len(lss)); L=np.tile(lss,len(mus))
            ii=rng.choice(P.size,size=N,p=P.ravel()); MU.append(M[ii]); SG.append(np.exp(L[ii])); Z.append(sh.rvs(N,rng))
        d=np.concatenate(MU)+np.concatenate(SG)*np.concatenate(Z)
        med=np.median(d)
        for h,mk in CFG:
            if mk:
                w=10/m; vals=np.concatenate([x,d]); wts=np.concatenate([np.full(10,w),np.full(len(d),1-w)])
                o=np.argsort(vals); cdf=np.cumsum(wts[o]); cdf/=cdf[-1]; q=np.interp([0.9,0.95,0.99],cdf,vals[o])
            else: q=np.quantile(d,[0.9,0.95,0.99])
            q=q.copy(); q[2]=med+(q[2]-med)*h
            for i,t in enumerate([0.9,0.95,0.99]):
                res[(h,mk)][kind][i]+=est.pinball_excess_pop(pop,q[i],t)/nrep
print('%-12s %8s  %s'%('cfg','mean',' '.join('%9s'%k for k in KINDS)))
for c in CFG:
    print('%-12s %8.4f  %s'%('h=%.1f mk=%d'%(c[0],c[1]),np.mean([res[c][k].sum() for k in KINDS]),' '.join('%9.3f'%res[c][k].sum() for k in KINDS)))
print()
print('per-tau breakdown (mean over truths)')
for c in CFG:
    print('%-12s'%('h=%.1f mk=%d'%(c[0],c[1])), np.round(np.mean([res[c][k] for k in KINDS],axis=0),4))
EOF
cd /workspace && nohup python3 work/hedge.py > work/hedge.out 2>work/hedge.err & echo started
```

## [66] tool

started


## [67] assistant

**[reasoning]**

> rt1.1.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

While that runs, let me choose the shape-prior hyperparameters by maximizing the predictive evidence on the real data (a proper marginal-likelihood criterion, using the cached 15-shape evidences).





**tool call: bash**

```
cd /workspace && python3 - <<'EOF'
import numpy as np, pickle
from scipy import stats
d=pickle.load(open('work/E15.pkl','rb')); E=d['E']; NUS=d['nus']; AS=d['As']
print(E.shape)
best=None
rows=[]
for nuc in [2.5,3,4,5,6,8,12]:
    for nusd in [0.3,0.5,0.7,0.9,1.1,1.5]:
        for asd in [0.0,0.2,0.35,0.5,0.7,1.0]:
            w=[]
            for nu in NUS:
                wn=stats.norm.pdf(np.log(nu),np.log(nuc),nusd)/nu
                for a in AS:
                    wa=stats.norm.pdf(a,0,asd) if asd>0 else (1.0 if a==0 else 0.0)
                    w.append(wn*wa)
            w=np.array(w); w/=w.sum()
            if w.min()<=0: continue
            logp=np.log(w)[None,:]+E; mx=logp.max(1,keepdims=True)
            ev=np.sum(np.log(np.exp(logp-mx).sum(1))+mx[:,0])
            rows.append((ev,nuc,nusd,asd))
rows.sort(reverse=True)
for r in rows[:12]: print('ev=%.2f nuc=%.1f nusd=%.2f asd=%.2f'%r)
EOF
```

## [68] tool

(100, 15)
ev=-3581.39 nuc=12.0 nusd=0.70 asd=1.00
ev=-3581.80 nuc=12.0 nusd=0.90 asd=1.00
ev=-3581.83 nuc=8.0 nusd=0.50 asd=1.00
ev=-3581.95 nuc=12.0 nusd=0.50 asd=1.00
ev=-3582.28 nuc=8.0 nusd=0.70 asd=1.00
ev=-3582.32 nuc=12.0 nusd=1.10 asd=1.00
ev=-3582.58 nuc=12.0 nusd=0.70 asd=0.70
ev=-3582.61 nuc=12.0 nusd=0.30 asd=1.00
ev=-3582.79 nuc=8.0 nusd=0.90 asd=1.00
ev=-3582.88 nuc=6.0 nusd=0.50 asd=1.00
ev=-3582.93 nuc=12.0 nusd=0.90 asd=0.70
ev=-3582.99 nuc=12.0 nusd=1.50 asd=1.00


## [69] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace && sleep 60; cat work/hedge.out 2>/dev/null; tail -2 work/hedge.err
```

## [70] tool

## [71] assistant

**tool call: bash**

```
cd /workspace && sleep 120; cat work/hedge.out 2>/dev/null; echo ---; tail -3 work/hedge.err
```

## [72] tool

---


## [73] assistant

**[reasoning]**

> rt1.1.odmQ7MK7o5YDLfijLcTvKixbOZfUn69eCmLKnifRgGwTNQb+T9tm2NUwEwCy9rf+XCL7KQbIYHaGWJcqucCqauqxlcGRmDflLS3pAepkqYy2ULZIXIb/rkH+JQq42UmVCoT39EOdcAN5A7kPsBEdsNZnEdvzutFSKveTMi/QHmy8Uy3iZotGtxFGe0aSG0ABfM+GZzP6TDIjuYWfG7Yk22SwrqRWxXL3AmZKqQ==

**tool call: bash**

```
cd /workspace && sleep 90; cat work/hedge.out; echo ---; ps aux | grep -c 'hedge.py'
```

## [74] tool

bash: line 1: ps: command not found

cfg              mean       norm        t5        t3  skewnorm    2piece   lognorm       mix     mixt2     skewt
h=1.0 mk=1     0.0634      0.061     0.044     0.052     0.026     0.059     0.057     0.089     0.060     0.123
h=1.0 mk=0     0.0634      0.061     0.044     0.052     0.026     0.059     0.057     0.089     0.060     0.123
h=1.2 mk=1     0.0657      0.069     0.052     0.057     0.029     0.061     0.053     0.091     0.061     0.118
h=1.2 mk=0     0.0657      0.069     0.052     0.057     0.029     0.061     0.053     0.091     0.061     0.118
h=1.4 mk=1     0.0710      0.078     0.060     0.066     0.034     0.066     0.053     0.097     0.065     0.120
h=1.4 mk=0     0.0710      0.078     0.060     0.066     0.034     0.066     0.053     0.097     0.065     0.120
h=1.6 mk=1     0.0778      0.086     0.070     0.075     0.038     0.072     0.055     0.106     0.072     0.125
h=1.6 mk=0     0.0778      0.086     0.070     0.075     0.038     0.072     0.055     0.106     0.072     0.125

per-tau breakdown (mean over truths)
h=1.0 mk=1   [0.0277 0.0222 0.0135]
h=1.0 mk=0   [0.0277 0.0222 0.0135]
h=1.2 mk=1   [0.0277 0.0222 0.0158]
h=1.2 mk=0   [0.0277 0.0222 0.0158]
h=1.4 mk=1   [0.0277 0.0222 0.0211]
h=1.4 mk=0   [0.0277 0.0222 0.0211]
h=1.6 mk=1   [0.0277 0.0222 0.0279]
h=1.6 mk=0   [0.0277 0.0222 0.0279]
---
0


## [75] assistant

**[reasoning]**

> rt1.1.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

Hedging doesn't help (my mixture predictive is already appropriately heavy), and including the 10 known values makes no material difference. Now let me replace the Monte-Carlo predictive quantiles with exact CDF inversion, which removes sampling noise for the q99 estimates.







**tool call: bash**

```
cd /workspace && cat >> work/est.py <<'EOF'

# ---------------- exact predictive quantiles (no Monte Carlo noise) ----------------
def build_grids(x, comps, ng=71, spread=5.0):
    out=[]
    for w,sh in comps:
        mus,lss,P,dmu,dls=post_grid(x,sh,ng=ng,spread=spread)
        MU=np.repeat(mus,len(lss)); LS=np.tile(lss,len(mus))
        out.append((MU,LS,P.ravel()))
    return out

def pred_cdf(q, comps, grids):
    s=0.0
    for (w,sh),(MU,LS,P) in zip(comps,grids):
        s+=w*np.dot(P, sh.cdf((q-MU)/np.exp(LS)))
    return s

def iv_cdf(q, comps, grids, m):
    k=float(np.clip(round(0.95*m),1,m)); a=k; b=m+1-k
    s=0.0
    for (w,sh),(MU,LS,P) in zip(comps,grids):
        F=sh.cdf((q-MU)/np.exp(LS))
        F=np.clip(F,1e-300,1-1e-16)
        s+=w*np.dot(P, special.betainc(a,b,F))
    return s

def invert_cdf(cdf, target, lo, hi, it=60):
    for _ in range(it):
        mid=0.5*(lo+hi)
        if cdf(mid)<target: lo=mid
        else: hi=mid
    return 0.5*(lo+hi)

def bracket(comps, grids):
    lo,hi=np.inf,-np.inf
    for (w,sh),(MU,LS,P) in zip(comps,grids):
        S=np.exp(LS)
        lo=min(lo,np.min(MU+S*sh.ppf(1e-7))); hi=max(hi,np.max(MU+S*sh.ppf(1-1e-7)))
    pad=hi-lo
    return lo-pad, hi+pad
EOF
python3 -c "
import sys,time; sys.path.insert(0,'work'); import est,numpy as np
from sim3 import prior_mix
b=est.load(); x=b[0][1]; m=427
comps=prior_mix(5,0.8,0.5)
t=time.time(); g=est.build_grids(x,comps); print('grids',round(time.time()-t,2))
lo,hi=est.bracket(comps,g)
t=time.time()
q=[est.invert_cdf(lambda z: est.pred_cdf(z,comps,g), tt, lo,hi) for tt in [0.9,0.95,0.99]]
iv=[est.invert_cdf(lambda z: est.iv_cdf(z,comps,g,m), tt, lo,hi) for tt in [0.003,0.997]]
print('time',round(time.time()-t,2),'q',np.round(q,3),'iv',np.round(iv,3),'m',m)
" 2>/dev/null
```

## [76] tool

grids 1.21
time 10.58 q [0.61  0.849 1.713] iv [0.326 2.341] m 427


## [77] assistant

**[reasoning]**

> rt1.1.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

Exact inversion is too slow with repeated scipy CDF calls. Let me benchmark a table-interpolated CDF and vectorize the bisection across targets.



**tool call: bash**

```
cd /workspace && python3 -c "
import numpy as np,time
from scipy import stats, special
z=np.random.default_rng(0).normal(size=5041)
t=time.time()
for _ in range(20): stats.t.cdf(z,2.5)
print('t.cdf 5041:',(time.time()-t)/20)
u=np.sort(np.concatenate([np.logspace(-9,-1,2000),np.linspace(0.1,0.9,4000),1-np.logspace(-1,-9,2000)]))
zt=stats.t.ppf(u,2.5)
t=time.time()
for _ in range(20): np.interp(z,zt,u)
print('interp 5041:',(time.time()-t)/20)
t=time.time()
for _ in range(20): special.betainc(380,21,np.clip(stats.t.cdf(z,2.5),0,1))
print('betainc 5041:',(time.time()-t)/20)
"
```

## [78] tool

t.cdf 5041: 0.001168370246887207
interp 5041: 0.0003537416458129883
betainc 5041: 0.0016636013984680175


## [79] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace && cat >> work/est.py <<'EOF'

def build_grids_fast(x, comps, ng=61, spread=4.5, prune=1e-7):
    out=[]
    for w,sh in comps:
        mus,lss,P,dmu,dls=post_grid(x,sh,ng=ng,spread=spread)
        MU=np.repeat(mus,len(lss)); LS=np.tile(lss,len(mus)); p=P.ravel()
        o=np.argsort(-p); cs=np.cumsum(p[o])
        keep=o[:max(10,np.searchsorted(cs,1-prune)+1)]
        out.append((MU[keep],LS[keep],p[keep]/p[keep].sum()))
    return out

def cdf_many(qs, comps, grids, kind='pred', m=None):
    qs=np.atleast_1d(np.asarray(qs,float)); out=np.zeros(len(qs))
    for (w,sh),(MU,LS,P) in zip(comps,grids):
        F=sh.cdf((qs[:,None]-MU[None,:])/np.exp(LS)[None,:])
        if kind=='pred': out+=w*(F@P)
        else:
            k=float(np.clip(round(0.95*m),1,m))
            out+=w*(special.betainc(k,m+1-k,np.clip(F,1e-300,1-1e-16))@P)
    return out

def invert_many(cdf, targets, lo, hi, it=60):
    targets=np.asarray(targets,float)
    lo=np.full(len(targets),lo,float); hi=np.full(len(targets),hi,float)
    for _ in range(it):
        mid=0.5*(lo+hi); v=cdf(mid); below=v<targets
        lo=np.where(below,mid,lo); hi=np.where(below,hi,mid)
    return 0.5*(lo+hi)
EOF
python3 -c "
import sys,time; sys.path.insert(0,'work'); import est,numpy as np
from sim3 import prior_mix
b=est.load(); x=b[0][1]; m=427
comps=prior_mix(5,0.8,0.5)
t=time.time(); g=est.build_grids_fast(x,comps); print('grids',round(time.time()-t,2),'cells',[len(c[2]) for c in g][:5])
lo,hi=est.bracket(comps,g)
t=time.time()
q=est.invert_many(lambda z: est.cdf_many(z,comps,g,'pred'), [0.9,0.95,0.99], lo,hi)
iv=est.invert_many(lambda z: est.cdf_many(z,comps,g,'iv',m), [0.003,0.997], lo,hi)
print('time',round(time.time()-t,2),'q',np.round(q,4),'iv',np.round(iv,4))
print('slow version earlier: q [0.61 0.849 1.713] iv [0.326 2.341]')
" 2>/dev/null
```

## [80] tool

grids 1.21 cells [3352, 3551, 3421, 3438, 3717]
time 6.81 q [0.6095 0.8474 1.7086] iv [0.3267 2.315 ]
slow version earlier: q [0.61 0.849 1.713] iv [0.326 2.341]


## [81] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace && python3 -c "
import sys,time; sys.path.insert(0,'work'); import est,numpy as np
from sim3 import prior_mix
b=est.load(); ms=est.parse_m()
comps=prior_mix(5,0.8,0.5,nnu=5,na=3)
for ng,pr in [(41,1e-5),(61,1e-5),(81,1e-6)]:
    t=time.time(); out=[]
    for bb,x in b[:5]:
        g=est.build_grids_fast(x,comps,ng=ng,prune=pr); lo,hi=est.bracket(comps,g)
        q=est.invert_many(lambda z: est.cdf_many(z,comps,g,'pred'),[0.9,0.95,0.99],lo,hi)
        iv=est.invert_many(lambda z: est.cdf_many(z,comps,g,'iv',ms[bb]),[0.003,0.997],lo,hi)
        out.append(np.concatenate([q,iv]))
    print('ng=%d prune=%g  %.2fs/block'%(ng,pr,(time.time()-t)/5)); print(np.round(np.array(out),4))
" 2>/dev/null
```

## [82] tool

ng=41 prune=1e-05  1.95s/block
[[6.157000e-01 8.516000e-01 1.714300e+00 3.343000e-01 2.159100e+00]
 [6.518850e+01 1.112442e+02 2.777442e+02 1.340830e+01 4.905979e+02]
 [4.756380e+01 6.997620e+01 1.336568e+02 1.426770e+01 1.947606e+02]
 [4.032600e+00 5.138600e+00 9.190600e+00 2.712300e+00 1.174590e+01]
 [2.036000e+00 2.603600e+00 4.639500e+00 1.386400e+00 9.003400e+00]]
ng=61 prune=1e-05  3.28s/block
[[6.155000e-01 8.513000e-01 1.713700e+00 3.340000e-01 2.156100e+00]
 [6.518560e+01 1.112441e+02 2.778080e+02 1.330850e+01 4.905923e+02]
 [4.753290e+01 6.991680e+01 1.335493e+02 1.426990e+01 1.943713e+02]
 [4.031800e+00 5.137500e+00 9.187400e+00 2.711700e+00 1.172760e+01]
 [2.036200e+00 2.604300e+00 4.645800e+00 1.386100e+00 9.134100e+00]]
ng=81 prune=1e-06  5.35s/block
[[6.156000e-01 8.514000e-01 1.713900e+00 3.340000e-01 2.156400e+00]
 [6.515800e+01 1.111703e+02 2.774965e+02 1.335010e+01 4.889092e+02]
 [4.753210e+01 6.993140e+01 1.336005e+02 1.426570e+01 1.945450e+02]
 [4.032300e+00 5.138200e+00 9.189300e+00 2.711800e+00 1.173470e+01]
 [2.036000e+00 2.603300e+00 4.633500e+00 1.386700e+00 8.915900e+00]]


## [83] assistant

**[reasoning]**

> rt1.1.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

Fast inversion is accurate and matches the slow version. Now let me write the final prediction pipeline with the settled choices.



**tool call: bash**

```
cat > /workspace/work/final.py <<'EOF'
import sys; sys.path.insert(0,'/workspace/work')
import numpy as np, pandas as pd, est
from sim3 import prior_mix

NUC,NUSD,ASD = 5.0,0.8,0.5      # shape prior hyper-parameters
IV_LEVEL     = 0.003           # nominal level -> ~95% actual coverage across plausible shapes
NG,PRUNE     = 61,1e-5
TAUS=np.array([0.9,0.95,0.99])

def predict_block(x,m,comps):
    g=est.build_grids_fast(x,comps,ng=NG,prune=PRUNE)
    lo,hi=est.bracket(comps,g)
    # point estimates: tau-quantile of (10/m)*empirical + (1-10/m)*predictive   [optimal for avg pinball loss]
    w=10.0/m
    def pt_cdf(q):
        F=est.cdf_many(q,comps,g,'pred')
        emp=np.mean(np.asarray(x)[None,:]<=np.atleast_1d(q)[:,None],axis=1)
        return w*emp+(1-w)*F
    q=est.invert_many(pt_cdf,TAUS,lo,hi)
    iv=est.invert_many(lambda z: est.cdf_many(z,comps,g,'iv',m),[IV_LEVEL,1-IV_LEVEL],lo,hi)
    return q,iv

def main(out='/workspace/predictions.csv'):
    blocks=est.load(); ms=est.parse_m()
    comps=prior_mix(NUC,NUSD,ASD,nnu=5,na=3)
    rows=[]
    for b,x in blocks:
        q,iv=predict_block(x,ms[b],comps)
        rows.append(dict(block=b,q90=q[0],q95=q[1],q99=q[2],lo=iv[0],hi=iv[1]))
    df=pd.DataFrame(rows).sort_values('block')
    assert len(df)==100 and df.block.tolist()==list(range(1,101))
    assert (df.q90<df.q95).all() and (df.q95<df.q99).all() and (df.lo<df.hi).all()
    df.to_csv(out,index=False,float_format='%.6g')
    print(df.describe().round(3).to_string()); print(df.head(6).round(3).to_string())
    return df

if __name__=='__main__':
    main()
EOF
cd /workspace && time python3 work/final.py 2>/dev/null
```

## [84] tool

## [85] assistant

**tool call: bash**

```
cd /workspace && nohup python3 work/final.py > work/final.out 2>work/final.err & echo started; sleep 240; cat work/final.out; tail -3 work/final.err
```

## [86] tool

started


## [87] assistant

**[reasoning]**

> rt1.1.NgOGhKcSswQOE1ZaB2tdS0kvaA27/JuAiRyJOvnq4aA9azfxwpE93DW27S9T9u6w/CyW3ILCdR9MHuMZT7ZFcM2G/WUPZLEe3fZkuUp6LVHBbbZUNRz/SYvhnFdIGg+04cknR6UjpqbxZGmn57sBBdUedtLXsHqFfYxficNSvmGETx+z2gxxZWt7dl8LxVOTimzUXI45WJWjiO3tU032ewQYI7sZAosAfnbY5Vwp2ZLJSnqfn7JKfT9rl8+tjH+YC0n5h5Vbw1ZrD93Amq/glGgM/j55b6+UaTnDMiKwLfksMiVOEFfWxYUeOp4+w99Z7duI901zucR+7fWYQ3OR4Kgw+h59q7bXFeBymrDUSMYKDqp/GAMoMD2HNjrDxQPcEwaP3T9+0M/wfoZw5et6rsn2g72XVO/41CFZ3NEEOYiANKLUV2VMihsbVjPGdvsoo/tWK0F/QwAq6/xBWrmvkSiWSa8WrlbHnoVTirJZA21Ow/f/4ksaADkoetRaCBApissSUW/CkrKhYuWw5ANPqTDm5RWL3iQKlpjwblJtt5pH8nbuxSyMTcXSE8ExPLgsXqxD9Jnex9UmI5PjuYQtvkO13CIVtZnSymQcQM1cRBPhltylG/l0gxXrs6N7tGhtLoqSUhcKZVfixPyBQy/H5H69Re0pPQHDAfDAVA1j2dNev/5oLHac4cvmA/GeApAvyH4KvNKyuLxaye+BZzjm1U+RbF2lm3zA5CDDsYfZuSkzNKrnBrAxVyeMkxPJobBcLgixwCtYXpMn7gIcYCbbGSwy+kzSP03yfg7+HEcxDHJFTRdFrBFNh3EUtkPEgHOJeLHzgjiCFKi8PWCQHWhbIYsfb9Gf8x5CSdWdizJJsY9diYnzpCyAdmWisLur6h7fB/b2nHBrBSpGegdGI13TFbCqWXCraTB6Gwr1ZR6AqkodyEUIXK9O5im70gBbMv0YvhgQ8/swi50cyALWBlt2/cqistASAdwrvrdz5Zxgb2GKyvAL0qNJNY7qQ0808SAzjIq4me0lfHphVlwZjR4FwG5JfHGVBx0Y8dFMF/ntuo/hWs4BNyFb/wzK2t1YI4wE0vuVJ0FgoEbuXQGY+VQk5WEDbAcE6/XeWFJzsycsBY4AsrdEko2SUbxelkkFCKkaEMbujZ/rF4TzewbBx+ri1VsAqdCAspbXYvy92SZMOUiuBKy5hK/K+SsvSNtFOO4TjcSX8xVa8NHBdkPxgpum/RxSqRV8s83wob2O8MzcneLUSXz49IfeySesbcES2aEk1sBfNi6R3mQlAYP+MrCm7pVl50PQjg==

**tool call: bash**

```
cd /workspace && sleep 150; cat work/final.out; tail -3 work/final.err
```

## [88] tool

         block      q90      q95       q99       lo        hi
count  100.000  100.000  100.000   100.000  100.000   100.000
mean    50.500   57.745   81.234   164.407   25.498   240.290
std     29.011  100.596  141.217   285.274   47.083   407.026
min      1.000    0.474    0.769     1.696   -4.972     2.156
25%     25.750    6.557    8.819    17.383    2.531    24.847
50%     50.500   20.337   27.151    52.400    8.874    75.571
75%     75.250   66.110  108.330   201.794   26.290   265.569
max    100.000  601.340  812.196  1635.625  327.920  2291.142
   block     q90      q95      q99      lo       hi
0      1   0.608    0.842    1.696   0.334    2.156
1      2  62.781  108.221  272.093  13.309  490.592
2      3  48.429   73.012  132.203  14.270  194.371
3      4   3.976    5.068    9.051   2.712   11.728
4      5   2.014    2.576    4.594   1.386    9.134
5      6   4.182    5.873   12.218   1.614   16.807


## [89] assistant

**[reasoning]**

> rt1.1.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

**tool call: bash**

```
cd /workspace && head -3 predictions.csv && wc -l predictions.csv && python3 -c "
import pandas as pd, numpy as np
d=pd.read_csv('predictions.csv')
print(d.columns.tolist(), len(d), d.block.tolist()==list(range(1,101)))
print('q90<q95<q99 all:',((d.q90<d.q95)&(d.q95<d.q99)).all(),' lo<hi all:',(d.lo<d.hi).all())
print('q95 inside [lo,hi]:',((d.lo<=d.q95)&(d.q95<=d.hi)).sum(),'/100')
print('nan:',d.isna().sum().sum(),' non-finite:', (~np.isfinite(d[['q90','q95','q99','lo','hi']].values)).sum())
print(d[d.hi==d.hi.max()].round(2).to_string(index=False))
"
```

## [90] tool

block,q90,q95,q99,lo,hi
1,0.608321,0.842361,1.69606,0.333976,2.15611
2,62.7815,108.221,272.093,13.3085,490.592
101 predictions.csv
['block', 'q90', 'q95', 'q99', 'lo', 'hi'] 100 True
q90<q95<q99 all: True  lo<hi all: True
q95 inside [lo,hi]: 100 /100
nan: 0  non-finite: 0
 block    q90   q95     q99     lo      hi
     8 601.34 812.2 1609.89 327.92 2291.14


## [91] assistant

**[reasoning]**

> rt1.1.nCtYO5iI1VPKVgfMmlpq/kuGw32RXfSKsLQRVtlLK5tGrzdyJqqFMZ9ubFzdQPPE+B2kwLX0ZGJqI7I/ijtnpOjS4++tk9GZ5d/a2gkS0l8pt8WR6RdC99by5Vt/dp7d7k1jjwUiBgTY23vNZmToBXN8dFibvx93cYsmXscIDr8uziUuIhY98LFX3AXU4BfKbatBFm6ljVTWmkYUJEIQy62EmMXI+JtmhyfIhb3+/4OcoLeYoX5HXJzssyW/EEt0SaqiDHRxhxrBr8gRzNA1smuSolRiZYZJrMwHwmQ9nUSEqJCS23tzSv30uJkqmb084SSGEVl1HcxBi95OHVs5jxCJFF/5816+hge88OhLv7evRPY5m+YLg7jj23HEF3M2FyKPALKmfxA5e/i3yMNvkuanNAFPQ9I+Az2xyrd2SnfDStsBh/ypeQrtbYgSiETsDqb/gY9dJgfmEDL9srQowM7l+E8cieVtkp7TS2YEM0C0Xzl7WWnFBf2Uxt9zc3q7p5GhnMsvYd77LH3Ix3jUoNR3TthhBySXerLDwLUKMaSRbSWZg3slyenxRDelUwSD0uoNb7ozEitO/fStPjEWR4vkqL7P54m5WTsghxq3fqa8qNmGGqBFjMki9qndzAu3nWZStMzCG/IKILa8qF1s/PD9mgVntLWq97PaDm0gDraaz9UIXicOfbNR9qTKxerjUOdfiwLk4qsraQHfYLe/3vfnxHMYMseCqluq

The file is complete and internally consistent. One last robustness check: how much do the answers move if the shape prior's center changes?





**tool call: bash**

```
cd /workspace && timeout 900 python3 -c "
import sys; sys.path.insert(0,'work'); import est,numpy as np
from sim3 import prior_mix
from final import predict_block
b=est.load(); ms=est.parse_m()
for nuc in [3,5,8]:
    comps=prior_mix(nuc,0.8,0.5,nnu=5,na=3)
    out=np.array([np.concatenate(predict_block(x,ms[bb],comps)) for bb,x in b[:8]])
    print('nuc=%.0f'%nuc, np.round(out,3).tolist())
" 2>/dev/null
```

## [92] tool

nuc=3 [[0.62, 0.878, 1.854, 0.337, 2.245], [62.398, 109.049, 284.526, 14.202, 452.535], [40.242, 62.557, 123.96, 13.962, 186.097], [4.047, 5.234, 9.756, 2.769, 12.158], [1.932, 2.44, 4.351, 1.379, 7.635], [4.224, 6.072, 13.301, 1.565, 17.472], [3.677, 5.367, 11.952, 1.506, 16.836], [613.002, 843.744, 1751.394, 331.105, 2392.136]]
nuc=5 [[0.608, 0.842, 1.696, 0.334, 2.156], [62.781, 108.221, 272.093, 13.309, 490.592], [48.429, 73.012, 132.203, 14.27, 194.371], [3.976, 5.068, 9.051, 2.712, 11.728], [2.014, 2.576, 4.594, 1.386, 9.134], [4.182, 5.873, 12.218, 1.614, 16.807], [3.655, 5.229, 11.077, 1.511, 16.4], [601.34, 812.196, 1609.889, 327.92, 2291.142]]
nuc=8 [[0.592, 0.788, 1.437, 0.319, 2.033], [64.088, 108.268, 257.797, 12.031, 575.324], [60.628, 85.975, 140.618, 15.448, 202.13], [3.864, 4.81, 7.852, 2.648, 10.871], [2.174, 2.84, 5.233, 1.399, 12.166], [4.119, 5.569, 10.4, 1.724, 15.47], [3.624, 5.017, 9.631, 1.526, 15.531], [583.555, 764.183, 1371.64, 324.163, 2122.239]]


## [93] assistant

**[reasoning]**

> rt1.1.is0Aj70RdijYqSQ4dQu7CWuKgDI5qQXbywRajRrMZrK033hILGuDdUMGQnWFZ7opRDvBLue3CvSFl6LZ+pO7902t70e/sCV5/15dpWYaRiEPAa3/VBYlQPzjyZq6/i6sUgwDroz7cxx/iI36OiKcoAxT8UdXbkrqbrijT534Xmjyo8kkESGokU1EPcMqyApheaca16+LoA7HfiMQkAwDbn8Rmjhomg2NyPui7c9mvDD6JiR9Dt0bYdK1vpmihUR+ZEgK53nn/NaruDKHaFNrseo50kTCEdQQP/z1JYeUuqFgDPW05E7hIhG5lNQ2vx+HJyjBa/birRuO3tJ1DrK+mbQ4IapvIuIg9YP0nOAsGSH+lx4/LEJfikGBf5vXK9YqlgbmtWSSCel/zESXVSAmyLtZaIy7ET9pKdjRgiEYtykOPllkXSojRn0LQ+71RIiqY8uAki/u32rCZnk1lwBrLopSWWuWxpZK73+Qec/tGZuqesQI3dBvbP7iwIWGE0xe1QskMrxuJ4T+3ZaRaYl+WExirkVmmtxbfCdemYSdkIAmrheSD0gBcpqNWvf4GsUZssnIjjkD4KRSb+kWEvw/uWo2rdF6i8w6uBBrD+bBwo9qVAFyehsnhKz9Pu6TSP76kHfq24gTVCwgN315UNAwCOH5LGnKq/xBQhQ7ZklCCrRsXSim/Qo2suaMSG4U/M/Qk0cMW629feeOs8LhLAKVf+F4bJicR28LxMJal7YW+VexfTcaqvAVSMIV3k+VYfNCZFuWABof8mAuNhBYa9ZIgiKUvmN6AwMDtZ4xvG4IQZP+EpZKe9KsaBArwuVgI1M/rWgWoo36lNI9sbdFw7Jqk5K4rAeYMh1PN0leRfXajep1/DY/EwZbw1FD0JJouLBocQ4RCPoUfYFSk0nMARRb9rIsDnpiRYiR849diPgM1w+xjwQ5/c1VtK1g3GR+5hBdpUVjV8cFxN25Rpcgi0ZnNCGRAMOh6vDnouV9kbZex0cZQdR+6kjMHrvGPUKGyrKkXPeIfspmgP7g0ysuwWUjkGLosTIjfMuChbhBtvjbOvOT5VPQToh/K8Pyr4ap4/1tE7+MNixdnG3Dqew3yunsDpUHoyeQnPjbasdLlQFKKKAQ1wlAQGc+41dMk7DqBCp/LfW0dAuToJKskpBLjBHUPpEjyycjLAH1VRkg/K3tuIe2WJZ6eybOWnoOmw89rUsOssVqRSp0pVAoC3SZRKaT50j2b5MOxfOIkgkrFaYPBdYqXJJiYSV8GWIokhnbJ2t4BiyQoAN2AaHG+/v5LjHc3T15kVZ6ECHb1P8Ioz0qRWN3uKTjzpkLzUvIMnHp7x/2UfjPb8Idaq00B5Fs8bH6nkjZXfuCaQIGR17F3zgj1m6Kx9KrZTXhGd5z2dGwbmH2DOPEgQQWYVWuP8MrJvRSi0NmeZLayitFPN52zo/CflM=

**tool call: bash**

```
cd /workspace && python3 -c "
import sys; sys.path.insert(0,'work'); import est,numpy as np
m=est.parse_m(); v=np.array(list(m.values())); print(len(m), v.min(), v.max(), v.mean().round(1))
" && ls -la predictions.csv
```

## [94] tool

100 250 592 340.4
-rw-r--r-- 1 root root 4269 Dec 17 14:54 predictions.csv


## [95] assistant

`predictions.csv` is complete: 100 rows, header `block,q90,q95,q99,lo,hi`, no missing blocks.

**Approach**

- **Model.** Each block is a location–scale family (the multiplier is positive, so only location/scale are block-specific). The shape is a shared prior: a mixture of *two-piece t* distributions over tail index ν and skew, standardized to median 0 / MAD 1. I calibrated the prior's center against the real data using scale-free per-block statistics (max/range in MAD units), which pointed to a t₅-like population shape with real heterogeneity across blocks.
- **Per-block posterior.** For each block and shape, I computed the exact posterior of (μ, log σ) on a 2-D grid. I first used a Laplace approximation, but it understated scale uncertainty at n=10 (95% interval coverage was only ~80% even under a correct normal model), so I replaced it.
- **Point estimates.** For an average pinball loss over the population, the optimum is the τ-quantile of `(10/m)·empirical + (1−10/m)·predictive`. I computed these by exact CDF inversion rather than Monte Carlo, so q99 isn't contaminated by sampling noise.
- **Interval.** For each posterior draw I simulate the finite-population order statistic (probability level ~ Beta(0.95m, 0.05m+1)), giving the posterior of the *population* 95th percentile rather than of a single new value. I checked coverage by simulation across nine truth families; at a nominal 95% interval the actual coverage was ~85%, so the reported interval uses a 0.3%/99.7% predictive level, which calibrates to ≈95% actual coverage.

**Validation.** I built a simulation harness scoring excess pinball loss against known populations (m sampled 250–592, 10 drawn without replacement). It confirmed that the shape choice barely moves q90/q95 but swings q99 by ~35%, that hedging q99 beyond the predictive quantile only hurts, and that all reasonable shape priors land within a few percent of each other. Sensitivity to the prior's center is ~5–10% on q90/q95 and ~20% on q99.

## [96] user

Please proceed to the next step using your best judgement.

## [97] assistant

**[reasoning]**

> rt1.1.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

The deliverable is complete, so the remaining step is to verify and submit it. Let me re-check the file one final time and submit its contents.



**tool call: bash**

```
cd /workspace && python3 -c "
import pandas as pd
d=pd.read_csv('predictions.csv')
assert d.columns.tolist()==['block','q90','q95','q99','lo','hi']
assert len(d)==100 and d.block.tolist()==list(range(1,101)) and d.notna().all().all()
assert ((d.q90<d.q95)&(d.q95<d.q99)&(d.lo<d.hi)).all()
print('verified: 100 rows, exact header, monotone, no NaN')
" && cat predictions.csv
```

## [98] tool

verified: 100 rows, exact header, monotone, no NaN
block,q90,q95,q99,lo,hi
1,0.608321,0.842361,1.69606,0.333976,2.15611
2,62.7815,108.221,272.093,13.3085,490.592
3,48.4287,73.0118,132.203,14.2699,194.371
4,3.97625,5.06814,9.05138,2.71168,11.7276
5,2.01395,2.5758,4.5936,1.38612,9.13413
6,4.18222,5.87282,12.2177,1.61377,16.8066
7,3.65533,5.22934,11.0767,1.51083,16.3996
8,601.34,812.196,1609.89,327.92,2291.14
9,116.759,137.26,214.167,80.8645,261.305
10,11.5983,17.2495,34.4788,3.23215,49.584
11,7.97204,17.2588,45.8328,-4.97182,66.2186
12,25.2348,34.4108,67.6131,14.7033,94.9079
13,17.4218,22.3874,39.03,11.1255,48.8205
14,4.17981,5.56359,10.6419,2.46859,13.5871
15,8.68876,11.2772,20.7861,5.00999,28.2045
16,403.99,602.24,1100.59,90.7683,1531.15
17,22.7544,32.1745,61.5698,8.42716,85.4813
18,7.67608,9.61701,16.6975,5.27587,22.8369
19,566.22,795.324,1635.63,253.952,2196.89
20,50.1426,70.636,145.709,24.5601,222.443
21,4.35879,5.82573,10.4154,2.5517,15.4696
22,25.2582,33.5996,64.8355,13.4582,86.3361
23,89.3091,129.216,271.875,40.8369,454.022
24,6.6271,9.24682,19.0124,2.95805,29.0343
25,187.117,291.194,675.535,22.0358,908.059
26,91.587,108.657,172.608,65.3662,218.805
27,5.66946,7.85638,15.9838,2.39659,22.1216
28,0.474361,0.768683,1.82986,0.137651,4.63275
29,56.575,88.6612,203.62,18.6513,318.663
30,8.60781,13.8994,30.9577,1.98875,44.0122
31,136.864,188.793,380.129,78.0599,603.881
32,82.911,117.203,240.756,28.283,313.141
33,8.14782,14.3767,33.2545,0.573909,62.7198
34,12.7371,18.0348,36.8389,6.15204,60.8902
35,0.947948,1.38326,2.96622,0.417116,4.09208
36,9.90591,12.6969,23.7871,5.09813,33.2835
37,90.7866,113.42,196.36,60.4849,253.51
38,5.14601,6.91657,13.3111,2.94175,17.8001
39,1.591,2.53219,6.14629,-0.0972785,8.93405
40,21.4057,32.727,74.9076,4.70641,100.623
41,322.857,473.074,1033.35,112.305,1521.51
42,184.982,254.402,499.433,97.1114,697.042
43,6.34665,8.61047,17.1785,2.8881,23.982
44,44.7856,53.7973,86.81,33.7757,108.732
45,99.3257,140.114,294.56,38.6119,440.359
46,66.3801,118.83,281.724,0.670572,509.886
47,124.037,163.78,308.527,60.4078,411.058
48,40.2052,61.3576,141.092,12.4441,212.717
49,5.66505,6.81294,10.9999,4.20606,13.9831
50,17.2476,24.2226,49.6432,9.52328,94.6964
51,26.8427,37.2513,74.5289,13.8164,114.619
52,86.5853,110.796,201.185,53.5352,251.748
53,62.0713,88.1404,183.003,27.8233,253.192
54,5.66896,8.30206,17.8772,0.252067,25.1352
55,16.9193,28.6546,65.9286,1.73211,105.977
56,1.34815,1.72151,3.08869,0.709267,4.02155
57,26.6059,35.3684,67.4999,14.405,99.3192
58,143.615,203.912,423.691,59.8108,595.234
59,4.10579,5.50978,10.6528,2.46815,15.6422
60,8.71258,10.7176,17.8298,6.15816,28.191
61,21.5774,25.1458,38.2257,17.2214,46.816
62,2.31948,3.71317,7.77038,0.454384,13.0259
63,210.236,293.159,598.709,108.849,1023.44
64,13.9918,19.5319,37.9845,5.93736,51.6964
65,100.048,127.914,236.277,48.6186,309.04
66,13.1937,16.4784,28.4182,9.04259,38.4766
67,63.7536,88.2498,176.595,34.2328,278.359
68,50.1571,78.3126,181.346,16.3503,257.229
69,29.817,42.3289,87.8163,10.4727,119.788
70,59.4994,81.5641,162.694,30.3419,219.101
71,2.33715,3.22572,6.5891,1.08998,8.54479
72,134.37,161.4,260.683,90.6424,379.542
73,19.2676,25.6476,49.7347,9.55498,65.2681
74,43.6416,59.1157,107.945,25.8626,147.402
75,6.98333,10.8718,25.2103,2.62021,45.575
76,10.541,16.8609,39.8722,2.76457,58.687
77,25.13,33.7222,66.0243,12.744,83.2441
78,10.5976,12.7218,20.533,8.03389,25.8676
79,71.8513,110.8,248.953,22.5306,404.9
80,6.08438,8.45409,17.252,1.91336,23.8278
81,15.2758,21.5635,44.7064,6.97321,65.6451
82,28.4484,52.9429,142.346,-2.39922,192.278
83,10.1251,14.0467,28.2383,3.38729,36.3727
84,5.54178,7.75652,15.8838,2.87867,22.1316
85,2.78075,3.34936,5.39013,2.12054,7.42478
86,5.81157,7.87265,14.2358,2.40247,19.2857
87,14.5623,18.4119,32.4868,8.70587,40.9868
88,73.0876,124.297,315.894,18.6399,736.929
89,66.02,99.5811,222.634,13.0262,305.014
90,6.65412,8.88857,17.4268,3.61411,25.444
91,34.618,48.7815,96.1122,17.86,159.016
92,1.84278,2.28948,3.98224,1.27025,5.98216
93,11.3371,13.8221,22.89,7.98219,28.0057
94,32.2615,37.0479,55.0646,25.3898,67.8974
95,131.527,179.329,355.99,73.4629,527.564
96,78.43,109.077,223.704,27.5727,314.154
97,195.881,273.879,572.009,84.6318,866.168
98,8.69486,14.3432,32.7567,1.25514,45.4183
99,5.97709,8.15592,14.9489,3.2469,23.1203
100,40.3163,57.9921,116.036,20.3678,199.511


## [99] assistant

**tool call: submit**

```
block,q90,q95,q99,lo,hi
1,0.608321,0.842361,1.69606,0.333976,2.15611
2,62.7815,108.221,272.093,13.3085,490.592
3,48.4287,73.0118,132.203,14.2699,194.371
4,3.97625,5.06814,9.05138,2.71168,11.7276
5,2.01395,2.5758,4.5936,1.38612,9.13413
6,4.18222,5.87282,12.2177,1.61377,16.8066
7,3.65533,5.22934,11.0767,1.51083,16.3996
8,601.34,812.196,1609.89,327.92,2291.14
9,116.759,137.26,214.167,80.8645,261.305
10,11.5983,17.2495,34.4788,3.23215,49.584
11,7.97204,17.2588,45.8328,-4.97182,66.2186
12,25.2348,34.4108,67.6131,14.7033,94.9079
13,17.4218,22.3874,39.03,11.1255,48.8205
14,4.17981,5.56359,10.6419,2.46859,13.5871
15,8.68876,11.2772,20.7861,5.00999,28.2045
16,403.99,602.24,1100.59,90.7683,1531.15
17,22.7544,32.1745,61.5698,8.42716,85.4813
18,7.67608,9.61701,16.6975,5.27587,22.8369
19,566.22,795.324,1635.63,253.952,2196.89
20,50.1426,70.636,145.709,24.5601,222.443
21,4.35879,5.82573,10.4154,2.5517,15.4696
22,25.2582,33.5996,64.8355,13.4582,86.3361
23,89.3091,129.216,271.875,40.8369,454.022
24,6.6271,9.24682,19.0124,2.95805,29.0344
25,187.117,291.194,675.535,22.0358,908.059
26,91.587,108.657,172.608,65.3662,218.805
27,5.66946,7.85638,15.9838,2.39659,22.1216
28,0.474361,0.768683,1.82986,0.137651,4.63275
29,56.575,88.6612,203.62,18.6513,318.663
30,8.60781,13.8994,30.9577,1.98875,44.0122
31,136.864,188.793,380.129,78.0599,603.881
32,82.911,117.203,240.756,28.283,313.141
33,8.14782,14.3767,33.2545,0.573909,62.7198
34,12.7371,18.0348,36.8389,6.15204,60.8902
35,0.947948,1.38326,2.96622,0.417116,4.09208
36,9.90591,12.6969,23.7871,5.09813,33.2835
37,90.7866,113.42,196.36,60.4849,253.51
38,5.14601,6.91657,13.3111,2.94175,17.8001
39,1.591,2.53219,6.14629,-0.0972785,8.93405
40,21.4057,32.727,74.9076,4.70641,100.623
41,322.857,473.074,1033.35,112.305,1521.51
42,184.982,254.402,499.433,97.1114,697.042
43,6.34665,8.61047,17.1785,2.8881,23.982
44,44.7856,53.7973,86.81,33.7757,108.732
45,99.3257,140.114,294.56,38.6119,440.359
46,66.3801,118.83,281.724,0.670572,509.886
47,124.037,163.78,308.527,60.4078,411.058
48,40.2052,61.3576,141.092,12.4441,212.717
49,5.66505,6.81294,10.9999,4.20606,13.9831
50,17.2476,24.2226,49.6432,9.52328,94.6964
51,26.8427,37.2513,74.5289,13.8164,114.619
52,86.5853,110.796,201.185,53.5352,251.748
53,62.0713,88.1404,183.003,27.8233,253.192
54,5.66896,8.30206,17.8772,0.252067,25.1352
55,16.9193,28.6546,65.9286,1.73211,105.977
56,1.34815,1.72151,3.08869,0.709267,4.02155
57,26.6059,35.3684,67.4999,14.405,99.3192
58,143.615,203.912,423.691,59.8108,595.234
59,4.10579,5.50978,10.6528,2.46815,15.6422
60,8.71258,10.7176,17.8298,6.15816,28.191
61,21.5774,25.1458,38.2257,17.2214,46.816
62,2.31948,3.71317,7.77038,0.454384,13.0259
63,210.236,293.159,598.709,108.849,1023.44
64,13.9918,19.5319,37.9845,5.93736,51.6964
65,100.048,127.914,236.277,48.6186,309.04
66,13.1937,16.4784,28.4182,9.04259,38.4766
67,63.7536,88.2498,176.595,34.2328,278.359
68,50.1571,78.3126,181.346,16.3503,257.229
69,29.817,42.3289,87.8163,10.4727,119.788
70,59.4994,81.5641,162.694,30.3419,219.101
71,2.33715,3.22572,6.5891,1.08998,8.54479
72,134.37,161.4,260.683,90.6424,379.542
73,19.2676,25.6476,49.7347,9.55498,65.2681
74,43.6416,59.1157,107.945,25.8626,147.402
75,6.98333,10.8718,25.2103,2.62021,45.575
76,10.541,16.8609,39.8722,2.76457,58.687
77,25.13,33.7222,66.0243,12.744,83.2441
78,10.5976,12.7218,20.533,8.03389,25.8676
79,71.8513,110.8,248.953,22.5306,404.9
80,6.08438,8.45409,17.252,1.91336,23.8278
81,15.2758,21.5635,44.7064,6.97321,65.6451
82,28.4484,52.9429,142.346,-2.39922,192.278
83,10.1251,14.0467,28.2383,3.38729,36.3727
84,5.54178,7.75652,15.8838,2.87867,22.1316
85,2.78075,3.34936,5.39013,2.12054,7.42478
86,5.81157,7.87265,14.2358,2.40247,19.2857
87,14.5623,18.4119,32.4868,8.70587,40.9868
88,73.0876,124.297,315.894,18.6399,736.929
89,66.02,99.5811,222.634,13.0262,305.014
90,6.65412,8.88857,17.4268,3.61411,25.444
91,34.618,48.7815,96.1122,17.86,159.016
92,1.84278,2.28948,3.98224,1.27025,5.98216
93,11.3371,13.8221,22.89,7.98219,28.0057
94,32.2615,37.0479,55.0646,25.3898,67.8974
95,131.527,179.329,355.99,73.4629,527.564
96,78.43,109.077,223.704,27.5727,314.154
97,195.881,273.879,572.009,84.6318,866.168
98,8.69486,14.3432,32.7567,1.25514,45.4183
99,5.97709,8.15592,14.9489,3.2469,23.1203
100,40.3163,57.9921,116.036,20.3678,199.511
```

## [100] tool

block,q90,q95,q99,lo,hi
1,0.608321,0.842361,1.69606,0.333976,2.15611
2,62.7815,108.221,272.093,13.3085,490.592
3,48.4287,73.0118,132.203,14.2699,194.371
4,3.97625,5.06814,9.05138,2.71168,11.7276
5,2.01395,2.5758,4.5936,1.38612,9.13413
6,4.18222,5.87282,12.2177,1.61377,16.8066
7,3.65533,5.22934,11.0767,1.51083,16.3996
8,601.34,812.196,1609.89,327.92,2291.14
9,116.759,137.26,214.167,80.8645,261.305
10,11.5983,17.2495,34.4788,3.23215,49.584
11,7.97204,17.2588,45.8328,-4.97182,66.2186
12,25.2348,34.4108,67.6131,14.7033,94.9079
13,17.4218,22.3874,39.03,11.1255,48.8205
14,4.17981,5.56359,10.6419,2.46859,13.5871
15,8.68876,11.2772,20.7861,5.00999,28.2045
16,403.99,602.24,1100.59,90.7683,1531.15
17,22.7544,32.1745,61.5698,8.42716,85.4813
18,7.67608,9.61701,16.6975,5.27587,22.8369
19,566.22,795.324,1635.63,253.952,2196.89
20,50.1426,70.636,145.709,24.5601,222.443
21,4.35879,5.82573,10.4154,2.5517,15.4696
22,25.2582,33.5996,64.8355,13.4582,86.3361
23,89.3091,129.216,271.875,40.8369,454.022
24,6.6271,9.24682,19.0124,2.95805,29.0344
25,187.117,291.194,675.535,22.0358,908.059
26,91.587,108.657,172.608,65.3662,218.805
27,5.66946,7.85638,15.9838,2.39659,22.1216
28,0.474361,0.768683,1.82986,0.137651,4.63275
29,56.575,88.6612,203.62,18.6513,318.663
30,8.60781,13.8994,30.9577,1.98875,44.0122
31,136.864,188.793,380.129,78.0599,603.881
32,82.911,117.203,240.756,28.283,313.141
33,8.14782,14.3767,33.2545,0.573909,62.7198
34,12.7371,18.0348,36.8389,6.15204,60.8902
35,0.947948,1.38326,2.96622,0.417116,4.09208
36,9.90591,12.6969,23.7871,5.09813,33.2835
37,90.7866,113.42,196.36,60.4849,253.51
38,5.14601,6.91657,13.3111,2.94175,17.8001
39,1.591,2.53219,6.14629,-0.0972785,8.93405
40,21.4057,32.727,74.9076,4.70641,100.623
41,322.857,473.074,1033.35,112.305,1521.51
42,184.982,254.402,499.433,97.1114,697.042
43,6.34665,8.61047,17.1785,2.8881,23.982
44,44.7856,53.7973,86.81,33.7757,108.732
45,99.3257,140.114,294.56,38.6119,440.359
46,66.3801,118.83,281.724,0.670572,509.886
47,124.037,163.78,308.527,60.4078,411.058
48,40.2052,61.3576,141.092,12.4441,212.717
49,5.66505,6.81294,10.9999,4.20606,13.9831
50,17.2476,24.2226,49.6432,9.52328,94.6964
51,26.8427,37.2513,74.5289,13.8164,114.619
52,86.5853,110.796,201.185,53.5352,251.748
53,62.0713,88.1404,183.003,27.8233,253.192
54,5.66896,8.30206,17.8772,0.252067,25.1352
55,16.9193,28.6546,65.9286,1.73211,105.977
56,1.34815,1.72151,3.08869,0.709267,4.02155
57,26.6059,35.3684,67.4999,14.405,99.3192
58,143.615,203.912,423.691,59.8108,595.234
59,4.10579,5.50978,10.6528,2.46815,15.6422
60,8.71258,10.7176,17.8298,6.15816,28.191
61,21.5774,25.1458,38.2257,17.2214,46.816
62,2.31948,3.71317,7.77038,0.454384,13.0259
63,210.236,293.159,598.709,108.849,1023.44
64,13.9918,19.5319,37.9845,5.93736,51.6964
65,100.048,127.914,236.277,48.6186,309.04
66,13.1937,16.4784,28.4182,9.04259,38.4766
67,63.7536,88.2498,176.595,34.2328,278.359
68,50.1571,78.3126,181.346,16.3503,257.229
69,29.817,42.3289,87.8163,10.4727,119.788
70,59.4994,81.5641,162.694,30.3419,219.101
71,2.33715,3.22572,6.5891,1.08998,8.54479
72,134.37,161.4,260.683,90.6424,379.542
73,19.2676,25.6476,49.7347,9.55498,65.2681
74,43.6416,59.1157,107.945,25.8626,147.402
75,6.98333,10.8718,25.2103,2.62021,45.575
76,10.541,16.8609,39.8722,2.76457,58.687
77,25.13,33.7222,66.0243,12.744,83.2441
78,10.5976,12.7218,20.533,8.03389,25.8676
79,71.8513,110.8,248.953,22.5306,404.9
80,6.08438,8.45409,17.252,1.91336,23.8278
81,15.2758,21.5635,44.7064,6.97321,65.6451
82,28.4484,52.9429,142.346,-2.39922,192.278
83,10.1251,14.0467,28.2383,3.38729,36.3727
84,5.54178,7.75652,15.8838,2.87867,22.1316
85,2.78075,3.34936,5.39013,2.12054,7.42478
86,5.81157,7.87265,14.2358,2.40247,19.2857
87,14.5623,18.4119,32.4868,8.70587,40.9868
88,73.0876,124.297,315.894,18.6399,736.929
89,66.02,99.5811,222.634,13.0262,305.014
90,6.65412,8.88857,17.4268,3.61411,25.444
91,34.618,48.7815,96.1122,17.86,159.016
92,1.84278,2.28948,3.98224,1.27025,5.98216
93,11.3371,13.8221,22.89,7.98219,28.0057
94,32.2615,37.0479,55.0646,25.3898,67.8974
95,131.527,179.329,355.99,73.4629,527.564
96,78.43,109.077,223.704,27.5727,314.154
97,195.881,273.879,572.009,84.6318,866.168
98,8.69486,14.3432,32.7567,1.25514,45.4183
99,5.97709,8.15592,14.9489,3.2469,23.1203
100,40.3163,57.9921,116.036,20.3678,199.511


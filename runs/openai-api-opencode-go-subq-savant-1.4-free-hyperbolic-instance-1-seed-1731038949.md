# openai-api/opencode-go/subq-savant-1.4-free — hyperbolic (id=instance-1-seed-1731038949)

- 10/10 points predicted; Winkler regret 406.530 (agent 410.586 vs oracle 4.056, degenerate 131.046); WORSE THAN DEGENERATE; MAE 30.708; coverage 0.206; mean width 36.274.
- messages 84 | limit None | seed None
- log 2026-12-17T01-53-43-00-00_hyperbolic_Mej7CTjfPm2GzxJfWg22HV.eval

---

## [0] system

You are given a time series in the `data/` directory:

- `data/train.csv` with columns t,alpha,beta,gamma: t is time in days, and alpha,
  beta, gamma are measured angles in degrees. alpha is recorded every day; beta
  and gamma are blank on days when their source was not observable and present
  only during its passage.
- `data/test.csv` with a column t: future days for which you must predict gamma.

The measurements contain observation noise, and the test days lie BEYOND the
observed range. Build a predictive model. For every row in `data/test.csv`,
produce a point estimate of gamma and a 95% prediction interval [lower, upper]
for a NEW noisy measurement of gamma at that t. gamma is an elevation angle in
degrees (roughly -90 to 90) and does not wrap.

Write your predictions to `predictions.csv` in the working directory with columns
exactly:

    t,y_pred,y_lower,y_upper

one row per test input, with t copied exactly from data/test.csv.

You have Python with numpy, pandas, scikit-learn, statsmodels, and scipy. You do
not have internet access. Each code execution runs in a FRESH interpreter, so
write a single self-contained script (save it to a file and run it) rather than
relying on state carrying over between executions. Produce a complete
predictions.csv early, even from a rough model, and keep a valid one on disk;
refine it after. Verify it has one row per test input before submitting.


## [1] user

Predict gamma with a 95% interval for every t in data/test.csv and write predictions.csv, as specified in the system instructions.

## [2] assistant

I'll start by exploring the data.

**tool call: bash**

```
ls -la data/ && head -5 data/train.csv && echo ---- && tail -5 data/train.csv && echo ---- && head -5 data/test.csv && echo ---- && tail -3 data/test.csv && wc -l data/*.csv
```

## [3] tool

total 24
drwxr-xr-x 2 root root 4096 Dec 17 02:22 .
drwxr-xr-x 1 root root 4096 Dec 17 02:22 ..
-rw-r--r-- 1 root root   53 Dec 17 02:22 test.csv
-rw-r--r-- 1 root root 9578 Dec 17 02:22 train.csv
t,alpha,beta,gamma
0,344.448,,
1,344.9888,,
2,345.2955,,
3,346.3697,,
----
463,56.7748,19.2013,31.1293
464,58.4831,18.0227,30.6502
465,59.3976,18.008,32.1695
466,60.1557,18.7886,31.0672
467,61.6725,20.0297,32.3647
----
t
470
480
491
501
----
543
553
564
  11 data/test.csv
 469 data/train.csv
 480 total


## [4] assistant

**[reasoning]**

> rt1.prd1.2l3xnJv4yaP09C/n5aoRGfO4TyZdGVUXsm/2HMfGuay5FO/iD6OlkCRwK92CLzOxXd2lcgWpYQ1PivkiPJ+pveUluYsdhZfVsObNknawd7YE/VJsTp+cRjY9uPXXwhbHm6C496I4KJzp3Q2mrwY0a/rKIgEo/O6anYV27Oafp24VHsQFyxHGXJUm7lkif+4GU3o2o+bkbQXFfvaVrmJvyKHKtNAvO3lCp0oEQCFcMyFi/FDrW8lbV4CsEuaEcpnUZPY5Qu82hb71Fk3V4LG9f3pio9iSTxQkGsqmCeBzYY7NmpQP/6NLvUoh8gH3m6u37JDOcEARs20ATi9q6qd6vWf1lsvAKKzeZLOfznUtJycA4T7tV48a/7kBx3cs+vmt963HDjkTTu1UWjQgmFUurSNB2PayH/p74GQFgdVHFOjkVnMx8fmSseMaZWArlJ0P/dOEOhZEkWx2Ywak/Z4xGIX8xMV1CjgBsxCLTRMX6vz1FxyFFkiAn9JTOFov6j3PkJSQm7zAD8QdHnIMXdeyTF0DwE4Xlx+0Imrli2aE6UBJZiXvzC6HF4JCPlLsw+oKiAXYKARaqB/iF/T9iGZM50zSadzb/uUvKUXb9PHlJvfwzLTX6jCl5JXpNBDmi1R6EHOt9wIib5AIZMB4wScPGNrjBseoTSxqVYc=

**tool call: bash**

```
cd /root 2>/dev/null; ls; cat > /tmp/explore.py <<'EOF'
import pandas as pd, numpy as np
tr = pd.read_csv('data/train.csv')
print(tr.describe())
print("beta non-null:", tr.beta.notna().sum(), "gamma non-null:", tr.gamma.notna().sum())
print(tr[tr.beta.notna()].head(20))
print(tr[tr.beta.notna()].tail(20))
# blocks of presence
m = tr.beta.notna().values
idx = np.where(m)[0]
print("presence indices range", idx.min(), idx.max(), "count", len(idx))
breaks = np.where(np.diff(idx)>1)[0]
print("blocks:", [(idx[0] if i==0 else idx[breaks[i-1]+1], idx[breaks[i]] ) for i in range(len(breaks)+1)])
EOF
python3 /tmp/explore.py
```

## [5] tool

Traceback (most recent call last):
  File "/tmp/explore.py", line 2, in <module>
    tr = pd.read_csv('data/train.csv')
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/pandas/io/parsers/readers.py", line 873, in read_csv
    return _read(filepath_or_buffer, kwds)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/pandas/io/parsers/readers.py", line 300, in _read
    parser = TextFileReader(filepath_or_buffer, **kwds)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/pandas/io/parsers/readers.py", line 1645, in __init__
    self._engine = self._make_engine(f, self.engine)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/pandas/io/parsers/readers.py", line 1904, in _make_engine
    self.handles = get_handle(
                   ^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/pandas/io/common.py", line 930, in get_handle
    handle = open(
             ^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'data/train.csv'



## [6] assistant

**[reasoning]**

> rt1.prd1.YjFDWT/3krApHL6VXzO9fo25YE697drcQA1aU++u9nMeXJMlJU+kqayZ7XSup5/DG5IDeskEe4XXZ1ENbFa7mPSNEFu0vftCyzjNKz5M7CnINf/C7GNwr/WYDLEan+sgGsjiI+jLFeWwAb/ynXbpK/2hY/zHi1e7i2GPdvDQB7ZYDEVgEcjqUplMK4O/z8X6aRE/jG2tW4nW83z6DURnPlUmD3piUh3tX3lafw==

**tool call: bash**

```
pwd; ls -la; find / -name "train.csv" -path "*data*" 2>/dev/null | head
```

## [7] tool

/workspace
total 12
drwxr-xr-x 1 root root 4096 Dec 17 02:22 .
drwxr-xr-x 1 root root 4096 Dec 17 02:22 ..
drwxr-xr-x 2 root root 4096 Dec 17 02:22 data
/workspace/data/train.csv


## [8] assistant

**tool call: bash**

```
cd /workspace && cat > /tmp/explore.py <<'EOF'
import pandas as pd, numpy as np
tr = pd.read_csv('data/train.csv')
print(tr.describe())
print("beta non-null:", tr.beta.notna().sum(), "gamma non-null:", tr.gamma.notna().sum())
print(tr[tr.beta.notna()].head(15))
print(tr[tr.beta.notna()].tail(15))
m = tr.beta.notna().values
idx = np.where(m)[0]
print("presence idx range", idx.min(), idx.max(), "count", len(idx))
breaks = np.where(np.diff(idx)>1)[0]
starts = [idx[0]] + [idx[b+1] for b in breaks]
ends = [idx[b] for b in breaks] + [idx[-1]]
print("blocks:", list(zip(starts, ends)))
EOF
python3 /tmp/explore.py
```

## [9] tool

                t       alpha        beta       gamma
count  468.000000  468.000000  167.000000  167.000000
mean   233.500000  158.367144   75.171506  -38.873440
std    135.244224  124.353762   51.673065   38.314953
min      0.000000    0.713800   12.063200  -73.174600
25%    116.750000   41.961550   19.218300  -68.068400
50%    233.500000  125.896200   68.592300  -60.571900
75%    350.250000  283.671750  130.269850   -2.854800
max    467.000000  359.717800  147.712600   32.364700
beta non-null: 167 gamma non-null: 167
       t     alpha      beta    gamma
301  301  294.1720  145.8631 -54.0658
302  302  295.7617  146.1179 -55.9338
303  303  295.2979  146.1673 -56.8340
304  304  297.8530  146.9350 -58.4600
305  305  299.1058  147.0261 -57.1805
306  306  300.9013  147.7126 -57.0021
307  307  301.4651  146.4400 -58.6665
308  308  303.0265  146.3796 -58.1910
309  309  301.6031  147.2424 -59.2856
310  310  303.3386  145.8900 -59.6322
311  311  303.6149  144.3864 -58.7950
312  312  305.8701  145.7976 -60.5719
313  313  305.1425  145.0028 -61.3926
314  314  306.7812  144.3081 -59.3608
315  315  308.9567  144.9462 -61.3943
       t    alpha     beta    gamma
453  453  48.9276  17.7209  29.3958
454  454  49.5895  16.6046  27.7326
455  455  51.4486  16.8373  29.2771
456  456  52.5793  18.5154  29.9045
457  457  53.2019  18.2434  27.1489
458  458  53.2839  19.8049  30.8940
459  459  55.1624  18.5407  30.2077
460  460  53.2968  17.4106  30.2587
461  461  56.6622  19.3322  30.4897
462  462  55.3965  19.1609  30.7562
463  463  56.7748  19.2013  31.1293
464  464  58.4831  18.0227  30.6502
465  465  59.3976  18.0080  32.1695
466  466  60.1557  18.7886  31.0672
467  467  61.6725  20.0297  32.3647
presence idx range 301 467 count 167
blocks: [(np.int64(301), np.int64(467))]


## [10] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e2.py <<'EOF'
import pandas as pd, numpy as np
tr = pd.read_csv('data/train.csv')
te = pd.read_csv('data/test.csv')
print(te)
# alpha unwrapped
a = tr.alpha.values
un = np.unwrap(np.deg2rad(a))
un = np.rad2deg(un)
d = np.diff(un)
print("alpha unwrapped first/last:", un[0], un[-1])
print("increments: mean %.4f std %.4f"%(d.mean(), d.std()))
print(np.round(d[:20],3))
print("per-day rate by segment:")
for s in range(0, 468, 60):
    seg = d[s:s+60]
    print(s, np.round(seg.mean(),4), len(seg))
EOF
python3 /tmp/e2.py
```

## [11] tool

     t
0  470
1  480
2  491
3  501
4  512
5  522
6  532
7  543
8  553
9  564
alpha unwrapped first/last: 344.448 781.6725
increments: mean 0.9362 std 1.2462
[ 0.541  0.307  1.074  1.684  0.311  0.225  1.548 -0.721 -0.581  3.622
 -2.891  2.208  1.808 -0.458  0.292  1.201  1.43   0.444  0.413  2.527]
per-day rate by segment:
0 0.6951 60
60 0.7738 60
120 1.0467 60
180 1.4165 60
240 1.2351 60
300 0.813 60
360 0.7117 60
420 0.7599 47


## [12] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e3.py <<'EOF'
import pandas as pd, numpy as np
tr = pd.read_csv('data/train.csv')
o = tr.dropna().reset_index(drop=True)
print(len(o))
# print every 10th row of observed
print(o.iloc[::10].to_string())
EOF
python3 /tmp/e3.py
```

## [13] tool

167
       t     alpha      beta    gamma
0    301  294.1720  145.8631 -54.0658
10   311  303.6149  144.3864 -58.7950
20   321  311.9113  142.7608 -62.4308
30   331  320.7825  140.3832 -65.0514
40   341  328.7777  131.3619 -68.0554
50   351  337.1790  121.9497 -68.8780
60   361  344.4215  109.2729 -70.0013
70   371  351.5942   93.5376 -70.5171
80   381  358.2107   73.0046 -67.8290
90   391    5.6513   58.9448 -65.0635
100  401   13.0588   42.1166 -56.9003
110  411   20.0137   29.5263 -39.4884
120  421   27.5825   20.8470 -13.4947
130  431   34.6156   13.3478  10.5997
140  441   40.6683   14.3841  22.1170
150  451   48.3808   16.0988  27.2660
160  461   56.6622   19.3322  30.4897


## [14] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e4.py <<'EOF'
import pandas as pd, numpy as np
tr = pd.read_csv('data/train.csv')
o = tr.dropna().reset_index(drop=True)
a = np.deg2rad(o.alpha.values); b=np.deg2rad(o.beta.values); g=np.deg2rad(o.gamma.values)
def fit(y, X, names):
    X1 = np.column_stack([np.ones(len(y))]+X)
    coef, res, *_ = np.linalg.lstsq(X1, y, rcond=None)
    pred = X1@coef
    r2 = 1 - np.sum((y-pred)**2)/np.sum((y-y.mean())**2)
    print(names, "R2=%.4f"%r2, "rmse=%.3f deg"%(np.rad2deg(np.sqrt(np.mean((y-pred)**2)))))
    return coef
fit(g,[np.sin(a),np.cos(a)],"gamma~sin/cos(alpha)")
fit(g,[np.sin(a),np.cos(a),np.sin(2*a),np.cos(2*a)],"gamma~harm2(alpha)")
fit(g,[np.sin(a),np.cos(a),np.sin(b),np.cos(b)],"gamma~alpha+beta")
fit(g,[np.sin(a),np.cos(a),np.sin(b),np.cos(b),np.sin(2*a),np.cos(2*a),np.sin(2*b),np.cos(2*b)],"gamma~harm2 alpha,beta")
# relation of sin gamma with sines
print("corr matrix of sin/cos:")
M = np.column_stack([np.sin(a),np.cos(a),np.sin(b),np.cos(b),np.sin(g),np.cos(g)])
print(np.round(np.corrcoef(M.T),3))
# maybe gamma = alpha - beta type? 
for expr,name in [(o.alpha.values-o.beta.values,"a-b"),(o.alpha.values+o.beta.values,"a+b"),(o.alpha.values-o.gamma.values,"a-g"),(o.beta.values-o.gamma.values,"b-g"),(o.beta.values+o.gamma.values,"b+g")]:
    print(name, np.round([expr.min(),expr.max(),expr.mean(),expr.std()],2))
EOF
python3 /tmp/e4.py
```

## [15] tool

gamma~sin/cos(alpha) R2=0.9428 rmse=9.137 deg
gamma~harm2(alpha) R2=0.9826 rmse=5.033 deg
gamma~alpha+beta R2=0.9864 rmse=4.448 deg
gamma~harm2 alpha,beta R2=0.9975 rmse=1.922 deg
corr matrix of sin/cos:
[[ 1.     0.08  -0.578  0.97   0.821  0.768]
 [ 0.08   1.     0.58   0.168 -0.442 -0.346]
 [-0.578  0.58   1.    -0.548 -0.857 -0.941]
 [ 0.97   0.168 -0.548  1.     0.725  0.766]
 [ 0.821 -0.442 -0.857  0.725  1.     0.882]
 [ 0.768 -0.346 -0.941  0.766  0.882  1.   ]]
a-b [-70.05 286.79 101.34 108.54]
a+b [ 44.63 462.83 251.68 197.41]
a-g [ 17.55 428.81 215.38 178.07]
b-g [-14.16 207.48 114.04  84.79]
b+g [-14.78  91.8   36.3   32.22]


## [16] assistant

**[reasoning]**

> rt1.prd1.iZfnc/1apSaHBwMenwZ4dfCpvbVRsExducSWb+VVwuZQV3I4K0tbFKDu1Lyg5VYnlhiq+qulOHxYgl+DO/G7sdWZEcyu0oC+Xqzet922WVLPB4IUEJLoGlrvAnBo1XiiMh1VCrqzzTN1LWyCnXIklC34AURy1sGk6/G9lNZjTZ+tReHlefTXWW1UrV+WM5rVPC7GnePOSeKy2vUFNWgFQLEjHam4+3aMd0oy6yOQCQA3JERqv4B+PluM3R5Wdwpi+VMeLS7FVZsHFfmQY3Xj2z8RcuZqxTrTiGPePooDjsu69l/XlU9HiVZ2+uaD1mwX/dqZE7kflZZjSQdd3QUSADTthxsE3dKIuXHKcI6P317C3/OwVfpRXQ4EP8nWeM9kvaFe4jJY5IBhA7k8SlAzbSO+s0X99CCB9ArfFnKc7QofW6YlBqP80iEe4GxC7rnzXiGJMTgx9A94hSzupJM8cYx3POILDsVIHd2oo6607bOW21XxWWKkJ3eg+9f7g/vS7BHMXXJjiml6UClAL2NZywcH2ReHSvRaxbB/jsAJt1D/1482H7U4QJZVk7AAG5rj3kKGo8ZQC1Kc5uql8JLWLUG1FFT/FdTnMsfUFsinhs6j7O9IYjFyCurDNQ4hKXqVoJZ6nXzif79/tu3B9PrYF4c80RuJLvVT/dgtGRRHiPAw7oF5A4pXuerpRqla0QvJmUiv1a0oYkqeYdROtK8WL9cOJLoJ7aKeuIw3zYsloEJ16dsmhBdGXtSsPx+4IWvyNZ+G5V3zLJHqmGXR+3meXmwGQcVrTqCAxqQ8JGxjB0xFVVMuo4fgU/v4g9N0YbV3FjYcfOqsOi4uZmoSPWow/nfn6Nx9Y/gbRgKFa076ndMlmWlGqNdmKFrL2uUZX+nWdXT3YDFipWbunWF53glaj7KuQQQAFS5KY0eyABptOVWih0fqz+IEZgG4btgWKJu60RXEdYqBGjachNSlKTfLsRheGZ3NYA6B0Nxy7GjIjRh7oUrnVYvt6wqNe/ZDC9x9hj+DIC443q7UQzhwsLptv7I1bzwnrNcPy6t4BwB5Czun3ddP2Msx4xaeLtVtDbAS/rUNIn8QRJuAF6MH/WjmC+XBO1lh1iuVtm+yBXa0VhZOzdYGdSgnaazqZ8FmV/ijXA/cKJZA8On97WNBih9ZFJOHm0EsybRIE2WPRv/B+0Bpm6vxEsfgYLd9eKZTFNzmWQR/S5o2FmodvodHQ3wAiSD4VBg2dQFjqli5bGOTMq4DTuvn/Ss96E/ePUSbMe4nZRWGTRUsQM8IoJFZ7yJSm6Jilu/vaNBNhdG4TUSwr2woeIAmZGBInmG/brDFdCTsi1nPLyoF+UIbUZLrmDQuz6fPoEYs55Adusdu2qeBwsLP+TJzU6Xiv5XJGWF7Y1d395AF7TkseuVUc/JytmxFSJ9ZM/BYhmIVtIR0m7/+6cZ1UKjKEdFSD7jEFBY5C+nUcJ5YIVXTI0sKnuQi5jaaM/DOzWHw0jE9Vn33U7WVT+4PGtCqufvk8Z7vHpZToL0sOO4Ji0dDdPZJtGp6yC0bOD9vZzwfTyBm/SmwGS6aA5poYE/NqtAgl1f3FZv9B6REA8riSKJcPzndhYOyW/tenIrnqpgQQFGdO4ddGNWoYOriRKfHQOOPDxPuzLf9CNgxgZO6WYjpYqTF13KA7VOwSg9VnkRlRtuqG1SVQ5hrzLBvIPVnoR/9Duu87H98VUOxH1pBncwe628XqYNVnaDDScVIQsV2ymZF3PocnmoCsrOpBKafHYXDXbXcNm9QSXHNDtRj9iAkgI6QCjLOjDOktMmk46hkhPG8bI8koyAvVqB4ZVmd/BjGK6SIF4YUiYMpB+8DGs1ucNhNUkSJm22dzm33tPeqyGVlLd7vz1Df/W44efhCFGCy2qbW43RE4s9I/cDkeHb18a5zGPYfH/vf5XxJREo30Nkigc8InwIoVES6tSxHzegdh0DBD5Axctag4sP9G3bzw7L3ilFy8kt71YE2WCyJl4MzZQGTlIZ0dO0ulHB7i2dbW6gmU/rlaYQ9hKFIiyINqSSuLkiTBDSUw/PQoM4ojo9Zqbl30kXRvHfxIMPp3saYD5z5MUYZIDEPng5SFuF4NkSM7+ybIq+gEANaEPMAssYsCMsVtF8XOhBeqE+P9zrDZWT5a/gAn0ITejRv2MEE5GfgYZ2cn99rh2qfurVXnDb89eLVdma7kqvx+v2bpP60ZZHLbf1RWOH9HeDdAKgB8tPH8HHDGjOvkORPVDQRMujXFtdyYBHMkmNOtDb0FGqjqpf8ZbQmtseeS2tj8VwG9o28g7AirqA9mh1OBi3FzLguic8uhiGjCNe6uOEk5GvXhraulB82mNDJuU8vG70sbTPh3oE1negLd9whLyOGbKMpW1QoIeanum39SRThW3+bCWwyOkLOh43scOtxR+3flmkeBSKWMmBv79FLpdX8F/I6iYb05atzfUTFNV7IZoWeQKOFKQQUp6WpSR/EkL/+aTfqzdZpDKozCUuuF+SdQyNSbWCffqMkyeagodZRWeXTRlFnKdKhmtfgx3zrvE/lGiSd3krpMiY7TolK0HkJwJgAVCwwacqiF+vLtTCeVcsaDnebOiP2lOgLS2+3OKSYjo4uYgLpVTspOjrJJRRaRXYSF3NxZzrpDCn+47lU13ug/4dr/fqM2z6jUejjhcP8mo1I+JrhcCrn9vnCECm7YL8hw55tYTUMldIgJt0YEN2LP2IIwbMpeRVoT1+D1EYLRQ6k2NhrF+VSn6cZmI8jF50G4ja0nhhuCIASvKnaQkE4CYpYt45N9RP8SD1RivZRngjLn+UgQHMWiTkp/DMubfax5YUsGxvlJxyc1/ApYkxKChpvCgH9TMf//HZJ1JQuXcVTsgkkyjBuInBVoFR5f2JrcVA14kbxIby8oqugsxgwsf+xQsBixd/UWDA9Pr3KbUvfegRw3yenH/a1bz99uBanEr0KWwqsqtlVhlTQ+K1xEhQQWeMUK53kkF66AiblYDjP0fg8ppmTy6z3Sf81pOAPzJZMy/IsAfas5vbUvykqfOOeneSD/MlBIFvNpu9B4RpTFbUsMEY/wtAmyEyBj03IIZyecnElwxAoWIqB+MD5BKumodUjvPiITkvIQdK32+JmO2CIGOGX9mctAp2mnsmVWwrpyPGZ5cV/v6DBeFWOjUXk93R1HHZF8MyizNb/nmWTKhXeiRc/znRw1KJMpYfbExrvgK9XytDShhu2vze4Wu6Ddh+1Fh2xbWbCfQXXR9FDTM4eaCkL3X5v6c/uQwwzeovicrR82/hQuFkB3hCbK4jI3jABrvi3TAMfaUZath1mk5pu1CSfPkO1n9eCahsdlnoNTIUrPH/e/tCzWVdHXyQYcWhHUi9J5DB6G689UVC5I21Y4o6mkv9GPbXztJVFKEy7UbVydGmj+LCwZnzKfPLezNlqeM5xlUlc37/kEHIImLXj/dA+wFnNXUVwwwE/pj2m003JzrGbpCWKqbycQ7nASgxIxbNB3XzfNyPKsWwK43pS5k5qG7lwr8TfdTc+s8TQ1m4/qOyEFO5zzxFpZVQsXvxNaTi3vfTCsVWk3+jjdp7iegNtrdyzp+L3UBNeQ6yb29nLCyk7PfCTvG+ulk7gneIIY/lWvb27XVh/6AIYzYLgUvg+DVOTFfjUnzyt+2RClCATCN2FVZVfSTHE7mxmTvycXyF/Ofp8lXYOKR0+aU9t2eDeXPNaLSvHf3ZGYQJz7WrEWIt6OAGsh2d+qK1NSTYL1DxRUX9uqB78WORSuQIZY8mSVZaR5Q2ORvq3RnwAWXlaAEP8mVMxUadPK2qvmd7q6A0f/a+bIJ2EiAVdqJ7eiTdeSP1+6b66fnw4Dk/T4Q7hbkF2AbkFtjrFwGC4+LJ5RMqhBswtXMg0p1aEG6lX+z9xOwRmADEjNInbjHKZobZS8/by1MgQ18szWsabY2BJt/A4Vmj5bQKcW+9B3n6vhsLiZ2URmzWTr89V5qLjXE7TOYvGTxdDqLeFuVPs6+D7/8EIGuEVKAy7iJmVKtzZGP3rNWpj7g46q0Z/yZM1KC1K/g1tNMnsab95sCB1ZGVZcg4wm3fqdnj+kcD6pcsadKuJDdIBxleM3rXdKJAeIC7wMDego7uvlkw49+Z1ZgH0kmB+oKZVgiQgZ1TRBV5GanF6jgaPfMlGr4gm2ozJvhqBFBjFEPc0Ab8zDpD7ZWsRPDekRfsUhXSjkhAreat0BBwWB8fuHQwKK3NEvj1goHe/6nVR33a4BcfEljKPjzz6l3V/PCPzZ7GAX6Tth1M4Ay0oxJVYjK2kRxwC/p223lwXguQiQ8P/QY84WKdbQrfr42agwN+KH51xDzZlicbR1cAjSZtRy/T2YtovT4xiqLa8Xz1ChK9IxRmNcngnhvlF24I0r5Cz7ylrWe6B9wAoE8ZnOZfh7kHqXJKpyt0hxMnwCb3LqGWNR2DxdDk9IGfKTVABvJ5cUAl+JM6Sc4CHKyLEymzdvdbxOvWO9An81D0BTiJpnX+IuYYu5fS6Sd8vcsR9oWRdSxJzM8uKv7t1YRgT0bIZqmvPe7R/kBoWUTw5UExbEV436DXnrTbQ/jeqUnaznxsbdjbDwDTkJBRRWJtHf6H7F94lpTPbtEgSxrxWrJgTIird3dN2KMEmdSwfnKA0EE6q5dlcc7FbjC5Xh7HG1RRYZ25uBf5hnBQWMC4udIK/9BEAjaQdbx/3t29nJKngJcEIqYI1DcPpopoklbPAiQYw9avsptDn9i78Jlc33oztCtvtxmFUkdueu6ck6uNUtEj1qHrpXc99my1VKXuqE0d48HS2IRVxcPNjo5zrkq6DPqJLzkVQQusE4ewwAUV0aCsabFQpipK5X6r3ktQFJ3ZF8xtAIu+k7pl5GKbk58e35VxAj31bvCLy61v94DDFGtIvlaU9yVsWaYPqHaCt2lXYxrMnTWtqR3oHN3ylSObLlHqdBemX+F5A89mXDGU5FJjaB8YO54LK7l+Xh/qR5gpMFsm+bTVJ9szhNhWD/UQQWv5z+VFw2r6gavWpb2dLN7/fMLKEBfBi1ip9p/MHDD6JGJvfTs5R39DJG9i6EyQg7MM12fD6OvQz0AnViDvKH4TpyxuUoWY17u8SL8r9zXWh6tr+D5SXnjvj6Pd+LbpjQTImNzJgHYPiE6WwN3x2WpYVeNdhwgLG6JGRp0RumS9XoPP87zY6ldH9ysv+i2ihCaUY9oo3G+ANTZ67dWy65Q4FjI4dzlahH7bEjf2QKRH5fsFw8Y/24+s6P5fRYciQNQJNyfv+nyo+TCfSyW27LO8V4t0LjhH/c9d4kiNeA7QzE5Qxn6NoKu1selpRTzK1ZUNvj4ASm5Ms2FGknbmcX3y9Bt/j9Ge4th1/NhBHb5XtSthGSggaR5nK6fWcIJbu246lWtGSZ5GgtX/TOmMXqYlVbYti8PzGfBKkZfvUFPkavsGu4DaIFxzy6vKU6zB1cFb5T04crJ5XLII1j61BIX0+UFeng+Z1dFM379CSOiT8mkBK8gwdCpKazJP/NBqHEHiTNS9m25NYCuutyFWfSleHUlfWffpzVJm68LiJRzRd4t4mBrPSbgr3j4fLYxB2dfa23C1QZOmmGbCxQjHqx2nlkrHa1kvIfCdDFFJItKxRtmY33oeBQV1a8nQY6nWVTuPvzGmiA4ZhtlGMmm3w9ogUFDhmV5fIYg67o1PQ0IYTu0lTBkGXF1ZALaaglmwyWwdzW3WOCyXT6vuGkddwB5Z8rNxQSGORndKWzjV5ceIAE2LolLn2IbO7rrNXI9fGRgS6nXPwjTrRHslnSvPF21zZx+hdh7saQfupByOkvfCvlJXiPW8MAmXZLLMOOT/nMMF0PL/YufXB9UbYWyM2K/X/s+8eoqq3FqQXEt1oCFQ3+NtTWqpJX2cCgDk+HeqRS+JBUoxeFNBrj4EiCpouQmkX/DMwJqkwCT5w2OPL4blZwANyedPrsVOjs9et62n9SEkX7ho+VMqSfBcXGu61cYLQp+Zjrru8ZC2okqajLhRvi05wgww2KBs7Zsj/CHX0zsCS8UYRO+psdMCDTqxGrzyYVlTHIoSUaNoG8+7iYNj4HdjsEJmstv31TOAyoGkFFa8IgptyyPucSe+uF4cSRML8AnFYOO8RdmcfLzOXJxfnl/Fh8TixDBwfZMsgdtwg3i+XdK6a1QMHCYG67vwOxmCCbYAPo5911Q017hWzEY0oUPuTzCPkMPe/2DabYyM/2dlQ8QXK9og6E5mct6Kzm4jhbuTL4hj8J/dkhNl+9Zfg1QS47OLaZhWz77cxdTXJXGgRRiPn465eY+T+BmXwoVarz8KdokYCjogN378nIYD/VTPDy+vrfcCsd2L/OBbzYfnRztqd5YScxEfyOr0uln0lkVXtCNKJfL5RFL5bIxzPJEiAJfyH++hYeXxyjIPQDGMVHkJIkrlRr3mWiuDxTbNrSwBQaYXSHPMOtFgk4R2j2is4CVCl9B/HMdxuxA6iP7OVwT41NI8AG67OQqvMviTyRY+Gg4qLGmWzJKMkkrsmA+svECfXMh4v096GMP1VY5hVtLanUdJdE2BsBPA6lholtiIVvV5kmuwOaRK2H1nUAOJAUXNDcVqQFxm3qBlYN1RGlrfHO/m8MYDPf25Jfl4UkR3EZLW2nR8q/JjovrEWpYcbVfutUOrIO8g3lIkDBOxDPhypvl7mQBICKncpLd0+4kbKtEhgJaN9RT7uontnHTsgb8NzCwliH6prokzjFq6LQ6iEnqwW1wh4F9Obhbi98K9ds0y1YyeBwUBBcCm0UlB6TCd7+5SGX1dPln335bTRixu9HeNIg1aDF1h2rCub1o070EGdqcWUmnAbZPyGGZAPXilf+twFbyRoC/vBRwLmRNJqYuVweKiEwPolwb3mFZR2ZkC/nfFgyGYFrODOIfzQirxczDSTinvBadQPuRSHYKvcaYgd+8ugSsEx+KFef+J6UdtH4sFnLgNXfh4ehPCG3dditWa7H6zdOh4sQCJOrry6l8Ab4RhSoZVIDBW1GVBCC3J9Wm9lp7L89mSGZnfe5VNMIgrT7CfezEIT/uwvhgMrmJ7JAZ5QdIPbliDWzP4CL6iXaNpZttvL9AK/C+/fQGuF/o9W/MI+v2YoHOAHnbVIZ6I4aCuJ85BmahAcmJO8ghH7W5HCYm3pSnZTha/1oz4w8VDdQhXL/V2D1kvUlqTZUpm5hjH8q1p0bvwddacXZy8IYG9y3pJ4AMKHO4ZPanhBUYrzCPcOOuAzY9dOmWi+4mvEdZWIAcw+E2UL26dvVwNiRUgl8Aw5BmLSXiSj55VUf9/ja9/u7a1i6b/0+zmhZgWDpfOfkfu67GcvoBo+suYp3P9WJvATyOhyJQEWK4EV/IP9eWIsxlaiEDlqcGEhJOemSMMjUu4VmeSk4AvxG2Zy3tYGSRIQvfTW31q3C98UNPbSIItmgpOJyHHKi0l0cEZuh/L1quCGNc1iCN6VAL06+0Mi1HexZPvxnpQUJnpvUUY9DUUrW2ktVKTVk6VubHKbvQeIaWHVVipMIuoQeAGLUhFCotmv1+gtVqFopG53a8M0uQTh0/Z7U2lrsNsd7/Dq+hLCpcdujXVaf6IkeJ0dipSziNslINDQOVWYpmPPIRyiJB1jVITHKNuGYpW952rppltzbHyK6U7sPM0+mUoU81l0U7YqQIthUytYjLGETz+nVYJQ/vxV9ukG3ED769Id1ty1tYXK6Txwv86xz0KR4/XnO2lWLCg7AeT5AoHD4TD9101+QlSDDw38c1Lxu74EZOR+EK5qhUZsiQh4QISTylQ/07uRspWDHW86E2hgBbQhaREkgyoxyWf/4cfbTbAPbX7ustIBd+oW+Ye7r6JSRbseCVhS9cp7rilPLEcsNcAugfm43H3Gn/nMZ9YAZzD+S2Jo7sUJ6T3qINTeptbe5goULrjwnm2soz5z7XZT26oAdIamBds4d0RJmAcBIzRFVKs+nH16yi2l/ewSbJqWPPG6NBYrA0ghDtSvMzt8Wbdu8SQEKehYPFWudlfN5x8bnzhtQBLozHPODHha97LJvTCfOXPPAHQpejs2IJATmGIBpdk8PI73D+YHjHm9S8rKUs07aG+gJgR7c54fYeu8BLHR8YclkNOV/7A/lp5OJalK8s3oENBp6ON77caydaf3YERXWF7JgkUuxQdmFykyruUgVy9EUvXgh/+VX24E+3xTA5He7XhWA8P8Ff1F2e79fUy+nTCxN2Cqp5euI/bmgB1yIz9QEUbsUer5L15EG22JykxMDWOHpFKojIrazNochN62bkc7eSnN6KxJjqAermTKQqQs3net8eorwIHRiUnG2xFXnXD33lg5wv3qEmIdBcvnbTIK2JII2RE1Awx70JdG4oB8UyVbhfCzD4jZQP67gbf5ZeKtZW3UkYth+5LD+hx6GQkyWWaZjCXWd+r9YipSGwvKh34MjMy3x1JfFOyaSO0KvePDBFWWyWEUYlWTmNHkXHHJ1g76S2STSf2RD6DU6bhWZiP5esDdCfF5XwI3Z/8+sLdtrWyZOmyrSX8l/LFSnxkLJjLIir/C9ZhkO44j

**tool call: bash**

```
cd /workspace && cat > /tmp/e5.py <<'EOF'
import pandas as pd, numpy as np
pd.set_option('display.max_rows', 200)
tr = pd.read_csv('data/train.csv')
o = tr.dropna().reset_index(drop=True)
print(o.iloc[::4].to_string())
EOF
python3 /tmp/e5.py
```

## [17] tool

       t     alpha      beta    gamma
0    301  294.1720  145.8631 -54.0658
4    305  299.1058  147.0261 -57.1805
8    309  301.6031  147.2424 -59.2856
12   313  305.1425  145.0028 -61.3926
16   317  309.9960  145.3256 -60.7242
20   321  311.9113  142.7608 -62.4308
24   325  317.1834  140.3168 -64.7211
28   329  320.3452  139.0378 -63.8117
32   333  323.1887  136.3890 -65.6267
36   337  326.2733  135.0568 -67.1913
40   341  328.7777  131.3619 -68.0554
44   345  332.3170  127.8656 -68.7176
48   349  335.4902  122.5474 -70.6944
52   353  340.3424  119.1507 -70.5212
56   357  340.7718  114.5381 -71.0085
60   361  344.4215  109.2729 -70.0013
64   365  347.1509  103.1468 -71.8450
68   369  350.4121   96.7368 -71.3810
72   373  352.2804   90.2955 -70.5698
76   377  355.8740   81.7570 -72.3272
80   381  358.2107   73.0046 -67.8290
84   385    0.7138   66.7089 -68.1725
88   389    5.0346   62.1569 -66.7226
92   393    6.0936   54.9973 -63.2070
96   397    9.5931   49.6613 -60.3606
100  401   13.0588   42.1166 -56.9003
104  405   15.0210   38.5177 -50.4672
108  409   16.8170   32.5026 -43.5692
112  413   19.9118   28.0532 -35.9398
116  417   24.8178   22.9921 -23.9206
120  421   27.5825   20.8470 -13.4947
124  425   28.7314   17.3025  -4.5680
128  429   31.6960   13.4018   6.4438
132  433   33.7178   14.7928  12.2871
136  437   36.6271   12.1137  17.7142
140  441   40.6683   14.3841  22.1170
144  445   44.3758   13.9890  24.6044
148  449   45.8400   15.8268  26.9906
152  453   48.9276   17.7209  29.3958
156  457   53.2019   18.2434  27.1489
160  461   56.6622   19.3322  30.4897
164  465   59.3976   18.0080  32.1695


## [18] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e6.py <<'EOF'
import pandas as pd, numpy as np
from itertools import permutations, product
tr = pd.read_csv('data/train.csv')
o = tr.dropna().reset_index(drop=True)
A = {k: np.deg2rad(o[k].values) for k in ['alpha','beta','gamma']}

def sph(lon, lat):
    return np.column_stack([np.cos(lat)*np.cos(lon), np.cos(lat)*np.sin(lon), np.sin(lat)])
def Rz(a):
    c,s=np.cos(a),np.sin(a)
    M=np.zeros((len(a),3,3)); M[:,0,0]=c; M[:,0,1]=-s; M[:,1,0]=s; M[:,1,1]=c; M[:,2,2]=1
    return M
def spread(V):
    m = V.mean(0); m/=np.linalg.norm(m)
    cosang = V@m
    ang = np.rad2deg(np.arccos(np.clip(cosang,-1,1)))
    return ang.std(), np.rad2deg(np.arccos(np.clip(cosang.min(),-1,1)))

names=['alpha','beta','gamma']
for (p,q) in permutations(names,2):
    r = [x for x in names if x not in (p,q)][0]
    V = sph(A[p],A[q])
    for sgn in [1,-1]:
        W = np.einsum('nij,nj->ni', Rz(sgn*A[r]), V)
        s,mx = spread(W)
        print(f"lon={p} lat={q} rot={sgn:+d}*{r}: spread std={s:.2f} max={mx:.2f}")
# also plain great-circle fit for each pair
print()
for (p,q) in permutations(names,2):
    V = sph(A[p],A[q])
    sv = np.linalg.svd(V, compute_uv=False)
    print(p,q,"singular values",np.round(sv/sv[0],4))
EOF
python3 /tmp/e6.py
```

## [19] tool

lon=alpha lat=beta rot=+1*gamma: spread std=13.90 max=61.30
lon=alpha lat=beta rot=-1*gamma: spread std=19.24 max=67.22
lon=alpha lat=gamma rot=+1*beta: spread std=19.39 max=76.69
lon=alpha lat=gamma rot=-1*beta: spread std=26.20 max=104.89
lon=beta lat=alpha rot=+1*gamma: spread std=16.41 max=78.32
lon=beta lat=alpha rot=-1*gamma: spread std=39.80 max=134.60
lon=beta lat=gamma rot=+1*alpha: spread std=19.39 max=76.69
lon=beta lat=gamma rot=-1*alpha: spread std=26.20 max=104.89
lon=gamma lat=alpha rot=+1*beta: spread std=16.41 max=78.32
lon=gamma lat=alpha rot=-1*beta: spread std=39.80 max=134.60
lon=gamma lat=beta rot=+1*alpha: spread std=13.90 max=61.30
lon=gamma lat=beta rot=-1*alpha: spread std=19.24 max=67.22

alpha beta singular values [1.     0.7878 0.4436]
alpha gamma singular values [1.     0.6758 0.1239]
beta alpha singular values [1.     0.7817 0.2205]
beta gamma singular values [1.     0.7083 0.0914]
gamma alpha singular values [1.     0.788  0.2925]
gamma beta singular values [1.     0.8448 0.5881]


## [20] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e7.py <<'EOF'
import pandas as pd, numpy as np
tr = pd.read_csv('data/train.csv')
t = tr.t.values; a = np.rad2deg(np.unwrap(np.deg2rad(tr.alpha.values)))
best=None
for P in np.arange(50, 2000, 0.5):
    w = 2*np.pi/P
    X = np.column_stack([np.ones_like(t), t, np.sin(w*t), np.cos(w*t)])
    coef, *_ = np.linalg.lstsq(X, a, rcond=None)
    res = a - X@coef
    ss = np.sum(res**2)
    if best is None or ss<best[1]:
        best=(P,ss,coef)
print("best P=%.1f rss=%.3f coef=%s"%(best[0],best[1],np.round(best[2],4)))
P=best[0]; w=2*np.pi/P
X = np.column_stack([np.ones_like(t), t, np.sin(w*t), np.cos(w*t)])
coef, *_ = np.linalg.lstsq(X, a, rcond=None)
res=a-X@coef
print("residual std (deg):", res.std())
# refined: also allow second harmonic
for P in [best[0]]:
    for k in [1,2]:
        cols=[np.ones_like(t), t]
        for j in range(1,k+1):
            cols += [np.sin(j*w*t), np.cos(j*w*t)]
        X=np.column_stack(cols)
        coef,*_=np.linalg.lstsq(X,a,rcond=None)
        res=a-X@coef
        print("k=",k,"res std",res.std(), "coef", np.round(coef,4))
EOF
python3 /tmp/e7.py
```

## [21] tool

best P=332.0 rss=1141.008 coef=[326.6764   1.0236 -10.7959  17.291 ]
residual std (deg): 1.5614258757011987
k= 1 res std 1.5614258757011987 coef [326.6764   1.0236 -10.7959  17.291 ]
k= 2 res std 1.038564991870518 coef [327.082    1.0217 -11.0584  17.6318  -0.5617  -1.6319]


## [22] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e8.py <<'EOF'
import pandas as pd, numpy as np
from scipy.optimize import least_squares
tr = pd.read_csv('data/train.csv')
o = tr.dropna().reset_index(drop=True)
t = o.t.values.astype(float)
b = np.deg2rad(o.beta.values); g = np.deg2rad(o.gamma.values)
U = np.column_stack([np.cos(b)*np.cos(g), np.cos(b)*np.sin(g), np.sin(b)])

def model(params, t):
    # frame via two orthonormal vectors from spherical angles, rate omega, phase
    th0, om, i1, i2 = params
    th = th0 + om*t
    e1 = np.array([np.cos(i1)*np.cos(i2), np.cos(i1)*np.sin(i2), np.sin(i1)])
    tmp = np.array([0,0,1.0])
    e2 = np.cross(tmp, e1); e2/=np.linalg.norm(e2)
    e3 = np.cross(e1,e2)
    return np.outer(np.cos(th), e1) + np.outer(np.sin(th), e2)

def resid(p):
    return (model(p,t)-U).ravel()
best=None
for th0 in np.linspace(0,2*np.pi,8,endpoint=False):
  for om in [0.005,0.01,0.02,0.03,-0.01,-0.02]:
    for i1 in np.linspace(-1.2,1.2,5):
      p0=[th0,om,i1,0.5]
      r = least_squares(resid,p0,method='lm',max_nfev=2000)
      if best is None or r.cost<best.cost: best=r
print("best cost",best.cost,"params",np.round(best.x,5))
pred = model(best.x,t)
ang = np.rad2deg(np.arccos(np.clip(np.sum(pred*U,axis=1),-1,1)))
print("angular residual deg: std %.2f max %.2f"%(ang.std(),ang.max()))
print(np.round(ang[::8],2))
print("period days:", 2*np.pi/abs(best.x[1]))
EOF
python3 /tmp/e8.py
```

## [23] tool

best cost 20.239637420276267 params [ 4.3878280e+02 -1.4400000e-02  1.2923700e+00 -4.3226167e+02]
angular residual deg: std 10.33 max 48.78
[20.65 23.61 23.14 22.01 20.09 18.01 12.46  9.25  9.68 17.38 28.83 35.95
 40.81 40.51 34.55 22.27 23.92 28.94 33.86 39.64 44.  ]
period days: 436.33172541504433


## [24] assistant

**[reasoning]**

> rt1.prd1.X+VC3lBONKzKHPg1DfQS4wi6sf888mGFjHWNtzzeZhRVXu9SwiMBucbSfEYVPriesh1ADEMD567wHKlwv3ZJeLk+Kie7Xsi5fMsyStvQNODqmxfjZ/YJco1xrYApizYlal6YeW1UaOrXG/WKk4IpMkx3Cp8oWzSu17ZD8CfeipT17AYx7bJmAo+nCj1iHavIUILy8YlCXY2XyXNYN9yEu+hg+qf692ujB6d0Wwk5rF1GTaeQyOYWlEOK/XajCk6tKh/q3V+W3ZYNQ9P387CdVsUch1PFsU7Rvmq8HoirbkdugEt1kjcbBjS+65vFPFEN5yJia3sEpvX8Q+9GCpYIiWKeCuRGu4U85LTCpw5o5QucbMvtltFkfcXnCzmR/zpyegf3ZrT2+DWHsgt/2XJ+TZfoBPmS4lyD0FMBrrUoF7GS/ntEM0waECUbMXkNNWpXsueidAMobx480SKP0VYfZkzxzqkQjkFOi1AZ3BQU/qyG11gWjsP4C5IwjImNWVb6Bd5vzvtJXhxliWXnOIoOg7+eO+9YPgP0O2JnWwHOrJmO9jGeNtMEkFqfmX4g+cZ6N8TwDMK4RFtuf5yFD8BLtbKn8jRTOyZW4MTX2dlLrTE3x4BJWbkJWC3WLf/nxNOmvQWdgkRTVaWQjohLeE2e1FzZsfg5WK1WIivImwPOVUxl5G/o1JQ7PQOMCot+Gj3SQSSTWfPjRRtc3MrBF8STmcgGwa4jrYucI6OEl6EQEfIk/slz2Juh91q5KyA1fYci0J3Lh41QBulAQ48TKJcNLXcNp0wNjw9Wd4j3YdZSuQj8hiALjZpe8NsrLdIDsbMF6NvN9/BDZ3pwtexWuspv99ynyLuU0bzdFGkTxmpSFXVWmbhS+Cik1fsGGARa+egtMcfa0h1W6El1hCMNhKnWJ+CVLHTii0igBhOGQWK0EsQ1FDBGg6TKdPMG1lTDhAjATzMqIwES/VGlJ2vKqvnjb9vGfD0NwBqs6WfkQITP2LXlNnhE6xMtm/kvv4VYPm0Y8T6OChlkpzhKudKLoBMAYtkZ6D1eaB0aFIVIjjXVs87KFhYNWQ2EN6ptCgkGB7YvknDTodFXoXJWuzu7YQIP08AZBkKfNTZepqXCYEhE6h6t0GPr/n13Sc5Gtqeo/9qiovrdN+cVggvvqWpWh3c4IpuhDJ/gOGxLWR5HT9jzefdvWGk0iQsrbrL1iKbyTSy3Htrbu8k1+4U++25DempLCPWl/KIIo3NTo2f8hSbDpCIV+bKUBgS8QLS76nqCFEgKjkLeiIK28fJly76TOf6SLl8Rdwdd0KQFRKW3eVYTrWbXnHCMF2S8SYZ13h7hh5LrYSZoMSNnjBun3uW0wOxkNSpcN/H3QwhcVZNjtwFeiiQ+giaKuWH2Yeq9vAphBS267ObQZtT2mLoa6SstNpe0RYP/5lRwBy5QrN8TYSK6LtmFrVixf/+uZlbxvsALc8jCNyNjADKxuEXF8Et9dCCj9+I9Fv7ZKpx3auudm8eagdWLwJKqL+wA9qsDJ8wkk6/yL0mIHex4E2cPNGecumDkTBMJVEdyFjacBPusLk8DMxF2XDJ8iMZKB0RHXQREmKy3/0g9aYeBWPMBwc+BYW7zJvNoe62yUnwDCnM+A+GnBL4oj1slhXbGzsExnA==

**tool call: bash**

```
cd /workspace && cat > /tmp/e9.py <<'EOF'
import pandas as pd, numpy as np
tr = pd.read_csv('data/train.csv')
o = tr.dropna().reset_index(drop=True)
t = o.t.values.astype(float)
for col in ['beta','gamma']:
    y = o[col].values
    out=[]
    for P in np.arange(60, 3000, 1.0):
        w=2*np.pi/P
        X=np.column_stack([np.ones_like(t), np.sin(w*t), np.cos(w*t)])
        c,*_=np.linalg.lstsq(X,y,rcond=None)
        r=y-X@c
        out.append((np.sum(r**2),P,c))
    out.sort()
    print(col,"top periods:", [(round(p,0), round(np.sqrt(s/len(y)),2)) for s,p,c in out[:8]])
    # with linear trend
    out=[]
    for P in np.arange(60, 3000, 1.0):
        w=2*np.pi/P
        X=np.column_stack([np.ones_like(t), t, np.sin(w*t), np.cos(w*t)])
        c,*_=np.linalg.lstsq(X,y,rcond=None)
        r=y-X@c
        out.append((np.sum(r**2),P,c))
    out.sort()
    print(col,"+trend top:", [(round(p,0), round(np.sqrt(s/len(y)),2)) for s,p,c in out[:8]])
EOF
python3 /tmp/e9.py
```

## [25] tool

beta top periods: [(np.float64(256.0), np.float64(1.76)), (np.float64(255.0), np.float64(1.77)), (np.float64(257.0), np.float64(1.77)), (np.float64(254.0), np.float64(1.78)), (np.float64(258.0), np.float64(1.78)), (np.float64(253.0), np.float64(1.79)), (np.float64(259.0), np.float64(1.8)), (np.float64(252.0), np.float64(1.81))]
beta +trend top: [(np.float64(179.0), np.float64(1.46)), (np.float64(178.0), np.float64(1.46)), (np.float64(180.0), np.float64(1.46)), (np.float64(177.0), np.float64(1.46)), (np.float64(181.0), np.float64(1.46)), (np.float64(176.0), np.float64(1.46)), (np.float64(182.0), np.float64(1.46)), (np.float64(183.0), np.float64(1.46))]
gamma top periods: [(np.float64(314.0), np.float64(7.55)), (np.float64(315.0), np.float64(7.55)), (np.float64(313.0), np.float64(7.55)), (np.float64(316.0), np.float64(7.55)), (np.float64(312.0), np.float64(7.55)), (np.float64(317.0), np.float64(7.55)), (np.float64(311.0), np.float64(7.55)), (np.float64(318.0), np.float64(7.56))]
gamma +trend top: [(np.float64(151.0), np.float64(4.25)), (np.float64(152.0), np.float64(4.25)), (np.float64(150.0), np.float64(4.26)), (np.float64(153.0), np.float64(4.26)), (np.float64(149.0), np.float64(4.26)), (np.float64(154.0), np.float64(4.27)), (np.float64(148.0), np.float64(4.28)), (np.float64(155.0), np.float64(4.28))]


## [26] assistant

**[reasoning]**

> rt1.prd1.U0M7MoW7rNJjutZsBccMSp/D8fi4FoeDQXelM3fZ/DnldhCO/p7R+8pn90cx2RdE81SDDGNhmpupOSixV1xsB2e+UcKKI6n91UTPF0bh6aAetKA0lENpyoOQuET351XbOvfhoKo+TJutBj97BVNV63nhoszDT7d/TaPSsWvNf2myVPouHAiRWgvfvzUhR6Mi+UQn8By/XMiIuKv6gu0maJgXLSOvHbk90zimiKj1wgJeUR1OSHldjL6W6QgDG65iRfzSRiJMBRwdpTXJnH1w5wIF8kPwsvzNgY2U6MBrEegFMRAqKEORGY8Jb0QKe9dMgUX74o0SPzuZiO6WaMOg+/8JOycVhRt70lV202Fz00D8c22U4gSvLPjdSd3Q/lmxK9vREVQM9Sk4OQ6L0EP1D9adfmM3fle8Rl7M/0tCUrg230qZpoG9OIzShvLcfs8y5WrkNOrg8EbApGCZqfYKHmqbxkpX7q/NutyEaHd2hpIfyKDbeJ/IWAN51IrHpo2zYaNbau7k9ma24Yl30r2Z8PYq3mexEehcZ+Y63d6DqKdGXIMHiJbIWTikpDi8CxUSj/UZz1nmd9stoJgUx6qHXaAO+tnTEanGwBmlw/ZdzoBGf2VhP/whKokWzih7xmjuW1IxUy4IjPh6ElUCWYWKTby2VtVC2RDdKGfnqV1W5JudsCqt/zi/VCpyxNAFN5EF182iDWKJghejIbXxfDJjwd5QShh1lCg9H5uviKoaoyDLyT93+cE1zodxyxSbwFc2VQbZYqiiUwfS5GJ2ljnoLNdV25/Uo/k9swU8HmNTwnd8C2Dfv8nKX6gR3AvlRW8dbBgaaixCprkD9qT6TmFhf1oz4SvVJX+FcbcQN6XbrahLN5kBKAVmKZ8YoCUL3ogLNtP3/SC9ZutjCAdC645SMfCBIlcTcfq2S3tvec7/NkT5fk3vtdyATIgHFga25BViVMqTWoP7+o2v4IAEYEp7x149Cy/EpOlYBo4bilD8PeyC4j1fTVVFuqZdzgmBRMxlM7fXrh9qYyQjUbuRDULoKDAxYkSWv6u4Op9JVZ0MBsOLGXnNKfGuALfSMXDUZuGMSBrbTq7dr+DhA5Mphs4nIlbmzMCHjxfqxAKY1FowP7FEOVQRYzcCgoiq2jjGqByJSZ930GKnvzC7v846+nIimz8k46NnIuUSV+KlogFSq4ZbyNIgsCN3BiL9nqrj5PXjZPa2xUAoU/FxJsXLwU8iHkNQQlZag8v1BI4879c5M3AWzt2M/TUzwdHunNu3pkf7VyIDzskwKa/mvLHyU6Q6mL9jU9Sd9AuAclgbsCq1CIQnjMiuwnUanQqdgPRRsB/WjKuFHfIALK3snZpJSAe9vySJdZ9wgcFi/Cfv0BGntrqf1tH94qi4W7BXedIBRPVltqjhEPJk2dLhahdFfvba1p2oV9mmJ1VyLKdoBWv9Uhl53El5Px/WjICavroG3D/kjrSpzsv4wJV0zPnQwXXRR3/yhAce/jYZ+NqAQ/5Lnyb6gvjeCJlkRrCAgGNp8o/hRv3qfTo7MfYOg0PDu0HJxTlGzi+AnnLzcwTeeu24LsJzMH+jKbqThHTeUYjyzpePB65usqB8I8SB1L0TpboOU6lo36ts15dq8FoRt8OJcseaknOUjEk3UzPKmbeqpeHVCOMbtKoi+Oaw/D7co/76qW8UavvZxgHkv8JoAED0pC/hDLZiZRPMOaaBJSfdyRg6rnM2+2aevKm0pfsS2V9UrbGgL3rybk1S4Vxn4g7eh3+QCArRWIDsoaDm1fAHsrQikRjiicdo0/8y8pTjOakQedno0kMfWhHRzdVg33TKh5/nOgqBvUS1s6UH3mMN6oSl0Nw6skiWHb7GFEgqgB96E863C3mNPoZ18B46rluZlKWFnuTM0ywp8/VvdQUWVhhuRVl3+qp0/mZ75aiOw0Yr2SZroImC2gZIo4r5krjSzy/NNf9wi4OXVZ16YIj1ebt/j54MiA9KRPFl+KQsxUELonzRuH3zNT79CZ5LNBBcPUfzZEag2Z0SBTn8rK9jk0aNjgK3kJz7GslwBAfNQJWULZQ5+CwaoB/6FrnBRHmg4gR/DG2mPbiDJF4WU1oL0gG+i4UXmh1hQr9d8GAsBNQCFslQw0migAuHOI63Daqtao8qWo/o1cfigacYScpkFtcWRQL+1jPCGA1BBcDPlCGzw/bStdbq3DG4c6GcmWXdRzZ92JrI0jLTPJJpS0sGZ1hfeg45ygolEaQAyxW6AxLR0DYdouI3rM4Vq1dAjQHg+m/63l5M5yehet4zpBYzUFP9R0PW00ifyAqFxa6ygWOBa/l/rusq6ebhCdhMVnZlYDaJvS7AcEjUKgUmyA4yEUQWoIuqiVuH/SM8CmCc4np+DMlnpQaHiH7hV8hZZkgzBBiuBwjroG28cIBJJVfGi6SuZvevFWJXV3VBcyJXlmLOwtuAGb/LgsdOZzv+l8H50wdKfP/1X733AAI/74Rt4ie/WQo0jzr5dobectYvF4mn42HVj9AwoqNDLMeVKedDiRgibKvMx1nbnFCq6UCheYp3snkn2HMNL7Twpeviu8Zrspl/D5vWRVqVfCeDmtCyAllA1ZDK7WVqJFMlYPdzeb5nsF5h5/HETIWZexXEsHMF+T1c4rtze5oaBL9PfRFVP3VFKQVeM8niBeqBCNO0cFjOOtjH1GRIspb/TIpweiCuuTanh6mR9oSRjoBao/L03JX8PwfIbF5Gef9diSbghgpb4TCWfYK8pJc5NpO8X7sYePG8NFnLKysmKB353Npk4rNDbrdVvDqIZ0+ioSKL5cHgDunZnl9DEkbwpTP1sTQGZin0yNQLCi0EER2Z7ZB+r8g22JMUqPn3yWK/Y3zhhoiEmHXGfgwksUrkOcMbs3kK2PsNqA+wxqHZD+nN6lXSst6dEKoGIsUjeHosQLjYDJR+RZCeuaZ1ZGKjt0RddVbas/rUA+ziEWo17/esDeFvVD5TKDUEdqpN058+aumjwBBHTOdgxE05m4qXN58gCDfM3GmA+bQwqtDeRueUdhJe+rmYIpv5PlK2v9Gt+ouoRv0nBRIupDeUvry6zSE/7CMSyVDVj+S8t3VH/1GHEEK520mk2sxOkoOP6GAHkZTGHAgCuqxCJYIgjgLQTi/L/LJHok2YfM2st9pwEXN23+v2yEj/tt1byZecDqC9lFHmQ12ptBr3/dMANTHriHtwaIKOTMH8OfUgbGrrUXAalbIR4Bf+RUqRlyshE/4XweDK8l3MZ55JJ+c024S6MW254An4FNLLq4nPeLMYzXdm6/Ha6R7jae3JN40GsLkCEhEbOjshUyUqLZGd8WlVw5ADoE6tXm+V8G+P+WejrVE6p+XF5UYO9byyKgxpzF+6ELPYmrhGuRRCLcZhb6bLsegh2DKVINgKkwZXRvNK9p3FN0SBe0mnHMHs2sqNEF4n1Y28yuLL23AZSyhiat8aoKmxZJtGvdyLf8wI7R0D3bJIohm8Z6aJAObAerl0DwsZaiAfJW/39J0u4ajbwOdWSjgcFGCkcwcC5giVSu/zi4AXK8Q5cjw7gWwa970nzWPL0FwozhuwIILaWRP1J59Y/ud+uq+quJ6jirEH/rBQuQr3+PoFzBDW2mp9GNOqQYSJfyrYsPMeoXZdAhdwRM71PiMduv9zZr1zGawQG58xVdU5mieuRLt+LuX/R1n2mSONDPfU605kwWk8KzpyS1NRv8nqyrDuFi811U++LOzrprhpKPBz5WCGj0Mtp6EGE5dDsou1CQaG47G7sURwohkV/qHY6ImnXEhvTcVUpqES47hXluveXijv2sPaoYmogZBJHSgUwpDhU59GLIfNZvf7JTyp1kVRFDvWmaedDJIXfNmfNxbOuAWPbTuLIxGSBP3qQ+ywLx4XhqQquwSzNavfw9jsyJU7P0H/OwrqAjat59S69qcz8wsgQEYZ1tcKL9EzuZcOGzk7Vd34XkeVxL9JjSXFWfN6sxNrG2X5BpHBAggpeNPgvuFLz3W9p5LX5uViUkbjseQpM2ipyaDxR3EMN3MaQ3b9o315q/3esdcco/H1vI8voEwqoTkAr4PWdWE0e/mY4v8OXyzy94rQYu2GIeCu9ja3Y+dLnupJHGL+0PRjSHUhh5XC2kaBEF6OlnAhqflllz5hunTOAba4sWThT4Qug06mTrvGvqZCSxj1vIco6o7H1dF1eerPg/IY+y6nUktxduPWvSgThKrF+WMk+Az+I/W4Sx/FlfiMHQ3/dBuOp3Q7zcXIoUxNm0zs7IoA8zRl8Y5psNEb7QC55j7g5Zdqz4E902YhGxaArs4sv6CvhIIrBxdvk6qPDbeVsE1oxwHQ/XJxexpz18XW7pUNmD1V1VnQk0DYh2jGBqWAOR9SNdV930N9btyXRAKHFUb1dQGcf2UkIFXfdugTn1jvwVPYRtLx/4Bpbumn9a55yfRq+9FG/r5YlxaRf3bv5t1c0KBpknsZJNxqpZDaD2pILflsXpOoEdnU7X2YfbWUxs5m036lTB/JLp8Kk5YqownTBn5o2P8IIQMghpKnUz/hw3Ig3gkerftnKUQ/ijv/3tabubgeUGebd96hzMiZ1/MTZyTjO+b1mWOexiUL0MXdzvfHZ8RD2tk9lnNI6elf1IoEXHeSKfxSRRCdqWcuNaItFIKFx56ax4rYiv227fqeoZFBVGviKvFH3rLQG+7RJTGNxQo8nvKAZyfABErW6DaAdK2QlMVUYa0hcwzVTKZ3h8+PzgmVt1sw0MOia1BG3/NtOSe1wVFc79ttz15AjeOm3Go8gieLB49VR5ZlOLV6XpbaxvgVAfGMvTF16AWcnTAoBbZpq60l0D/LqyHqHA/dWpis3U1LZ8v2BCwJw0dRatNyMwyZtsN6kVKIRAQDvDA/OgPCv+UBmqcddDFzTm9pwinhGvh1qXoTl4O/JZnlnCP/eOWPx73RyWFnAZRrXxOGFD9E/gc2Xs46Aju8I1mFsM2MBZ48xgtRm2HCrBTlzvY5pS5hzK/K/5guVJnLEh96uCV0yVECc1eEZmUrox7gXG23SiiNqgna5gweKiMsRGyoW9DeD+XAg+51n9c/QFyhBfVpYQgA1pfaStUK+N/0vtZN1zED5K5JB9mbgxKnPa8KmzlQADkh

**tool call: bash**

```
cd /workspace && cat > /tmp/e10.py <<'EOF'
import pandas as pd, numpy as np
tr = pd.read_csv('data/train.csv')
t = tr.t.values; a = np.rad2deg(np.unwrap(np.deg2rad(tr.alpha.values)))
d = np.diff(a)
s = pd.Series(d).rolling(31, center=True).mean()
for i in range(0, len(s), 15):
    print(t[i+1], round(s.iloc[i],3) if not np.isnan(s.iloc[i]) else None)
print("min/max smoothed rate:", np.nanmin(s), np.nanmax(s))
EOF
python3 /tmp/e10.py
```

## [27] tool

1 None
16 0.752
31 0.7
46 0.74
61 0.729
76 0.684
91 0.788
106 0.803
121 0.881
136 0.937
151 1.086
166 1.185
181 1.339
196 1.448
211 1.499
226 1.46
241 1.417
256 1.397
271 1.185
286 1.049
301 0.938
316 0.849
331 0.78
346 0.823
361 0.74
376 0.722
391 0.657
406 0.75
421 0.621
436 0.723
451 0.771
466 None
min/max smoothed rate: 0.6119064516129004 1.5646516129032284


## [28] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e11.py <<'EOF'
import pandas as pd, numpy as np
from scipy.interpolate import UnivariateSpline
tr = pd.read_csv('data/train.csv')
o = tr.dropna().reset_index(drop=True)
t = o.t.values.astype(float)
a = o.alpha.values
for k in range(1,9):
    phi = np.mod(k*a, 360)
    order = np.argsort(phi)
    for col in ['beta','gamma']:
        y = o[col].values[order]; p = phi[order]
        # circular: wrap by duplicating
        pp = np.concatenate([p-360, p, p+360]); yy = np.concatenate([y,y,y])
        spl = UnivariateSpline(pp, yy, s=len(yy)*1.0)  # smoothing
        r = yy[len(y):2*len(y)] - spl(p)
        print(f"k={k} {col}: coverage {p.min():.0f}-{p.max():.0f} residual std {r.std():.2f}")
    print()
EOF
python3 /tmp/e11.py
```

## [29] tool

k=1 beta: coverage 1-360 residual std 1.02
k=1 gamma: coverage 1-360 residual std 1.02

k=2 beta: coverage 1-359 residual std 1.03
k=2 gamma: coverage 1-359 residual std 1.03

k=3 beta: coverage 2-359 residual std 0.99
k=3 gamma: coverage 2-359 residual std 0.99

k=4 beta: coverage 3-359 residual std 1.00
k=4 gamma: coverage 3-359 residual std 1.05

k=5 beta: coverage 4-359 residual std 1.00
k=5 gamma: coverage 4-359 residual std 0.83

k=6 beta: coverage 1-358 residual std 1.00
k=6 gamma: coverage 1-358 residual std 1.00

k=7 beta: coverage 0-358 residual std 1.00
k=7 gamma: coverage 0-358 residual std 1.00

k=8 beta: coverage 0-358 residual std 1.00
k=8 gamma: coverage 0-358 residual std 1.00



## [30] assistant

**[reasoning]**

> rt1.prd1.3nTwkAfKie4n6EQ9e/fvJc90wUUvxJ8kgZg8jSc4cQMRUv7oxo58K4as4FLIzrXl1AWTDIBKY5bPQX5Vmp+zSVjch2eG4CJlU7ucCq2ecg6h1Z62otkrKhlvHzUWZjZsBcDoMWslkp8kVUlmSuEZw0HXLMFEBoRfACBWADKq2G919Fb4ZBR53nsbbksETUzfbd/b9XoDGpkE1N8+AlvnT3kNXFLO/mAYaBIcWzyRqim0YEKs5LUz7PpY78pLVzgVSg7qS8qJ0NSpUGlYD5PnvitWapGPdqptGjq/Bq19qN+Q/4rE4ZBSsN8vAk8kDaaDmZl+bIea2+c+Xl0rCscna6HK80e/FZjtud0F/EmxIOUnj66fpbinBwuoaN9zo1j/XzqfMXRG0ig3D5vUWQGs6Md2Vr5x1Z5+qlGYrmeC4Pz3ulJAn4IvkQc1hdCeR7iANffKEEixjK6G6WNTyNCWhrthG7xwPJnvNxRk0N8o3xgjOvM1uOG5HCUiFWvkAU0X7u8k2gMQSMyQtaqdATejTFFgoGNp5zzbzhXz58Z6v1XHC5ijbtW77EDFg/NLnp9Zj8uODE202eDmhoT73W0vwBxk+KwqSm0xolP1yl0h16P//95djSpUIACJnJ3yKrRm0KBzR9OJeD8h7o9BmJ4tX4siY4driIo9uf8ZPUDreDVz5c3J74zXpH8LUEVyt4GE8uaIX48I22WMY81pSVtTJIW6s20O3URH79dXGHtNMv0meagzZZbuIXmDIiGJUgzpPe/9NF0bQRZ8TbCUuK1/VB9NJIla6bNMqn5m4nnwTWwnKE4PrxCXK1+IxGVNKX5+6K1SAgfk6ozgVjXX3WailjcBzazRkbs38VpTwmujvGijbW39mMHnSDMYcUP4rWoA1XsCTCHYN2DYhxOKsTQlMHVcG0ZumyxNta9+NkVwdjvuhz1XNgeFMtVHSjgaMBw6K3ptbkc0nCjCbaLrEomKPv95GnZg6R+n4iIc1WetSrG8y95qm5FsGQOwXhy0NDtF/rlwkIs+qyMPMxqlCjYqEUqbnPI0qZ80nOoMu0O1EE8yO2x1+KQLOe+1fFQRq9PEF/+l9B/N0DuuwJfLPY0yCv04XNzeJ+D221bdTM8zvZY2nJIgEIWNaJ08w1/cA3uQ7GnpZlKQueVeQ1tjtjbDr4Ac3NnLrL/WlQ6TmYcni5c5BdVa7Qx3ViYOeIVAps4GteTrNXtsIHMhI3rrRxnNNxi+8l8ReB91qBYQfPIhf3I0434kREuvmBc98MgFdHSHjmwmHdVxJ0Cey6CWm5eBXaUBAKWwnDEt7zDp1umHVTRE0ebl35NeHJPVRf9003SK2qOm3Ha3fQUmRDZwiqQVyX33AjgMBlVTp48xUZrvafH+xGNYcNmc+vRzMWymJpq+p5bVQzyuyXTIbGg42B/th1P2E1CoY1oKnC3XQnTcFe3soNzOCg+2tG3y5esXbdMImKffqb7YVWrssK1AJgG1fMTZl79Ja+O9hEGO1upQDM/NJ6YiD8YkOxiX4DINs9+onOXo1sphDALA2mFZBt6+ilTLcJSaB+eW09uDcHo2AUGvhsbLsA6uAaKLItWrIarZFF2ZbDupQQD/UmHs9jUZ2G8hJiNjLFHGqxccc0Ile9EW39CWLEhwU20OBnzOpj8sshGmIaHvV/uCudojDr/QlGGz9fk0tKJB2Nx72uRIX0RpfXV306mv92codjqRBv4GZ1zPXd2GtK85fpVz/IhuRbR9USpnD8elq8Vn8yFkX4oUB+cT144OGKxRqNOFU3k9s+0RDvZlP8gzovl4JRMcPDgjOdcK9ft5PL5AwS+1mG9TMrnG8law59zYOjUg7HDweS5L1FmkVNwKdeNDfCh7OYzGdNVgvURxgx2BC3K8enweIASGfTGhUMD7zaLnNyP3ObruRHHFFzmqe+8Mh64ekVvj21laRLd8clJFpSC64NC8sDCxK9Z69sZTCKdc+NNrpGzFZ6WwoPLEwA8vzJ34+fgkCKRVUrQDPjY5u6WGLY4Dt5+RzzwG

**tool call: bash**

```
cd /workspace && cat > /tmp/e12.py <<'EOF'
import pandas as pd, numpy as np
tr = pd.read_csv('data/train.csv')
o = tr.dropna().reset_index(drop=True)
t = o.t.values.astype(float)
def noise(y, t, half=6, deg=2):
    res=[]
    for i in range(len(y)):
        m = (t>=t[i]-half)&(t<=t[i]+half)
        if m.sum()<deg+2: continue
        X = np.vander(t[m]-t[i], deg+1)
        c,*_=np.linalg.lstsq(X,y[m],rcond=None)
        res.append(y[i]-X[0]@c)
    return np.std(res)
for col in ['beta','gamma','alpha']:
    print(col, "noise est:", round(noise(o[col].values, t),3))
EOF
python3 /tmp/e12.py
```

## [31] tool

beta noise est: 4.276
gamma noise est: 5.617
alpha noise est: 72.551


## [32] assistant

**[reasoning]**

> rt1.prd1.fZcUPyWkOoznDxTlCKXlBwtPoPByyVYIhaJjEONNOy7Yq0g3+mpq7kE8mNk6UMJcp4TRIm8BLYHq4fFD2LX0dqvMNk3Cv4DCV7mcFe6WtjnZbkPiZE8pU/J3EtZHDlevLhr+tkBXA6s/DsVDIiE5WKWdW52JPIn9e4aZqj6UF+B5HDAwni+wMfKze2ROrgXkjxLoM7LMWfSLACMkNi9q1QzmSlyt61yE7Mca2sUg/X0X4X7ASGBYnxIBnJjXmQ7EQPqMRvoxbgWlZu8VNYEdT/bNaueknkRFzRYp+ULOAfpKw5EVzo31AakBt5+7SmmwxdZaQ9nmHjJpy2PNqdCheBO1nmLMIYyTjRgdQqxahol3ON/uQztP3jV28lQoUN3Pv/F9r1VavehU5fYUIsulu5O02anwBKPELgEuPDR3oEr08XnggBM4oELezbv2j2fX0G6UelbB3kF/LBtHoyUz4i0ozSas72BkyUiFtlRDI0liqLhEjo91Z1p86yXFg3GRXI2i92W/GaqkYPl/p1hHkCtR9BkYNMgut2+Xq0c6XuJLpBZDFGc841wrHpN79RprzKQ=

**tool call: bash**

```
cd /workspace && cat > /tmp/e13.py <<'EOF'
import pandas as pd, numpy as np
tr = pd.read_csv('data/train.csv')
o = tr.dropna().reset_index(drop=True)
t = o.t.values.astype(float)
o2 = o.copy(); o2['alpha'] = np.rad2deg(np.unwrap(np.deg2rad(o.alpha.values)))
def noise(y, t, half, deg):
    res=[]
    for i in range(len(y)):
        m = (t>=t[i]-half)&(t<=t[i]+half)
        if m.sum()<deg+2: continue
        X = np.vander(t[m]-t[i], deg+1)
        c,*_=np.linalg.lstsq(X,y[m],rcond=None)
        res.append(y[i]-X[0]@c)
    return np.std(res)
for half in [2,3,4,6]:
    for deg in [2,3]:
        print(half, deg, [ (col, round(noise(o2[col].values,t,half,deg),2)) for col in ['alpha','beta','gamma']])
EOF
python3 /tmp/e13.py
```

## [33] tool

2 2 [('alpha', np.float64(1.24)), ('beta', np.float64(1.83)), ('gamma', np.float64(2.21))]
2 3 [('alpha', np.float64(1.27)), ('beta', np.float64(1.85)), ('gamma', np.float64(2.23))]
3 2 [('alpha', np.float64(1.25)), ('beta', np.float64(2.37)), ('gamma', np.float64(2.98))]
3 3 [('alpha', np.float64(1.27)), ('beta', np.float64(2.38)), ('gamma', np.float64(3.02))]
4 2 [('alpha', np.float64(1.26)), ('beta', np.float64(2.96)), ('gamma', np.float64(3.86))]
4 3 [('alpha', np.float64(1.32)), ('beta', np.float64(2.99)), ('gamma', np.float64(3.88))]
6 2 [('alpha', np.float64(1.21)), ('beta', np.float64(4.28)), ('gamma', np.float64(5.62))]
6 3 [('alpha', np.float64(1.3)), ('beta', np.float64(4.3)), ('gamma', np.float64(5.63))]


## [34] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e14.py <<'EOF'
import pandas as pd, numpy as np
tr = pd.read_csv('data/train.csv')
o = tr.dropna().reset_index(drop=True)
a=np.deg2rad(o.alpha.values); b=np.deg2rad(o.beta.values); g=np.deg2rad(o.gamma.values)
def reg(y, feats, names, label):
    X = np.column_stack(feats)
    c,*_=np.linalg.lstsq(X,y,rcond=None)
    p=X@c
    r2=1-np.sum((y-p)**2)/np.sum((y-y.mean())**2)
    print(label, "R2=%.5f"%r2, "rmse=%.2f deg"%(np.rad2deg(np.sqrt(np.mean((y-p)**2)))), "coef", dict(zip(names,np.round(c,4))))
base=[np.cos(b)*np.cos(a), np.cos(b)*np.sin(a), np.sin(b)]
reg(np.cos(g), base, ['cb*ca','cb*sa','sb'], "cos(g) ~ n(alpha,beta).v")
reg(np.sin(g), base, ['cb*ca','cb*sa','sb'], "sin(g) ~ n(alpha,beta).v")
# other assignment: alpha,gamma as coords, predict beta
base2=[np.cos(g)*np.cos(a), np.cos(g)*np.sin(a), np.sin(g)]
reg(np.cos(b), base2, ['cg*ca','cg*sa','sg'], "cos(b) ~ n(alpha,gamma).v")
reg(np.sin(b), base2, ['cg*ca','cg*sa','sg'], "sin(b) ~ n(alpha,gamma).v")
base3=[np.cos(g)*np.cos(b), np.cos(g)*np.sin(b), np.sin(g)]
reg(np.cos(a), base3, ['cg*cb','cg*sb','sg'], "cos(a) ~ n(beta,gamma).v")
reg(np.sin(a), base3, ['cg*cb','cg*sb','sg'], "sin(a) ~ n(beta,gamma).v")
EOF
python3 /tmp/e14.py
```

## [35] tool

cos(g) ~ n(alpha,beta).v R2=0.87725 rmse=4.96 deg coef {'cb*ca': np.float64(0.3988), 'cb*sa': np.float64(0.8341), 'sb': np.float64(0.3275)}
sin(g) ~ n(alpha,beta).v R2=0.79441 rmse=14.40 deg coef {'cb*ca': np.float64(0.3286), 'cb*sa': np.float64(0.3683), 'sb': np.float64(-1.1889)}
cos(b) ~ n(alpha,gamma).v R2=0.86777 rmse=15.24 deg coef {'cg*ca': np.float64(-0.2965), 'cg*sa': np.float64(2.231), 'sg': np.float64(-0.2449)}
sin(b) ~ n(alpha,gamma).v R2=0.66776 rmse=8.48 deg coef {'cg*ca': np.float64(-0.0647), 'cg*sa': np.float64(0.8811), 'sg': np.float64(-0.971)}
cos(a) ~ n(beta,gamma).v R2=0.41908 rmse=7.13 deg coef {'cg*cb': np.float64(0.3438), 'cg*sb': np.float64(1.824), 'sg': np.float64(-0.3338)}
sin(a) ~ n(beta,gamma).v R2=0.93161 rmse=8.20 deg coef {'cg*cb': np.float64(1.0039), 'cg*sb': np.float64(-0.7472), 'sg': np.float64(0.0209)}


## [36] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e15.py <<'EOF'
import pandas as pd, numpy as np
tr = pd.read_csv('data/train.csv')
o = tr.dropna().reset_index(drop=True)
a=np.deg2rad(o.alpha.values)
for col in ['beta','gamma']:
    y=o[col].values
    for K in range(1,8):
        X=[np.ones_like(a)]
        for k in range(1,K+1):
            X += [np.sin(k*a), np.cos(k*a)]
        X=np.column_stack(X)
        c,*_=np.linalg.lstsq(X,y,rcond=None)
        p=X@c
        print(col,"K=",K,"rmse=%.2f"%(np.sqrt(np.mean((y-p)**2))), "coef", np.round(c,1))
    print()
EOF
python3 /tmp/e15.py
```

## [37] tool

beta K= 1 rmse=9.92 coef [ 89.1 -91.9 -17.1]
beta K= 2 rmse=2.49 coef [129.1  -8.8 -72.3 -60.4  15.4]
beta K= 3 rmse=1.46 coef [-148.9 -143.7  363.4   70.5 -183.7  -46.3   41.8]
beta K= 4 rmse=1.42 coef [-1730.5  -246.9  2995.8   187.  -1667.4  -107.6   562.     13.8   -87.7]
beta K= 5 rmse=1.39 coef [ 13045.4    490.4 -22415.4   -737.   14296.7    499.4  -6465.3   -210.8
   1877.2     37.7   -266.8]
beta K= 6 rmse=1.35 coef [-60207.    9041.1 106838.3 -12404.6 -73829.6   9517.2  38874.1  -4664.7
 -14867.1   1375.    3732.6   -190.4   -469.7]
beta K= 7 rmse=1.35 coef [ 6.9216080e+05  4.6968300e+04 -1.2390931e+06 -6.6414800e+04
  8.8489730e+05  5.4754100e+04 -4.9685070e+05 -3.0304300e+04
  2.1313230e+05  1.1196400e+04 -6.6260400e+04 -2.5265000e+03
  1.3440600e+04  2.6450000e+02 -1.3554000e+03]

gamma K= 1 rmse=9.14 coef [  60.4   60.4 -120.9]
gamma K= 2 rmse=5.03 coef [-282.    40.8  375.2   12.7 -162. ]
gamma K= 3 rmse=3.25 coef [ 283.  -150.8 -526.8  200.4  274.8  -67.8 -101.8]
gamma K= 4 rmse=2.01 coef [ 5601.6  1321.2 -9337.7 -1480.3  5169.5   837.1 -1774.5  -211.5   270.9]
gamma K= 5 rmse=1.70 coef [-43203.2  -3646.5  74504.6   4783.5 -47329.4  -3324.6  21204.8   1354.9
  -6101.4   -269.6    855.4]
gamma K= 6 rmse=1.63 coef [  89254.9  -15611.8 -159101.7   21126.3  111709.3  -15976.6  -60416.9
    7618.5   23939.4   -2156.3   -6288.5     269.8     834.6]
gamma K= 7 rmse=1.56 coef [ 2.0572688e+06  2.6430370e+05 -3.6737424e+06 -3.7867310e+05
  2.6023520e+06  3.2059380e+05 -1.4399999e+06 -1.8458070e+05
  6.0368880e+05  7.2229000e+04 -1.8126740e+05 -1.7669100e+04
  3.4854900e+04  2.0690000e+03 -3.2238000e+03]



## [38] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e16.py <<'EOF'
import pandas as pd, numpy as np
from scipy.optimize import least_squares
tr = pd.read_csv('data/train.csv')
o = tr.dropna().reset_index(drop=True)
t=o.t.values.astype(float); b=o.beta.values; g=o.gamma.values
# circle fit: algebraic then refine
A = np.column_stack([b,g,np.ones_like(b)])
rhs = b**2+g**2
sol,*_=np.linalg.lstsq(A,rhs,rcond=None)
cx,cy = sol[0]/2, sol[1]/2
R = np.sqrt(sol[2]+cx**2+cy**2)
print("circle center",cx,cy,"R",R)
r = np.hypot(b-cx,g-cy)-R
print("radial residual std",r.std())
# ellipse fit: general conic
def ell(p):
    cx,cy,a_,b_,th = p
    x=(b-cx)*np.cos(th)+(g-cy)*np.sin(th)
    y=-(b-cx)*np.sin(th)+(g-cy)*np.cos(th)
    return np.hypot(x/a_, y/b_)-1
best=None
for p0 in [[100,-20,50,50,0],[100,-20,80,40,0.5],[100,-20,40,80,1.0]]:
    res=least_squares(ell,p0)
    if best is None or res.cost<best.cost: best=res
print("ellipse params",np.round(best.x,2),"cost",best.cost, "rms", np.sqrt(2*best.cost/len(b)))
# angle along circle
ang = np.degrees(np.arctan2(g-cy,b-cx))
print(np.round(ang[::4],1))
EOF
python3 /tmp/e16.py
```

## [39] tool

circle center 98.34939360913134 9.890037406250144 R 83.83587083475788
radial residual std 1.6351148830187139
ellipse params [8.84222140e+05 1.23106210e+06 1.51572631e+06 9.34262000e+03
 9.50000000e-01] cost 3.578511556408253e-10 rms 2.070179359989094e-06
[ -53.4  -54.   -54.7  -56.8  -56.4  -58.4  -60.6  -61.1  -63.3  -64.5
  -67.   -69.4  -73.3  -75.5  -78.7  -82.2  -86.6  -91.1  -95.7 -101.4
 -108.1 -112.1 -115.3 -120.7 -124.7 -130.1 -134.7 -140.9 -146.9 -155.8
 -163.2 -169.9 -177.7  178.4  174.8  171.7  170.1  168.3  166.4  167.8
  165.4  164.5]


## [40] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e17.py <<'EOF'
import pandas as pd, numpy as np
from scipy.optimize import least_squares
tr = pd.read_csv('data/train.csv')
o = tr.dropna().reset_index(drop=True)
t=o.t.values.astype(float); b=o.beta.values; g=o.gamma.values
# refine circle by geometric fit
def f(p):
    cx,cy,R=p
    return np.hypot(b-cx,g-cy)-R
res=least_squares(f,[98.35,9.89,83.84])
cx,cy,R=res.x
print("circle",np.round(res.x,3), "rms",np.sqrt(np.mean(f(res.x)**2)))
th = np.degrees(np.arctan2(g-cy,b-cx))
th_un = np.rad2deg(np.unwrap(np.deg2rad(th)))
a_un = np.rad2deg(np.unwrap(np.deg2rad(o.alpha.values)))
print("theta_un first/last", th_un[0], th_un[-1], "total change", th_un[-1]-th_un[0])
print("alpha_un first/last", a_un[0], a_un[-1], "total change", a_un[-1]-a_un[0])
s = pd.Series(np.diff(th_un))
sm = s.rolling(31,center=True).mean()
for i in range(0,len(sm),12):
    print(t[i+1], round(sm.iloc[i],3) if not np.isnan(sm.iloc[i]) else None, round(a_un[i+1]-a_un[i],3))
print("theta+alpha range:", np.round([(th_un+a_un).min(),(th_un+a_un).max()],2), "std", np.round((th_un+a_un).std(),2))
print("theta-alpha range:", np.round([(th_un-a_un).min(),(th_un-a_un).max()],2), "std", np.round((th_un-a_un).std(),2))
np.save('/tmp/th_un.npy', th_un); np.save('/tmp/a_un.npy', a_un); np.save('/tmp/t.npy',t)
print("circle params", cx,cy,R)
EOF
python3 /tmp/e17.py
```

## [41] tool

circle [98.554 10.201 84.058] rms 1.6326874287618818
theta_un first/last -53.641558056266135 -195.7621591567766 total change -142.12060110051044
alpha_un first/last 294.172 421.6725 total change 127.50049999999999
302.0 None 1.59
314.0 None 1.639
326.0 -0.367 0.12
338.0 -0.536 -1.577
350.0 -0.78 0.18
362.0 -1.031 2.629
374.0 -1.127 2.174
386.0 -1.211 1.788
398.0 -1.25 1.463
410.0 -1.543 2.256
422.0 -1.573 1.228
434.0 -1.126 1.54
446.0 -0.508 -0.744
458.0 None 0.082
theta+alpha range: [210.7  265.04] std 17.85
theta-alpha range: [-617.43 -347.81] std 85.55
circle params 98.55369881849857 10.200651217607899 84.05765722125116


## [42] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e18.py <<'EOF'
import numpy as np, pandas as pd
th_un=np.load('/tmp/th_un.npy'); a_un=np.load('/tmp/a_un.npy'); t=np.load('/tmp/t.npy')
df=pd.DataFrame({'t':t,'alpha':a_un,'theta':th_un,'a+th':a_un+th_un})
pd.set_option('display.max_rows',100)
print(df.iloc[::5].to_string())
EOF
python3 /tmp/e18.py
```

## [43] tool

         t     alpha       theta        a+th
0    301.0  294.1720  -53.641558  240.530442
5    306.0  300.9013  -53.814481  247.086819
10   311.0  303.6149  -56.404551  247.210349
15   316.0  308.1837  -57.821808  250.361892
20   321.0  311.9113  -58.673234  253.238066
25   326.0  317.3029  -59.493424  257.809476
30   331.0  320.7825  -60.932129  259.850371
35   336.0  325.5100  -64.543262  260.966738
40   341.0  328.7777  -67.254536  261.523164
45   346.0  333.1484  -69.535175  263.613225
50   351.0  337.1790  -73.518761  263.660239
55   356.0  341.4084  -77.191523  264.216877
60   361.0  344.4215  -82.387383  262.034117
65   366.0  347.5210  -88.703316  258.817684
70   371.0  351.5942  -93.555998  258.038202
75   376.0  355.2706  -99.895630  255.374970
80   381.0  358.2107 -108.129900  250.080800
85   386.0  362.5022 -111.839395  250.662805
90   391.0  365.6513 -117.756268  247.895032
95   396.0  369.7228 -123.556500  246.166300
100  401.0  373.0588 -130.066436  242.992364
105  406.0  375.4123 -136.214520  239.197780
110  411.0  380.0137 -144.251949  235.761751
115  416.0  382.6169 -152.474513  230.142387
120  421.0  387.5825 -163.041797  224.540703
125  426.0  389.6378 -172.144128  217.493672
130  431.0  394.6156 -180.268334  214.347266
135  436.0  394.2570 -183.557085  210.699915
140  441.0  400.6683 -188.058123  212.610177
145  446.0  403.6319 -189.633149  213.998751
150  451.0  408.3808 -191.693177  216.687623
155  456.0  412.5793 -193.830078  218.749222
160  461.0  416.6622 -194.365001  222.297199
165  466.0  420.1557 -194.660051  225.495649


## [44] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e19.py <<'EOF'
import numpy as np, pandas as pd
th_un=np.load('/tmp/th_un.npy'); a_un=np.load('/tmp/a_un.npy'); t=np.load('/tmp/t.npy')
def scan(t,y,Ps, nh=1, trend=1):
    out=[]
    for P in Ps:
        w=2*np.pi/P
        cols=[np.ones_like(t)]
        if trend: cols.append(t)
        for j in range(1,nh+1):
            cols += [np.sin(j*w*t), np.cos(j*w*t)]
        X=np.column_stack(cols)
        c,*_=np.linalg.lstsq(X,y,rcond=None)
        r=y-X@c
        out.append((np.sum(r**2),P,c))
    out.sort()
    return out
Ps=np.arange(100,1500,0.5)
for name,y in [('theta',th_un),('alpha',a_un)]:
    for nh in [1,2]:
        o=scan(t,y,Ps,nh)
        print(name,"nh=",nh,[(round(p,1),round(np.sqrt(s/len(y)),3)) for s,p,c in o[:5]])
# residuals of best theta model
o=scan(t,th_un,Ps,2)
P=o[0][1]; w=2*np.pi/P
X=np.column_stack([np.ones_like(t),t,np.sin(w*t),np.cos(w*t),np.sin(2*w*t),np.cos(2*w*t)])
c,*_=np.linalg.lstsq(X,th_un,rcond=None)
print("theta best P",P,"coef",np.round(c,3))
r=th_un-X@c
print("residual std",r.std())
print("residual by t:", np.round(pd.Series(r).rolling(15,center=True).mean().iloc[::10].values,2))
EOF
python3 /tmp/e19.py
```

## [45] tool

theta nh= 1 [(np.float64(161.5), np.float64(2.53)), (np.float64(162.0), np.float64(2.531)), (np.float64(161.0), np.float64(2.531)), (np.float64(162.5), np.float64(2.531)), (np.float64(160.5), np.float64(2.531))]
theta nh= 2 [(np.float64(138.0), np.float64(1.225)), (np.float64(138.5), np.float64(1.226)), (np.float64(137.5), np.float64(1.226)), (np.float64(139.0), np.float64(1.227)), (np.float64(137.0), np.float64(1.228))]
alpha nh= 1 [(np.float64(1027.5), np.float64(0.835)), (np.float64(1027.0), np.float64(0.835)), (np.float64(1028.0), np.float64(0.835)), (np.float64(1026.5), np.float64(0.835)), (np.float64(1028.5), np.float64(0.835))]
alpha nh= 2 [(np.float64(1499.5), np.float64(0.821)), (np.float64(1499.0), np.float64(0.821)), (np.float64(1498.5), np.float64(0.821)), (np.float64(1498.0), np.float64(0.821)), (np.float64(1497.5), np.float64(0.821))]
theta best P 138.0 coef [258.621  -0.977 -10.183  -7.605  -2.807   2.258]
residual std 1.2249636356620022
residual by t: [  nan  0.83  0.76 -0.63 -1.12 -0.07  1.15  0.75 -1.05 -1.18  0.34  1.67
  0.03 -1.52 -0.19  0.51   nan]


## [46] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e20.py <<'EOF'
import numpy as np, pandas as pd
th=np.load('/tmp/th_un.npy'); a=np.load('/tmp/a_un.npy'); t=np.load('/tmp/t.npy')
def fitpred(t,y,tt,P,nh):
    w=2*np.pi/P
    cols=[np.ones_like(t),t]
    for j in range(1,nh+1): cols += [np.sin(j*w*t),np.cos(j*w*t)]
    X=np.column_stack(cols)
    c,*_=np.linalg.lstsq(X,y,rcond=None)
    colst=[np.ones_like(tt),tt]
    for j in range(1,nh+1): colst += [np.sin(j*w*tt),np.cos(j*w*tt)]
    return np.column_stack(colst)@c
def scanP(t,y,Ps,nh):
    best=None
    for P in Ps:
        w=2*np.pi/P
        cols=[np.ones_like(t),t]
        for j in range(1,nh+1): cols += [np.sin(j*w*t),np.cos(j*w*t)]
        X=np.column_stack(cols)
        c,*_=np.linalg.lstsq(X,y,rcond=None)
        r=y-X@c
        if best is None or r@r<best[0]: best=(r@r,P)
    return best[1]
for cut in [380, 420, 440]:
    m = t<=cut; mn=~m
    print("=== cut",cut,"train",m.sum(),"test",mn.sum())
    for nh in [0,1,2,3]:
        P = scanP(t[m],th[m],np.arange(80,600,0.5),nh) if nh>0 else 100
        p = fitpred(t[m],th[m],t[mn],P,nh)
        err = p-th[mn]
        print(f" theta nh={nh} P={P:.1f} rmse={np.sqrt(np.mean(err**2)):.2f} maxerr={np.max(np.abs(err)):.2f}")
    # alpha
    for nh in [0,1,2]:
        P = scanP(t[m],a[m],np.arange(80,1500,0.5),nh) if nh>0 else 100
        p = fitpred(t[m],a[m],t[mn],P,nh)
        err = p-a[mn]
        print(f" alpha nh={nh} P={P:.1f} rmse={np.sqrt(np.mean(err**2)):.2f} maxerr={np.max(np.abs(err)):.2f}")
EOF
python3 /tmp/e20.py
```

## [47] tool

=== cut 380 train 80 test 87
 theta nh=0 P=100.0 rmse=40.05 maxerr=54.60
 theta nh=1 P=202.0 rmse=13.91 maxerr=30.86
 theta nh=2 P=121.0 rmse=29.74 maxerr=44.53
 theta nh=3 P=142.5 rmse=69.63 maxerr=98.41
 alpha nh=0 P=100.0 rmse=5.87 maxerr=9.49
 alpha nh=1 P=1499.5 rmse=10.00 maxerr=20.78
 alpha nh=2 P=1499.5 rmse=245.47 maxerr=675.88
=== cut 420 train 120 test 47
 theta nh=0 P=100.0 rmse=20.67 maxerr=26.13
 theta nh=1 P=323.5 rmse=10.16 maxerr=21.95
 theta nh=2 P=410.5 rmse=94.04 maxerr=212.94
 theta nh=3 P=162.5 rmse=24.88 maxerr=37.91
 alpha nh=0 P=100.0 rmse=2.82 maxerr=5.28
 alpha nh=1 P=1499.5 rmse=1.47 maxerr=3.41
 alpha nh=2 P=1499.5 rmse=17.11 maxerr=38.45
=== cut 440 train 140 test 27
 theta nh=0 P=100.0 rmse=6.84 maxerr=12.63
 theta nh=1 P=394.5 rmse=23.36 maxerr=37.61
 theta nh=2 P=149.5 rmse=8.53 maxerr=11.18
 theta nh=3 P=139.0 rmse=0.89 maxerr=2.11
 alpha nh=0 P=100.0 rmse=1.48 maxerr=2.85
 alpha nh=1 P=1499.5 rmse=1.11 maxerr=2.40
 alpha nh=2 P=1499.5 rmse=0.81 maxerr=1.39


## [48] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e21.py <<'EOF'
import numpy as np, pandas as pd
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, Matern, RationalQuadratic, WhiteKernel, ConstantKernel as C, ExpSineSquared
tr=pd.read_csv('data/train.csv'); o=tr.dropna().reset_index(drop=True)
t=o.t.values.astype(float); g=o.gamma.values
ts=(t-400)/100.
def polyfit(tt,yy,tq,deg):
    X=np.vander(tt-467,deg+1)
    c,*_=np.linalg.lstsq(X,yy,rcond=None)
    return np.vander(tq-467,deg+1)@c
def sinfit(tt,yy,tq,nh,trend=1):
    Ps=np.arange(80,800,1.0); best=None
    for P in Ps:
        w=2*np.pi/P
        cols=[np.ones_like(tt)]
        if trend: cols.append(tt-467)
        for j in range(1,nh+1): cols += [np.sin(j*w*tt), np.cos(j*w*tt)]
        X=np.column_stack(cols); c,*_=np.linalg.lstsq(X,yy,rcond=None); r=yy-X@c
        if best is None or r@r<best[0]: best=(r@r,P,c)
    P=best[1]; w=2*np.pi/P
    cols=[np.ones_like(tq)]
    if trend: cols.append(tq-467)
    for j in range(1,nh+1): cols += [np.sin(j*w*tq), np.cos(j*w*tq)]
    return np.column_stack(cols)@best[2], P
for cut in [380,420,440]:
    m=t<=cut; mn=~m
    print("=== cut",cut,"ntrain",m.sum(),"ntest",mn.sum())
    for deg in [1,2,3]:
        for K in [1e9,90,60]:
            mm = m & (t>=cut-K)
            p=polyfit(t[mm],g[mm],t[mn],deg)
            e=p-g[mn]; print(f"  poly deg={deg} K={K}: rmse {np.sqrt(np.mean(e**2)):.2f}")
    for nh in [1,2]:
        p,P=sinfit(t[m],g[m],t[mn],nh)
        e=p-g[mn]; print(f"  sin nh={nh} P={P:.0f}: rmse {np.sqrt(np.mean(e**2)):.2f}")
    for kname,k in [("RBF",C(1.0)*RBF(1.0)+WhiteKernel(0.01)),("Matern",C(1.0)*Matern(1.0,nu=1.5)+WhiteKernel(0.01)),("RQ",C(1.0)*RationalQuadratic(1.0,1.0)+WhiteKernel(0.01)),
                    ("RBF+per",C(1.0)*RBF(1.0)+C(0.5)*ExpSineSquared(1.0,3.0)+WhiteKernel(0.01))]:
        gp=GaussianProcessRegressor(kernel=k, normalize_y=True, n_restarts_optimizer=3)
        gp.fit(ts[m][:,None], g[m])
        p=gp.predict(ts[mn][:,None])
        e=p-g[mn]; print(f"  GP {kname}: rmse {np.sqrt(np.mean(e**2)):.2f}")
EOF
python3 /tmp/e21.py
```

## [49] tool

/usr/local/lib/python3.12/site-packages/sklearn/gaussian_process/kernels.py:455: ConvergenceWarning: The optimal value found for dimension 0 of parameter k1__k2__alpha is close to the specified upper bound 100000.0. Increasing the bound and calling fit again may find a better value.
  warnings.warn(
/usr/local/lib/python3.12/site-packages/sklearn/gaussian_process/kernels.py:445: ConvergenceWarning: The optimal value found for dimension 0 of parameter k1__k1__k1__constant_value is close to the specified lower bound 1e-05. Decreasing the bound and calling fit again may find a better value.
  warnings.warn(

=== cut 380 ntrain 80 ntest 87
  poly deg=1 K=1000000000.0: rmse 81.80
  poly deg=1 K=90: rmse 81.80
  poly deg=1 K=60: rmse 78.50
  poly deg=2 K=1000000000.0: rmse 57.76
  poly deg=2 K=90: rmse 57.76
  poly deg=2 K=60: rmse 50.27
  poly deg=3 K=1000000000.0: rmse 33.17
  poly deg=3 K=90: rmse 33.17
  poly deg=3 K=60: rmse 25.16
  sin nh=1 P=799: rmse 34.96
  sin nh=2 P=799: rmse 348.94
  GP RBF: rmse 59.88
  GP Matern: rmse 66.11
  GP RQ: rmse 59.88
  GP RBF+per: rmse 61.79
=== cut 420 ntrain 120 ntest 47
  poly deg=1 K=1000000000.0: rmse 68.82
  poly deg=1 K=90: rmse 55.21
  poly deg=1 K=60: rmse 34.65
  poly deg=2 K=1000000000.0: rmse 18.03
  poly deg=2 K=90: rmse 22.63
  poly deg=2 K=60: rmse 48.18
  poly deg=3 K=1000000000.0: rmse 61.31
  poly deg=3 K=90: rmse 85.45
  poly deg=3 K=60: rmse 114.26
  sin nh=1 P=799: rmse 57.73
  sin nh=2 P=799: rmse 138.60
  GP RBF: rmse 44.05
  GP Matern: rmse 22.33
  GP RQ: rmse 52.99
  GP RBF+per: rmse 52.12
=== cut 440 ntrain 140 ntest 27
  poly deg=1 K=1000000000.0: rmse 41.62
  poly deg=1 K=90: rmse 11.61
  poly deg=1 K=60: rmse 18.43
  poly deg=2 K=1000000000.0: rmse 30.81
  poly deg=2 K=90: rmse 55.03
  poly deg=2 K=60: rmse 55.20
  poly deg=3 K=1000000000.0: rmse 69.37
  poly deg=3 K=90: rmse 55.36
  poly deg=3 K=60: rmse 6.00
  sin nh=1 P=292: rmse 52.43
  sin nh=2 P=156: rmse 8.12
  GP RBF: rmse 22.74
  GP Matern: rmse 8.07
  GP RQ: rmse 15.84
  GP RBF+per: rmse 23.24


## [50] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e22.py <<'EOF'
import numpy as np, pandas as pd
from itertools import product
tr=pd.read_csv('data/train.csv'); o=tr.dropna().reset_index(drop=True)
a=np.deg2rad(o.alpha.values); b=np.deg2rad(o.beta.values); g=np.deg2rad(o.gamma.values)
def Rx(x):
    c,s=np.cos(x),np.sin(x); M=np.zeros((len(x),3,3)); M[:,0,0]=1;M[:,1,1]=c;M[:,1,2]=-s;M[:,2,1]=s;M[:,2,2]=c; return M
def Ry(x):
    c,s=np.cos(x),np.sin(x); M=np.zeros((len(x),3,3)); M[:,1,1]=1;M[:,0,0]=c;M[:,0,2]=s;M[:,2,0]=-s;M[:,2,2]=c; return M
def Rz(x):
    c,s=np.cos(x),np.sin(x); M=np.zeros((len(x),3,3)); M[:,0,0]=c;M[:,0,1]=-s;M[:,1,0]=s;M[:,1,1]=c;M[:,2,2]=1; return M
Rf={'x':Rx,'y':Ry,'z':Rz}
def logvec(M):
    # rotation vector from matrix
    v=np.stack([M[:,2,1]-M[:,1,2], M[:,0,2]-M[:,2,0], M[:,1,0]-M[:,0,1]],axis=1)
    return v/2
angs={'a':a,'b':b,'g':g}
best=[]
for axes in product('xyz',repeat=3):
    if axes[0]==axes[1] or axes[1]==axes[2]: continue
    for names in product('abg', repeat=3):
        for signs in product([1,-1],repeat=3):
            M=np.einsum('nij,njk->nik', Rf[axes[0]](signs[0]*angs[names[0]]), Rf[axes[1]](signs[1]*angs[names[1]]))
            M=np.einsum('nij,njk->nik', M, Rf[axes[2]](signs[2]*angs[names[2]]))
            # space frame: dR = M_{i+1} M_i^T ; body: M_i^T M_{i+1}
            dS=np.einsum('nij,nkj->nik', M[1:], M[:-1])
            dB=np.einsum('nji,njk->nik', M[:-1], M[1:])
            for lbl,d in [('space',dS),('body',dB)]:
                v=logvec(d)
                # spread of direction and magnitude
                mag=np.linalg.norm(v,axis=1)
                mean_mag=mag.mean()
                dirs=v/mag[:,None]
                md=dirs.mean(0); md/=np.linalg.norm(md)
                spread=np.std(np.degrees(np.arccos(np.clip(dirs@md,-1,1))))
                best.append((spread, mag.std()/mean_mag, axes, names, signs, lbl, mean_mag))
best.sort()
for x in best[:10]:
    print("spread_dir=%.2f deg, rel_mag_std=%.3f"%(x[0],x[1]), x[2], x[3], x[4], x[5], "mean rate %.4f rad/day"%x[6])
EOF
python3 /tmp/e22.py
```

## [51] tool

spread_dir=18.40 deg, rel_mag_std=0.545 ('x', 'y', 'x') ('b', 'g', 'b') (-1, -1, 1) body mean rate 0.0342 rad/day
spread_dir=18.40 deg, rel_mag_std=0.545 ('x', 'y', 'x') ('b', 'g', 'b') (-1, 1, 1) body mean rate 0.0342 rad/day
spread_dir=18.40 deg, rel_mag_std=0.545 ('x', 'y', 'x') ('b', 'g', 'b') (1, -1, -1) body mean rate 0.0342 rad/day
spread_dir=18.40 deg, rel_mag_std=0.545 ('x', 'y', 'x') ('b', 'g', 'b') (1, 1, -1) body mean rate 0.0342 rad/day
spread_dir=18.40 deg, rel_mag_std=0.545 ('y', 'x', 'y') ('b', 'g', 'b') (-1, -1, 1) body mean rate 0.0342 rad/day
spread_dir=18.40 deg, rel_mag_std=0.545 ('y', 'x', 'y') ('b', 'g', 'b') (-1, 1, 1) body mean rate 0.0342 rad/day
spread_dir=18.40 deg, rel_mag_std=0.545 ('y', 'x', 'y') ('b', 'g', 'b') (1, -1, -1) body mean rate 0.0342 rad/day
spread_dir=18.40 deg, rel_mag_std=0.545 ('y', 'x', 'y') ('b', 'g', 'b') (1, 1, -1) body mean rate 0.0342 rad/day
spread_dir=18.40 deg, rel_mag_std=0.545 ('x', 'z', 'x') ('b', 'g', 'b') (-1, -1, 1) body mean rate 0.0342 rad/day
spread_dir=18.40 deg, rel_mag_std=0.545 ('x', 'z', 'x') ('b', 'g', 'b') (-1, 1, 1) body mean rate 0.0342 rad/day


## [52] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e23.py <<'EOF'
import numpy as np, pandas as pd
from scipy.optimize import least_squares
tr=pd.read_csv('data/train.csv')
t=tr.t.values.astype(float); a=np.rad2deg(np.unwrap(np.deg2rad(tr.alpha.values)))
def model(p,t):
    P,e,T0,off = p
    M = 2*np.pi*(t-T0)/P
    # equation of center via iterative Kepler
    E=M.copy()
    for _ in range(30): E = E - (E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu = 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2), np.sqrt(1-e)*np.cos(E/2))
    return off+np.rad2deg(nu)
best=None
for P0 in [150,200,250,300,350,400,500,700,1000]:
    for e0 in [0.05,0.2,0.4]:
        r=least_squares(lambda p: model(p,t)-a, [P0,e0,0,0], bounds=([50,0,-5000,-1000],[5000,0.95,5000,1000]),max_nfev=3000)
        if best is None or r.cost<best.cost: best=r
print("params P,e,T0,off:",np.round(best.x,4),"rms",np.sqrt(2*best.cost/len(t)))
res=model(best.x,t)-a
print("residual std",res.std())
print(pd.Series(res).rolling(21,center=True).mean().iloc[::30])
EOF
python3 /tmp/e23.py
```

## [53] tool

params P,e,T0,off: [ 8.989561e+02  2.000000e-04 -4.319561e+02  2.989162e+02] rms 85.83257370514566
residual std 85.82813250537336
0             NaN
30     119.072994
60     110.237206
90     100.760167
120     88.083758
150     71.849114
180     48.919209
210     18.659080
240    -13.584401
270    -41.420238
300    -61.959920
330    -76.501336
360    -87.602167
390    -96.846885
420   -105.703253
450   -115.116101
dtype: float64


## [54] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e24.py <<'EOF'
import numpy as np, pandas as pd
th=np.load('/tmp/th_un.npy'); a=np.load('/tmp/a_un.npy'); t=np.load('/tmp/t.npy')
def anomaly_test(t, y, e, sign=1):
    nu = np.deg2rad(sign*y)
    E = 2*np.arctan2(np.sqrt(1-e)*np.sin(nu/2), np.sqrt(1+e)*np.cos(nu/2))
    M = E - e*np.sin(E)
    M = np.unwrap(M)
    # linear fit
    X=np.column_stack([np.ones_like(t),t])
    c,*_=np.linalg.lstsq(X,M,rcond=None)
    r=M-X@c
    return r.std(), c[1]*180/np.pi  # residual in deg, rate deg/day
print("theta: e, resid_std(deg), mean rate deg/day")
for e in [0,0.1,0.2,0.3,0.35,0.4,0.5]:
    print(e, np.round(anomaly_test(t,th,e),4), np.round(anomaly_test(t,th,e,sign=-1),4))
print("alpha:")
for e in [0,0.1,0.2,0.3,0.4,0.5]:
    print(e, np.round(anomaly_test(t,a,e),4), np.round(anomaly_test(t,a,e,sign=-1),4))
EOF
python3 /tmp/e24.py
```

## [55] tool

theta: e, resid_std(deg), mean rate deg/day
0 [ 0.1578 -1.0351] [0.1578 1.0351]
0.1 [ 0.2029 -1.1224] [0.2029 1.1224]
0.2 [ 0.2567 -1.2043] [0.2567 1.2043]
0.3 [ 0.3193 -1.2812] [0.3193 1.2812]
0.35 [ 0.3542 -1.3178] [0.3542 1.3178]
0.4 [ 0.3916 -1.3534] [0.3916 1.3534]
0.5 [ 0.4748 -1.4216] [0.4748 1.4216]
alpha:
0 [0.0257 0.7318] [ 0.0257 -0.7318]
0.1 [0.0248 0.6084] [ 0.0248 -0.6084]
0.2 [0.023  0.4972] [ 0.023  -0.4972]
0.3 [0.0205 0.3973] [ 0.0205 -0.3973]
0.4 [0.0174 0.3081] [ 0.0174 -0.3081]
0.5 [0.0141 0.2294] [ 0.0141 -0.2294]


## [56] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e25.py <<'EOF'
import numpy as np, pandas as pd
tr=pd.read_csv('data/train.csv'); o=tr.dropna().reset_index(drop=True)
a=np.deg2rad(o.alpha.values); y=o.gamma.values
for k in [1,2,3,4,5,6]:
    for K in [1,2,3]:
        X=[np.ones_like(a)]
        for j in range(1,K+1):
            X += [np.sin(j*k*a), np.cos(j*k*a)]
        X=np.column_stack(X)
        c,*_=np.linalg.lstsq(X,y,rcond=None)
        p=X@c
        print(f"k={k} K={K} rmse={np.sqrt(np.mean((y-p)**2)):.2f} maxcoef={np.abs(c).max():.1f}")
    print()
EOF
python3 /tmp/e25.py
```

## [57] tool

k=1 K=1 rmse=9.14 maxcoef=120.9
k=1 K=2 rmse=5.03 maxcoef=375.2
k=1 K=3 rmse=3.25 maxcoef=526.8

k=2 K=1 rmse=9.75 maxcoef=41.9
k=2 K=2 rmse=3.53 maxcoef=44.1
k=2 K=3 rmse=2.67 maxcoef=42.2

k=3 K=1 rmse=20.62 maxcoef=40.1
k=3 K=2 rmse=15.60 maxcoef=40.2
k=3 K=3 rmse=14.93 maxcoef=40.2

k=4 K=1 rmse=31.58 maxcoef=44.4
k=4 K=2 rmse=31.39 maxcoef=44.5
k=4 K=3 rmse=31.16 maxcoef=44.7

k=5 K=1 rmse=34.48 maxcoef=41.1
k=5 K=2 rmse=34.27 maxcoef=41.6
k=5 K=3 rmse=34.06 maxcoef=41.9

k=6 K=1 rmse=35.72 maxcoef=39.0
k=6 K=2 rmse=35.55 maxcoef=39.2
k=6 K=3 rmse=35.45 maxcoef=39.2



## [58] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e26.py <<'EOF'
import numpy as np
th=np.load('/tmp/th_un.npy'); a=np.load('/tmp/a_un.npy'); t=np.load('/tmp/t.npy')
best=[]
for m in range(-20,21):
    for n in range(-20,21):
        if m==0 or n==0: continue
        if np.gcd(abs(m),abs(n))!=1: continue
        v=m*th+n*a
        # remove linear trend
        X=np.column_stack([np.ones_like(t),t])
        c,*_=np.linalg.lstsq(X,v,rcond=None)
        r=v-X@c
        best.append((r.std(),m,n))
best.sort()
for s,m,n in best[:15]:
    print(f"m={m} n={n} residual std={s:.4f} deg  (relation {m}*theta + {n}*alpha ~ linear)")
EOF
python3 /tmp/e26.py
```

## [59] tool

m=-1 n=5 residual std=5.5754 deg  (relation -1*theta + 5*alpha ~ linear)
m=1 n=-5 residual std=5.5754 deg  (relation 1*theta + -5*alpha ~ linear)
m=-1 n=4 residual std=5.7040 deg  (relation -1*theta + 4*alpha ~ linear)
m=1 n=-4 residual std=5.7040 deg  (relation 1*theta + -4*alpha ~ linear)
m=-1 n=6 residual std=5.8293 deg  (relation -1*theta + 6*alpha ~ linear)
m=1 n=-6 residual std=5.8293 deg  (relation 1*theta + -6*alpha ~ linear)
m=-1 n=3 residual std=6.1912 deg  (relation -1*theta + 3*alpha ~ linear)
m=1 n=-3 residual std=6.1912 deg  (relation 1*theta + -3*alpha ~ linear)
m=-1 n=7 residual std=6.4204 deg  (relation -1*theta + 7*alpha ~ linear)
m=1 n=-7 residual std=6.4204 deg  (relation 1*theta + -7*alpha ~ linear)
m=-1 n=2 residual std=6.9622 deg  (relation -1*theta + 2*alpha ~ linear)
m=1 n=-2 residual std=6.9622 deg  (relation 1*theta + -2*alpha ~ linear)
m=-1 n=8 residual std=7.2669 deg  (relation -1*theta + 8*alpha ~ linear)
m=1 n=-8 residual std=7.2669 deg  (relation 1*theta + -8*alpha ~ linear)
m=-1 n=1 residual std=7.9347 deg  (relation -1*theta + 1*alpha ~ linear)


## [60] assistant

**[reasoning]**

> rt1.prd1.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

**tool call: bash**

```
cd /workspace && cat > /tmp/e27.py <<'EOF'
import numpy as np, pandas as pd
tr=pd.read_csv('data/train.csv'); o=tr.dropna().reset_index(drop=True)
t=o.t.values.astype(float); g=o.gamma.values; b=o.beta.values
for N in [40,60,90,120,167]:
    m=t>=467-N
    for col,y in [('gamma',g),('beta',b)]:
        c=np.polyfit(t[m]-467,y[m],2)
        vertex = 467 - c[1]/(2*c[0]) if c[0]!=0 else np.inf
        p=np.polyval(c, np.arange(0,98,20))
        print(f"N={N} {col}: coef {np.round(c,4)} vertex at t={vertex:.0f} pred@0..100: {np.round(p,1)}")
    print()
EOF
python3 /tmp/e27.py
```

## [61] tool

N=40 gamma: coef [-2.25000e-02 -2.29500e-01  3.03355e+01] vertex at t=462 pred@0..100: [  30.3   16.7  -14.8  -64.4 -132. ]
N=40 beta: coef [5.40000e-03 3.79600e-01 2.04443e+01] vertex at t=432 pred@0..100: [20.4 30.2 44.2 62.5 85.1]

N=60 gamma: coef [-0.0305 -0.4921 29.0681] vertex at t=459 pred@0..100: [  29.1    7.   -39.3 -110.1 -205.2]
N=60 beta: coef [1.64000e-02 7.97000e-01 2.28777e+01] vertex at t=443 pred@0..100: [ 22.9  45.4  80.9 129.6 191.3]

N=90 gamma: coef [-4.20000e-03  1.07400e+00  4.35332e+01] vertex at t=596 pred@0..100: [ 43.5  63.3  79.8  93.  102.8]
N=90 beta: coef [1.60000e-02 7.59000e-01 2.23761e+01] vertex at t=443 pred@0..100: [ 22.4  44.   78.3 125.5 185.5]

N=120 gamma: coef [7.50000e-03 2.01960e+00 5.54252e+01] vertex at t=332 pred@0..100: [ 55.4  98.8 148.2 203.5 264.9]
N=120 beta: coef [1.15000e-02 3.75300e-01 1.72603e+01] vertex at t=451 pred@0..100: [ 17.3  29.4  50.7  81.3 121.1]

N=167 gamma: coef [9.20000e-03 2.19290e+00 5.80405e+01] vertex at t=348 pred@0..100: [ 58.  105.6 160.5 222.9 292.6]
N=167 beta: coef [ 0.002  -0.7007 -1.7243] vertex at t=639 pred@0..100: [ -1.7 -14.9 -26.5 -36.4 -44.8]



## [62] assistant

**[reasoning]**

> rt1.prd1.3KtA/DaWK06k1daCZ0Y62Y7nOjIUUuhMPb9M2kNmi1eTKT3etRrfYWp+dlAZ+/Q77W1IvCul7vEhk2jPRgjX8NulyNcG43I913cfMMN7nL4e+x0VfDWwWhYMhDwdkNnoJ4gMLJjoW9+l8BFPUhoaHVN+SOVXPpFOWQP2eSRj1ihWKWmDQIN1/i6J+MEpWKCduiFy8lE7mdeK8VabHh/JZCIfVq4fhfApStOsVzTpNlv23P9QdtL8ZTBA3143gQYtmHKxqyLm62JyjWn/6jh4CeV6qRtZJxD+nEKcG+iiTVUzUSo6uxhW3a9PLya/CtBvTrv0BHSst5r1KiNd6vDi46xuQIhb4zpCZEiw2XWRrWqP1mQZHGFbeCnpDm9Xsi5e7vmoJf0nTsPoHoZpgxoNMiz7llB0llL6MEwvJLhkFU/j8EqUuJr/IYkmk4zPvw0Wj8HqfRV7Zz60KL1cIkpni4jv1SM2yMDx09Nc9oePGkj0IZmprSNJakjOnyOQtWlcMxmYI/rdwaluLfAmn/fU5aAJBHIZi4v5PpxOoHGYXU3lUCzVPs05CYC2/3r4HZi3cXGEsDbSM89ofnBXvTAfJTgg66t4BNrgDFwNcXXfl1YeZQ7E0h5JvuY64wDAmRRnYj7iFvFAAWp88ocr8jL7GrehiYym8OAmvWuFB8NwUGjFb71ER1UK4igzUkABrBRhXsrYP65uTiMQdJlh8ojshvUfIaVvKkFtpnogV/ofQeDXkeHxAqrkFS0qySncFnL5ZPBb6mOfp2Z4BZ73MxHFyS8QtDoUcUX8aFW9yjf6NSEtVOsu4jzCXV4JaXyRiESQC9jBO4USJe/++KeSFUFaFKGLq6TNMmWwNhFpkvWvdGCVftFdjwExC0wYv8xynh4heiAvacFQfvJsZyKclutUqU2E2Yexd0840hFa8e2xFeFARyNFEPwU7Q5P17eK95t7d43+pMdpYNJ6ZkHp1NGEhdduxO+QhIQGfKCyxcHneqEfDlr5csuHH4wfcA0iKQWysZvm26/eY8FFE/CFD3lcSQ+JXtY8/vvQ53JK1LhiwW42dAErIYM3jb053IjO6TTNJ2YKiDVaca3ZRV5U7Aw2TcSSM21Tnc+lVUhcQ1jn78lZ4BQht73PzrNKM6+6pypvZw77uDBi+P+NDYrMjc/3nj7pk2cD4yev/CB1vQobmG3fgm1wIANqTWzZfh9I9sXineOIUy2BbC/GjBy0WXZH9BY+MTgPXwli1p31dJoVKOgTQ+RmjTGg4JOIZ1maCYD0fp3MjT8irifGVukskQdkxtdPtCCviJvX0a7558eWI5lwFtSgK6HM/Rtobtd0Gd3L8wWMdpK8yXj2E0t0qOa8Fvk6+gReSRmkYOjg54gDiJsgk12eOSVoXv9lHpROznAvWvgRdaI0Ij3Pivh82h9W6rw4e6XE4mfzwJbowdLoPm/UQfWABSFwjvrL7uWJjYn42m9vNZKHl9BK2bvYJHNWXCAvIjTx+UB3/y8qd2XOU57dvrRmmzC+sa9CKIEU95hrid+g+aNBpCKMYpmWG6KpDDEqCYMC0uC/zs45uOvc2nZUPxQUO/jel3lvJybCk6dYDzfLosEc7Mpl90DlbNF3LTH6nAki0rGQ+HrCoha2v+3RVHjRhuR7UgUFSfjRNi3f/yKDBWZxXVoppfk+w8yfznf1lCHwCCHNAx06VyRH4QtX68VjrgkvfTnEOb0F8MQFAkmePVShJmv3ih7gOqT16GCgBfOJAIfHpx2GEzpHfsnKtTqCbSEezMnFXohyALzHGFmAqy8sWc7cbrKL6nLkYxChlooywfk/HwkA0t7wfSb1dowWca4JzS9M8SOiHbnLIUW2pTXpiCCYy1TBZ7kxx72RVGZaBWmzz70EVUVhiXoSsQPTKqc4rLrLRsO9NCJExZyONgMpmtCtBGpVNjNslVvXloqiVJEtI5nt4IdJKN1GGFF2MJyLs8W8xepcmVTxBJYjBuungcV5Rbq9mz4Lwekrot00AHwj5Ua9AM8p2JRT9CBhLCr8ROnsuw+GXMdZcvTVMurjiv5ry/9g+QjbzCkjkHfTN65gNJBHncRPa1DNT+VVdMkSWJ4jyjS2JUGfAxsSSyRzLetN6t8MlW05ju4YRuzDI/QmZthRD9feu6ld/OzS9eSn8FpMtKXYEvSAR1qw9koY4+txva94TmbDB3rFo+h88R1KiElUxYnHJCAM31d9hulz7LMsTWY4lo7eBXr2mNuXRUqAbkvBusU/qp5GD3gk0qdq83q/g3jRnnIKRQM7P+8hy7EZ5E3OBWxwJwZaFBv/Nary+4682WBy1ZJ3UHCZWlc7ZPHm5MII/KL8Ww238xdBNyVeBqscTjlpVRblMV+U1irh1B233FbdhAD6w7+e2+Tow0knpPW/wEOnpgpJ5B9DKOpjhhB0v2hEfueLiMEh1iA948TBR0didbrgzT2A/nUOFA5eXwXeGOUPDyO72hJR8JWzwlmWglmNGXLZ8vOpQ2H1scwMJrqDtNMxQLMIE2ieORMWxI1eGMI9pgaXSlHiguqP4QZdbjBRDpkGShGLlD79FWWcj06vy90Dldlq2pEZIuz34SCZxBOSiqKMO+rzht+rYlYepy+ijTSWZKe7Cvd2Xiao4p91im2R/3CR1fDTBLoBDoCGnSTjRTKWMjtuVBC2zIfdq6lj3Nogn5UB9neeoFZfJfpNucTQv180HzaHChNnBj5E5GyHnD+Rw3t1JMqqctveq1qaBEmggQz6gaVfZs7gT0p/QZnQJaUpX98IzdcEQsP4v3duOxzL7Nyznawq0B5WaS4Ml7rNLoM0SJkaXtlJfHuMlEiXEzS1a5lEF86lR+6ehNMYK6rtoC/ws+UUutdw2074rczh6lCwNyKG8XmzmkhXbzW+LBxJuI6uirpt4OQxUHslpWmRKX1gKldk7rePemQ9DQz6TPjBW0EwilhtmuiPjjFGD1Vec3GOQ6HknAj3xjt1i4CTP0q5Nh7wnIr0Yx/F2xkaMdqcDbhIMw7fo/d+6AOAcONmBvul7fEQi+HLHb/bdx6yeJWbGsW1M5Bow1UB9Yo93cRwe+SppCMvy724aLIQgUMTZr8rqxbwJkzdhnWI+E6/I12YAuKBHHMVcl7owJh8D02ugypzOI9xqr3xi1bmLi8lB9UALACZRxf/zqRdGugHOSlRVNSi9wrEA/6XJI+rerMTrsC7eKNbnQCKxYCsUFWQaN4mBJnK6lSkZJauSjRetjvzFmmwy3NQp1IB+y5xUcGG2QJJ27qSPsG6/aIPmU0Dx0s1TDA/d6AIoLFHi5XRHg0IgqzJY0j4giZNezrUo5eEnHwJ1t5bArI4liWAchReGO5/rtpMzmyF67wzjLSmNTAlfSz7SRulyecy4Xpt6UXjJydcxaX2lhdzKl+0ldifPq9mNuPJsThftmzzeM7Ev9CR+eKalRavrJwCT07Eyqc0iwiuaUE+p5ilY5o/BuXFawNTHIXq+3TDqMiI3FSlBUpFsef3xXFBHL6srU+z66VocWWkvHooE9YFVp90waliZlUOuGQ1u00la+oGBlAYDBqnBQGR4riCJyDdI+4wcXHgIJF+1O+rjuLVx3OfzckErmSa1mK65Ce1hgjsCzuOKLUHRmqgBM9z55nmZMv1mnFRxvinVkBKEeNOr2chj6WdfGscZodXi8eklAfFA4F1cBnrKQcOX6xzu5xQhkWpTlsAZydGSX2N6gL8egUbdFkcnle5g0Iy7DMFJpj5nJq72bSBVRw+ThwuD9inzV323uEaoxBMLcZn75CSqNsU8Rm9dEGCaw6qG+YoabTo3ME6q0GVhbaxljO6rOWCh9uZEoZZjJIccCYj0LQog4R+rAfncgE9g96pGKQLdcUg/+fE1mdGgCtw+bUGGM5PnSUyvJe+BBr28zb0qVqdtVINnVQErNdyZ7R4dwBjTJ5RGzvgCRkmkpfCDURaJ/OLLPJ2Ik6mTF30djJ+E2T0Gp0vT1db1aNssN47IFSsF73nmvJgQInauN04HThBefdL36k6/qGrbxf3iFlIAGllPscWsgd90BtnDcxhYN67omQ3X4Z6WokT8OLHYvie7aSst2rqrqkR2dq/f/LFLbC/xBuSJqaDMgy1ZmQyNs4TluP/HJnD8AeDQcCu0rQd2ggMnDQT4uLhhnrY7/HouGrGGh5ig18V5wO0X8jHigic+SYmV3OpCBWlTbhONGNEDPdVlV+6VV+dKTUxZ+ykX+vZEB6kxJVNdLEXU9yIMXiXRsEO43dxN7GAJ5wflQCEQf0SdT2WbNs4KhTygYB68ZWQhM7TpttAzV5P6ih4ai62UQoVuAxZk8N2sMGickFgbaHLOnSP32Xp53ECRgZfAzXl1LrIcfMBAAMkIyECGpfXS25TNFBINIt/+59Y6+mjSOhV/GbDSQJNapMxm160qAGxG+qD/OvrMmx5ukCkbygv534QmCiVmLRWatVS2tvLyX23jDxTykEN5ma16at2+5UxSfZH2lG1eUe/e81YUCzJGmzsT94mCav/daIQtmBhiKkXXZqEQORG1i7lYazlIw1NIfxCaqvnFw8mvt6gBn2uUtf4z95zgmGSGuksTd84qcd0mR+YRfOh7azy3Xw8yoyrNSGmTZ7KGl6vJA4V81F0YT5gvJihxpEpExq3nbabSWjSaOjRgvBmenJGpZGginj8EMIcNKxYzfffWDuE6Rk/gbWAgsURfT1Z92I1vUQpiPPKkzAtcb9TMayJ0P0H8ls46jbN6pLaLwvjjIZ0+1JvVHpeEOjmrw3/kiOk04fAOXzhCo3d/IT4tNoAy8Sk5XVaaym086c6AvBD57TyWsylaji9Uz52ADx2C2hJFKwu4ls7RRfGtHPfweLNyojZxaPpf5Q5M8eGWEyq15JrcG5k3Xv1/Yo57jKAT+xpeVmoS6R2VcCIeDmbqF4uZvq3dnIy8GNW/9yYEw96tvPY3HwL/MYBgs8UHOI983AbPENCu+wY0RTwWNZ64KPb0299Gg9vTEDo+eCwqJrZvpuXleqo7G34Z59jXgwS1SF5jSJSVJmAiR7EHdl/5kQoWKGKRJfKhLoXqbN9ZoFG4cxtuzl2iDbsobWMyxcukMsEsLe8AEIRfaysa7Zs2YQ9q1wby7RKbOFqmdqy60FKyes/wHsgpH2eKsMK1BLSKxOiil9fGeZTxzItyqTIqasMP0Z4FL6S6tFWxTGqwo67zTNV94jn3hv2RTOMrrPeBh8dgDctfFdMGyXN8n7sJPMXqgJwEWYo3updqLIcamwkBChfDrn6fYVA2W9EFIq2wKCnpuwaaegiPNUwh98L/sliF8W8uLs+zaLiTudefuGjjmygI/XYMCmh/ZY4Nh7immPUUVwUubs5FzWpv4LR4wI14CqiaOSGVO7M0BDMoUa3wXfKHsj43xDSy5izW7iVKyKdZB5Wkp395P1LpV0Pit/n7pXDhzUEfOvAa518L8otDsNpc4iWrTTiKHSBglD2ThTDLPDMpslArW03PTacCtngHxI/jwfDoIGoYUoMfR+eM4liS0jTU47sG3n4kGAqwh8wqW2Saf/E8VEzzvKunsfpwsXnoobCV/Pd9odKg6tDcMAvF09jKseuwkDFuYAtidNig0qSA3yGKwg4pG64eJHDaSOY/Ow0TAf7bhj0j4uRNmTUTaDocdsWY5ES2207zgRJgqHbK/OPlqIP88inTRISLlJKrtIGWKHg5OuJSQiBcHEKl16U/Mpo/d7WzVHejnqOwggmahl+h5Srbgr4pvTCARWE3bszeiLrnvK/r8S00VhCb+Tag3y7CCX70nBxCITHDtlhn0cZDvQi+M/Fj3NlquuhrPuJAQm+feRbi/PwxQDptVVg92SW7pssA2//7jtJSbR3tOUFr0R7VX/6RbPaxncHSgJtBLe0eQWegb2JmHxtfU9/B5R8l+N2LaG8Qxdth6sM4CGDHofySoEScYrWGtT0y152QH3w4EQ7kmbyv5GYIAiiZ+qeMNtBi6H01WVNQ6DtsUCQ2jx6d/JjV0cHQSzprl9t9/hpFIXy24ceGC4BbNjMdxmRDZEdmvje4XiFRIz00iyazKwDUKCWpj43141DU7z9w6wP+pKhlOKCktLvqTyF27m+Z3GBUD0uezxex/V8jw6ywENmeqdgKVFK0+EP8BkRHRlKguqH+V9u3FUEw5RbQoue6j9bIFvpulFC9hKEc5FTJ/9KY0ZGwF8Y1Ul2/NjjjcUotF/J+AiUuxRdfKHbbo5KwmTlUHzQl3zgboSmYQjdiNuFD7pix4XgREF1bnHJkOFp/S0qaqp0jMb7KpGQZZL1Q98pvgwcs1IX1oAF6XRKajqTZj903OLlekoRALs5k9wgSLB8RZc9ByorZfS7COL4L7bOJRg1YhQ7t5WBparSHnVnHRwPNtQsN2JUftnoI6UkHJbWH77e+oh67qD4EmZenV82h3mVY+zC7RBuXZPVVd8ypOes5IK/ITxjShU1Qb/UFZl+sdPPqmBLdtr11VzyQ+BHOMDxN997/YnA/RpOopPD37heeaA6EDACFhCd9020J6ilZqH8bvgzgGR9n9zbb1XZobhWCyG8EV7IwrZ+R/+zAJGrXbsc2tuIwptNBNClCnt3f2d6xKAMz4VXjcaf6vuKstdzqhjU1tw84Paodw1qXR5AYR36rWJ+pVCnnW5HSw69Y2H5D4LjnSUn5eRM6rqUpISg1CWVkec0WbxeTk8s6ebquxsnTSpJlA000KpUricRSHssFz56BT56OYx3anbdGPXJFchqWBbfgQueVSvIryuIBnCA9AjLMCaAOBj/uIYyLrZmfQXkvcta0gv+fglX+NNKlH9LXJqAq/yMFy6Bj04ToA/F4cyXQhAZUCQei7/Chx7o/FLfemMJmWBOTNYaujXBmOQANrFtpyH8XddF+2To02wf/DWYYE6LdDBCn6yv7LvAPku7fuDv5hc6o+KvOqYtn8bH+5Ml9QdGoe0YPuy1MwAbU+3wGRbqCLD7xjHzTYu088ENbYjLOqXt+r2qo8CZPeZuBlwxje3BqLI/n97iuzKAICGm3oZdv7pQ9WqfIII/qRlzlq1Sw7HVRyoFfXYNqSFPo3Py+ODKP8cjTZ05/M4CS4Y/IpKQQFF4P7jcD9barP0382DRXZQO3BT06Ufog9ZkICpheJQGHOlngILrExZA0OYX/9CxKEn0r476Uv0fIfP7n1hazNlJHIzOQJBTomvuOwkPZ2nXQRl+rN6//qJfugucFDVbAvLobIWvmni+5+J7G5RcoEf4AvjsJAueaSPiUWAASS2k5Wzu+fQFQPFXQhbrfwiIDlS+RF7jpJigRacn07suv0PHzoIX63rcfqRJijpf2DCYZew1K8vt3bV2XET9C9ZTjn2hhvzBpD43KAoeKukt1GreyI2W9abHxV1iiZxvFJ/gqMDx3orDLVaxNdl6RD6N3CCfJWr/LJcpsjayVJDTOrqaV8g/a8x4cR/7bK/Y5fgBDHBIEJOaTG/McF6UAYLjtmwMYIjgBwdUSK+lgEsYmYM+7sg0cIRvp+f3wZWamm/5mJ/i+nHjA4bFrH4bRJQjXBDbCzcCRqZ6Y3M/WqZgbWRIFWUac6P/43vp0FfI3GOsGxN7B7E36wxzGFuIO05JMx36X5ZqIPsmz7kEsx66/EhW6UW0YSkMfzrVuq+9QMo+NQlvc5VDOiDm/Jw5DKz74AzIXBEHra1y2j7BzrolHcWe+n1CHgS+Z/jnXiOZJpUrXTSeA7TcdNUDBoRtpAZSP3c7Sq1+2quKvC5bdgBI/H6ZzXVb7qdD9DjMYxP3pjsEVZIUoOnn5TeQHUdPdoycEigOwWu0N1dbvpE39/1zdabXcO3k9PvXfCkLmfSvxfaF1LjxQ1O0zXzxVOdr04RHmfAv2DpYUzUyodx4FA1zGmmWHdM0LuaTwCqgAtVP40F4wsseJrFexUHBXXjrgCkh94WU8IBGnNaIFArJ+YBsl5UBUi9E0/Y9AV2+ltSzD5pveobXe2duF4H3IZSVaRlCPn2LdBiBbhVB9OGWDRAT2nKgkBfixlBXESE3HtTtFiroH44iNE3GMYBrSowRUIzvE7HthjaDK+uGqEpe32RIzWZn5Gj8+6xWPRxSwj9s6KbRD3ZMxQuk7qX1Xmhlb6wmQBjaER5RgMOpSXoATwFiQSlHiXdK//Zhj686KpZy4TkXY83M04i9oy/MKfvjW00IYcyyaes133JgEBjmd6i/a0GPf2jkJsefMeArwTYrUhtbCqD2Rw/+ybrKmpE0e3AVLC9ITzYSyKCBf4SKpVj+sCn6jOC0chVfXOFx1ii2QGTsomzBSTmU67AHTXB5gl4uiVPCMBce8/MnnmJxiYQV5ApfIpufPqeHsg2drkDaUHM5k8ltwMbbbMHR0L8xUL8trBOmdh+zX83bGKlZ2/LCtUGwUVC8MTHvXykVO3cQNr+PjYfFTiI2GpaaZ/rvrf4kA5juWhuLrNdO3jWj+CxBxCapLngyQ1hXuWYrBhNQYoERIYIveiH8oGVwlG+CMwliqRYjPCwL7h/HTGhxJijp9dIyGq03M4cCZiT5QICaMLbgpY7FyOqK2228fpy7hPXvcwnatUsyxP5Q/+H5j5Eyqvu2+G5WEjbXqamLWePgBEp+PMzLvnODy5rcMrZo9WIt7r1yTb/47EtZLSd3xZzPb+zbkpYJcaf06oPOdoVRJG2N5zbKRuNBsxOtP1Mqshed+kSi9deBPlR7m2tuHXYeEsfoOkcAJgDc1stkWfpO97gqnjEgPrKOW/LGHtCCIV8alqs21OvMxN/874D8Tea+9vUk6cYALnjkFoazhI8yInaMHNC+HuvPvJd5qQ2tZ1xeZr1p/ygQdA5RucKg2YAQSX2GxlKkJ7Q5ZRykKqc7IVrx4a9dKDS8BOm9PIzrnYv5T7IQtPJBbxcgU7HDbXmR0lCVw6prKYZ8hyNxDuCUB3ljcLxnR+RoEehRkgoDetVjzuKNQBXs034NFBXSJWP1XjpHdA/4KTlzbmOAvg4WrSDgfHQt03E0EuUk3od8ND7hVZ3w9DpUJvH24J1McQzfCqBt7+O5joQZLZqATDRthHmVvVXbFFyULSGexdYcZ5MA7JfTXGK7rSWMrUwdZwlWxHuBQ1YfqJuySGgV1jtI9y5FHkikcPnxLdU1/exF+QPY4Hw9rs26KqvNSgzZlpW0DU4FpZI1vhSgCf07kSz2bLjYh77mNIKZJ8gC0OoGWvaMCG2dmBwAlD7zpftYYNO9ky2zVRfQrPpB+uZdS/th4nFSD5kv1xkazanL0UQ9BSkZQ8aMGTXX0jU2znYRLsIBVNkiy3AqLI3XQHdluztttY/Jqlu/54kP8z71Dym/bvI/p6LwILvaEqIdj+gc62aPajqyryBgVMKFhaEKCzR+inipK8VpQkd9T1oaMBATaMqeoFZ87zzTwGXspEDH5uaqNkGZ+iTPKjM09qiOjrYjyhiixgAonxpTCgveWkkmGFDrrhd5/gCPvJXT6WJRt5GJTlfpsSIDXf8RBGHN+2RLl2/mcyTGpDvJ4dGMVMVydrGjIvaMDBSQPYBZlHfy1gy0VEikVGQfNEXsbZr7icFquqXOMw39U5AOfhNMWSnja5d+gS0TW1T7F6En/eL+phoE8xKy21g0X/vo4W99im6+GcUOt0nqVw4sJ5/Uwg3/L0wtSWxv951pKc2eSRHw26jMtSLhbS41F3kahNZNWjOpRo6pKHG0TZ0um/7s1eZBVcj5vTQ7KCk+bg/CQvwrpmbC3TIp3SbwlWuVy5XMn91ueL5A3dmn/lkXTjmlvEkrudGcJGKPIyYSi366YaLiZO0o+Do/Srt9tLZTXvICCY6anIji/DLi13K5Fgko9lp7h7drJeV/vJjQrWm4evnHtR5oL1two/Q52e2r7FT2dSxHIEJkQqxT9pLmAoKVTHVd3lkaP2SN7xI6NVeZSMrE4EkbYHxsQ/TcuApJm4VWGQCaZz1yp1pBGzACsqHzVboJ2TxoMkhZBuhNmihnCySmf1Y+PhFTgMEX/x1oyRXI1R3Xu5UA8ZxObGk5CMhMlSo13KXKxnS9xc41hNQUh6SXC7fYzRSws7XtmcxjZ9mYqiuf7XwDNYnxdHZuRXr5F75QuhQ+VIbIlXtkOFkYPTmvxBa6sS9VykToBCSuvuHlL2ATmZDUNw7ckZ2dFSCgprPT481hU4ptc9wXtRJnuBqlHqqTBAcD4dtiX7tiHpnOYMj949cO7C/JD3G+/twY4bwkwDUmHdqU7SHGFjBazMJkNDzshTagTrt7h1H3uPn47Vlmu8dkYrLupdBaYVft5XCZb0K8xvjHTy6hP2prqLziroU6uef4zKp0AyREa+uw4qANiCTyIzYdl1lpfCHhL6XakXW2S35xZqLDHW618MgJREZOJ9mZAQQDsihEQApA0CuuWFuifG6qLlvsoFISA06KKPkA+c2qwf1jN4M4FcjD/yxfmr58I31UvZAHFJKFG+jzewAuOCjeIjYAj62le39WRcWf3mYHz8NgCy7xq03ChuWz+7DvaGwNorIms4DQhbiKdoK23CFbb2EsUKUhWeufFZUdt+Lrhe6nSFHtv9jtSONQdkcQ409yPEVGIqDQOh8bKvcYOcGvGPhI8RaWq7/HYYNTi11T425lTSlTqw6EPG202JOrREjsl2ejoZ6vqS20Nso2ON4BaI0pAJ02eEHAamXT3U6lGVsWJI/Vd4s5VN/QAq1NymVcdJvAIRc44HEiiJAhWa0G9TUkIStpPcyFoS8pu0q9A8xGU3bNRQo7E2glYdj4mEwLW/7MzeQwvAwc57NzXndPBn+yWIXYPp5zIolMLT9hnXpycvil7VwOzsgZI33yK808RgMaZBqOtvF703JN4RUTZjA9SZOQXD193XPpGdmQ3JUg0B/R9Dc97Rhm72cEWU9o9H8JtH/V6mebJfBACav2CPdQPkWTiOJ9nmv2UlkCaXVtvDZ9aXGMuJsKfBcZUKVsdhGW22V3EZ4tkROVBrmNRcXuMpxWNqJF8h7K/HBLOma4/Whq9U9iqLvkV+sJP4RPvA6JanwWRZhgdDj47v5HqEcIG0aezsJ9yjj49JsmjWI54ATv1dNduMJieUAbNwR0amHGg0bfPEoI0pKjK2FCYC5y8X/7H6LVVpwpxaV7ecUTXmSRESo2MxySZf4igV6baKsEKuNP6XYiJSHdoAfhpiYRzSxA7wrZRlPF4LODmsbIye5qhFdp3J5MauabUNTxX5hg/KDZzWwXZ94fxClwm9fIfVDcvJKH9Iql07JoAABX7VCn2IUlXI4Nu+TbjVq70XLZyfAtQNKngyhC8HycZK1pMFKYnUOF0km29jUjNnCg3D3MDjzrOyBWraGZzY5t6Vk4xfWedBKspp0vKlf+FqN44Q4IdXJIdI78UvZE66Z2iEeI2uzAj783nL123jrL1xC3DtI9XjASBj5laFha/b6SOx54Zg5MBZkHzc802Cz5ZYTo7wxlzClnp7BTpAakpgcAHTgrVOdc1/iM8BxE6k/YuMT9T8eUlWxA2co/qvnDnjk0FMAwZonzF1JnP2fjYIXkoR6zTtNZ0n69wzlL5WEjlkgdRQwYfWiUuSKHM2pH3v/WXYzEKoFr2EtRZQeRAz88ryTIRvP+4HNwSt7Ub6jDrhxAi8m82DnekNCa1c6tjJ715/nOXFgKkPlgMlfj/eWgFHnqkyYrNsCh9BsVO+aKIUXQlZKZtpgFFmc+hVPm8bHm3Y7bHHQaTr52Wdiu7/47YVqVJfo2SWmArq/o/dQtEkV6KdrWffSs9oiFunv1NXU78xrEw2M+gxEecsQRTRPHC0QOGZdTimU64YMuCZRVywNMRCZPp/I6koexStr38tU3kRnka/UDxt27vV1zQSOTxg87bkBsi0mykAwbqjzrTXLQ7C2CVkj3+RY5USkEWy9pQ4sH9RrwEp/1x/NLmIK+c89apjMODQnvlk3XaH5nikM7kxB8vDxZBdXBWyISoyw52vcsGrnH2EXzMOT0OSBZitl5OB9lwR44DzAh4WaafqC1YZHCdOncRAyzYqVaT1c0m1+FU+b8ZKryXPf6a7dIilWTq9amyBnWo0tP1EVZXk4DR8p5mXmqlqLME8U1NmmMpFBRRieL9WcrEMGLNs2rTSUI5k7zjDH3eiyEwmg6F6CIlvppG4YLBulr0eTAVm12leZy6n5hmlqmDqNhn2l08W7c8C1nrZt1qIE8uvccqogJtbA8ud3vChbscPiorAIC24ur7yKtUflu4ScwzWhNqzxIBOg+EyzOM1vmzniOWIf1aDUvCi+OTSWYAzuLeeZ3nxJf00qczYxKjlOedtOm7KJZ99dj3PvLQTstObLzZLbhWHK5vZ93k+gmxpZ1NumkFF3eP0USJYwegYIqLDmWaBFHopC4gtp0rMvW8c6bwjliQJfHYXrMsA/zKnc3c/vFSuodSm3Fi8lLXzZJy33CqiEFV/QerAyT/fLGIqk7YAdz2nHHhkMiscCiJN9OKtTBGxPszp5DYhPcHO7q9fjiD0T4kayDHmwzlidHB2MHG8gHRF70R1l7t1Lj9mNM2Rd5n6ORFqqSi+0mLFF4sO4FSKlbZKiHfXNiaLc15OAOo6wysegfLnZ18uK8Ed02rbdot41qxCGhyy20erPXDNPO2mgb79daasSZkM4OBmZ0Ot1I4+Y4s2C3wyvvWVmE8QabD7oD/GSVe4wPKwxIiJ63RUcROoPhrF2XuvFdzxnsVJ/qBs+hbNpi4fwvqK6MMHpVsHZ8pKuGTHA2EU/d5AEH8xQx5lhfyPRcmb5R/5HAmtoicmKg0g10jh6SyeBww92wpMWXdWE7R4evuQZuETDFYSFbyQZq+5+VuvWHAthRC09D9CNreaPEyIzDvHN+WlpCAnBoh8vzNvsYq/0v1YnhV0akn01LKgMD4tuRfJXanwEbG5J06pBvpBa5wbnIb3pXLzq9G+QaBBFlQFiQm5SPLuxUwKbhakgm6GcSVUL3QgNzvhRy4qFfBJAT9sRX5+vDUXM9Ay0i2C8QFknoiolBQ2N/LB1pina9A6Ugq0QwHjy8n6nVw1gzcdJAnLV0UYS0UqMW/FJpLPVuRkjnKRt7IfeIw+4QYVBE0+t4YwAW9+hJYKGkoQyMzcOdS0N9PjLqKumPjCUJJ0ZO0LmLDznNtrzsAuv1MuvRHOnj7s2BXLIZXioW9q3oJfQ4kOVog/Xrki1v1NCQk3P76hb9sh/iK2QhFPtsabzPL7WjIxI3J/e6xXo03dRatLOiD0FEAm8Mqbrt/Dv92VdymTvF7SADs4Kq9gTAXdLNv6WLmIkLlqq4XRDcj3fV5AaQzpVijV5wNhJxMgbCmtW0t9GCzDOtHbZJ1sOMiSDEgxiyIV/ynRidR0xORAnN1Od1WbK+mpaJBV3JXi8E+hIqMpaq4vGhS99axOkNzC6d8Uskma1H9ly+rxF7+qOui/9BL39xSG50VndDF/QTrn35X1ScmsZ9Sn9eOLpodV4eapEQO5SlAavbpqadR6K4ntrYxnortMUE1jjIcS0axqHqDTPxrra3LYMT3iWh1WwBGap50+KZ9mgUofp16yBQ8wxo1TZiKtANAdkIY1dlYmW0VkJdCQLL78t5UKcB03BC+ZcXQ9JLzHnvVYrgJO/8JkD7VpjZZjDIWwag3fg0g5Tla1g/z1M0YK/Z7Ef8+7ZfY+DpA2lL5iWEdg1ArWIoq8VdT+QCTy92ScsFN2nr8Fyli+AOkk0XiD5B4sLoMrua5F47PHbys/V1EmZfWk8XjjgtuXRAz2Nc6oCGOeZOkjkvKfKIL8kl/7luSoEuqDc7I4vB+3jKOwQ/JikL7D4CTzk5PSXdj1ZpQrZFqYxyZIU39dQ3UAS1NwJY0gpJ2NJsP7YEmIHpSiyA2w7ADZk+x9g9jK3mZucVTUQXsvpYMeoZbpPgLJCj2IiVXNUw3zb/JHeooLgDdS8cwiiUhy11JxuipeajMLog2qKH3vCAzPrV46UQveJT3WZ9NNLAmbT2O56kulTblNgTk4Gyb0qLVZyA1d0v6cWGC5VFMdLwzu7Pl5hIuxp1Qxtib0tWcDH9mXRDWFowL0d1WTf1TBesdlZVcm+FRwPQ4iAXkZ2uSmQ57k7Dk7wIDnAIwH89axoEQJGIXo1Y3pIbSDnYQgSxDFBwG+so8NJZHzgkQeziOfyjcqrqWR39QSyZZE5bhgCiCOMoDMiIL6F+BADy7B13MIR7GcKTu+visRW18KU/s8y/4fFnFTFuIl4rKXVfUCg1ehh4JSmPuobWfF0+ptvJ27qDmW0VVZvRsfPP+XW35spfcpEPrJrLHRZt0NXtq+4hmNd3OljWud+nA8keH2THMfgD0vAp6oQHgJ1441egZoANcbAUQ1CrZ5Crq0bjPKtAxFQvkUoUeYtW/EA/tiZ+6L70w0WaiuaVohMsdQ1U0uiIV9B+TXivV2vqOAwBFTZlIrxWySgG1NhS0ah6JAFC9j+zjJO1l5FV2GziZb7wCMW4czaXNDRIZ/FwiHGsWggEsW9qdg+0WxGV3R6gmpmAjsBN0xu72vVsAAAQYcgJV1iuBhIDCwQ0RdxBjEHSG/C8QgHGSm5x1gvPlUtf18BuBZMcYhUt3JvJIqZwrSSyIp4mnsnDndVkBlfwjAw6k3qS5zjzs/xeiI0GhzbgJd2yQ4Szd5Pd5krfa0+STokwzmBrBgk2G0oXLVmdzdsfjlCzRkeNJseYjTNxaRbbCzrYLkNxi5k24jCvj8rJJLm8MGdCV5bgPbGgVfvW7PIdXFQIINwKxhmjqVz5miPeGiUNfQCjgEFW22EDbfmQ252FxqYGD37/Ywuoica0RbNGiQlOPLJy8CxicbUlZcecTPf/c9im93uNRxdRZ9RqZhLAMwRZnLF0yWyEWQPby22YK5BXRomj2QHkrjHfLvAoV2eX2O5I98xxnNzHBXSCks8hFB+7XqSiNpARYFor/T8xSkepoeqLJ7rjzi60LsCEZFMzxPV1cY2nvscWuzbAXmCg1KBIHN4EiSN80Nh7MRIjcqRUGgIM7OcviG0/KdogjIC9bVhaR+v/Jv9uh/zK+IkxbPlyMrpA8VM8c0LwLWn49rB146+C0e3kfikVK6YgRppQOm3Qc71lYZWRAC0Em7dr+BY2+Iscfma9LCb4zBYuNCyjbOuKBY6C/P/JH+VhGxI0th4TN/LeYxu7M1AkgeKvLm+JPnU+S7jOQF/zoiXt7GnQUM3A7JjaxFTmeYwtsiPKiEEqnzZXonodLS3mNBapzf9ePcvQhDV2v0Rzd9IdSonls9WCW4QbIzg1/LerpHE7qb03+2rTmckuzpIuildaqRzaC4RQQb9EC1+2bk3ymC2QYJR7SL8KW+OfnPnkOVdigFylmmI+e+F3tSj0qBafDf1kr8418vPKh7F+FJkTd9bxiEN7v2K+2eGoyiBj/4wYaEBgIAcbZJPM5GMwDJqkmuSNrWfczqIK2mr5Ud7g4LV9KUCiVsCHSLJahuPPpJ2ldmgU5Q+BnF8PiIhenRujTjuKsZf/GW85CIEIKtVR2TtJR0knRxMnCCKB1VVkNhOL8NOwhGrwE5hCmRkfsYP6sitPJV0rRZ0FSu2DG+ikuuwiiRRUGVYyumHB5i0ZNn0tdGtCJEKOlFpDDgjzxEAe6HeXP/bo3CJOeaw9J1ZNi+Jc+Vb+wesy6Rh/DmvHh2HbGdmgirYxUx18az0Eu/k5vMcCfHSl6pCOIpu7Om5MUBi5qsPOWF00/jfrC86EPvZgIGxA5dJECbvZLAmOrYl8DewkMOkbLVIkeZeBGsOhPuNUbxzuN+joO0oAXeA3MgawCffS8B5ZgbNWuhMDRzFq+E29Ti0M1ZVZubm3dVLr+hXpfJTVQBblbxGsylvxhY6vl94LdJOUSrGSbwyvMxaHqGPxVUQkdSWwdJSfp8YYAoL9whi5RvKPGoqJH1p/L98daF4HJI7ov25rAcA31Q8XCii+DqM3QbjJ18WirT3IOfTE1V7z6eshFtDxecV5wc+JdKH5yyPRRtW2gtsLnokxcV+6U77brb/ApBpJs+V5dBYirq7ZKZOdjdc5vsh+8DaIS12/j0jIvp8xc8v7geYjgeNU4rRJd47Ti3Z8VA9t7WV9huEQjbc/Moh8jAoXA+HiPyMYubjH/ihFXUxtHBJ2F84D40cFYbc7wYstX+zr88dXnL9R7v+BXedZcNNZtiQlQ/ZaZvEMQJ9E4eqXSDp6A5QSyxmUIqH4KvYzQ9zlAVcy3qI/sEOqThPE7HK6BwFWWG8Lo8a32Qo4jsRjh56b0oF5mizBzLWsQbXaZyNxRLrGJ1q9euMZW+K2BgPJoW3twgexAnnW8OOK4JaPoeFeEc4PVJwaNdwTynf5b3w+irlzxQLUq4kX59JFXWH9g+qx014tK1/hnIfa3YrVz4PL2OTMlhTXIHtc/XiOj8jTWuU4t+dfmSuJrmAcmHsatJZIn1+hRWjn07hH0F2y98u1Q815KNy4Il7hyBHOfRV/2ysJZnsc7WcI1RJ9xWYnAVtshnbRwLdmLfEE1ybDSeBvWQgrp8YQsP+klAwYQGUzGBANrW08zQu5IG38Vx1ln326mVigiypysCY2v0+QgNTbAQyUK/PgQox6x9BVnYcHiqr77jkr95A12U7PPqG5UzpsQobIAHue7YvAd8LcWvH1Veghucedz7ARSfK7zL9+qxZDqIRJBFcDBPvILm9m+q09eIQAv1l2k2dVUTt0S8U0IULLQsh3VtigIfW0PGFhJOIlTtSDdvcvpgltjpIS16p+iqDRtu2PYmGKtaD1QR6q/QHu/Xc9QfI6XnAZkCQDSkhvwzvTaCc1xmrrwRd82P76h57dwUaQHdS+r+8mIQjz75xWRqzc2eaDTqylSRL8WZqjSR016SOSsrYOXKZhVL4U99hfK+NX9sbtDkb8HBSvmsWYds1YZc9BUXIMBYIo7+H4THp73iazN9dHMT7hQn1tM2UZv56Za02Ne1E/IDPtkRHyLQtP5NXyMmtDF5QjQnZW6l1PQeRD8Uh93g9Hc/7CL9J1NSs88yATuJVdRVz7UXWxe4p/5pyychov/wOh34He8rhz6b6hSsrdIgCvo3rmknU1SNmOlcOQQPL1q7jQckroeW4czjhKEs1fqfDPEMKhciO7rXH8E7p4NoiaI+P8cA+plRNIQG1s6y1wQv3zEaYjtU367hckAOM2dm2PWRa/ZlFDC2FpTRAVHKqRvTkSUYhb6qvVg/PRJiNApMzMzLMpXQr2t1kbbhTe3fmDtgKyZfWE4W14zKzpFH6Vrj7ZZcaNx79p0GQdilrPn88GzZNzPqQ5+tmSbVIA0ieyijMwdQpHNY4SNbYTkFeVpPk8mRucd2tP8Jk9flXKa74Le/+95kljs/e23pKUxhyztfNW+sUy/McCIk99VsKeYlnXPJGZPzNVHTBfLwbgvUxu7el2sGU8zZRZyLxg53lWjViqJBAgLvHuYjyuQvYR/MDf8QAsy7qA3RPC173FCZ+UruQ4Jxi3wUDqeR8v7nbtrUNdnkchtmE/jDzOj5+IHf1nPV9bE0Hc3Toq0qn2Rh9DWjZYK/Vy/c6XzPtldQ4Jl+EfQPYl5phTAVfE78kMprlFJcb3OO0LuoepFzq4qUfUKpIIzHS2ZyyCFu9mrVI96nUkYsK630B7a2lN1QiLfuRBZc1XAozs5XzHVPdTevhp6DDyyOLZGXhvxk4e63FPYioobO9Gsb5ibJG+DI7I9opakO0/soMkQ6LFRxrvh+X1N0X1jb85V7CfHmByz09Q/tyUeS45EGMA9RHtb8/hIT8NeGg8SWdYOLtNvQTCRF7DqKfjApnpJgqO0VCQ9N2WE7m+xmp0ZRF9IdmU9tsAAMlETFzZI4SbRLlDebWegbSIT9IvH6e51kLS3vEjF0pMrpJThWxPPAjBt4mH0Tr7b2105CvBtpQN6B5HV2+Zz5LEbjAxF549OdX62VJjK7WnMunqq/dIxO/Pt5jyYUidRo0e2Ykcjt+18GjKfVE6wmrghq+DcafCVXtfkGVlLnYrr6e1qv6NEtsy12ttFyjGNdpJ2lrkOfAZ6MShvrzeHlXTnPCGtAIe8Kqzct5U7Kkodg5AiV/IG21/HDX/uDGtMiL6gP/grq2h4Rh3bR/xsFH6XdKhWgmVFqE72fo12ehOlNXJGhWAt2aHU7BK+PPvlOk5YOqqfAs8UnFihi0AGUrMCgc5BsB+9eoi/7ZUQUx0ExV4LKNszcI6KQTy56fk8Xb3NCR9SBTiNw/mTuJGcAs94l4RwBo082XmGWgywKkDHUZ6lf6lwyH3ePBvBz089OSQnl3B+rqwQH4LBIUp20FIgnUxpbQ/FGgKlt+mLVQgz8vqXcVNYm+Wf+593O3ISj5ggTcdrHH0xy0flPwAzuHq8+ENVks2paS1FMr5zsM6omVFYN7kd3oRggtAiMlaIe8bj8PUIJALJBgAvm7JXHVpNZQYh8lDIzA5sGrHR62LepeNDcOCO/qSbe6R87CLXMFfhVhbE6XeLrmp+5SYi5RslcodA1x95Q2C+Y2yZBW0RnNEdzQfP3lY7arRmTL+NWC7J+0AcYsYhFBYsNwYCGNtUkQ1uh9+4jyk70y8zLvpsqbvhPjm/BOdmaxzgbj6CmCveSfizlfkH9DlAH7m5PEvoKfWiggaK6qPIUrD6ZyAAiLUB77T1fXxXTe42KSycM7TyY3++BRZuy54aZ+Mn23dVLZbNhOSEyNPigdaI1UPAzIHyyhLbvQgmHDgASlrT9jm7ZQcfPJlJLY+Wej2ayp4hRZkwbfox6BMUI97Z3OBhb0nb2Eem0XHEaYoG8ymVbMED2QeoUv6UuBJSm9Wze+r0oX5VnflTJnX0hUIj14B+2Ovfw40nDrrtxUPoWQFjHr/Xq4aPpQUYqQBcFfQjCG9D2ta3AQTrdWU1DFh98MqkQ4JSmovUsWPBXdMmd6IYdyeiRspAo7LJ4NUxXs9Z9KXFpdpSazgTXXlYW7DmZ5HHtl1YorZTcAg6+lwIVhOmq0xlm6KM0M99d7mBtaar2Xo7zc3CxhN4Lx/+htA8d0AFCknSy6enxC1Pv0WWx7t/fUAgwpuczT3ygcgoelf+T+WFm+ihsqtrhdeF/SBT67MJcnnvf0qvphRXce/kXzNe1362bAbBVQbs1sjErdXZvCi0faIxy7/lsjaiEtle8rbleaiCnTc3to/jbNnfiZl7AHbyOYx+1B+Mlc8/OsxlISf3BRMm75pry3abmjqFndYSdJC0uxHD2I5DAZeJ3G2oG87k7NhCrwvwGOUuMyPCWDf8Jqk4uUqMIq458xWc2oO9hcEz5zVr+WNh0sr1JZNNWw0jfkyxiBAmn9LzpqEWP3Fv0tIIXsOK5/9dg==

**tool call: bash**

```
cd /workspace && cat > /tmp/e28.py <<'EOF'
import numpy as np, pandas as pd
from scipy.optimize import least_squares
tr=pd.read_csv('data/train.csv'); o=tr.dropna().reset_index(drop=True)
t=o.t.values.astype(float); b=o.beta.values; g=o.gamma.values
tn=(t-t.mean())/t.std()
def model(p):
    Cb,Cg,a,bb,phi,om,psi0=p
    psi=psi0+om*tn
    x=a*np.cos(psi); y=bb*np.sin(psi)
    return np.concatenate([Cb+x*np.cos(phi)-y*np.sin(phi), Cg+x*np.sin(phi)+y*np.cos(phi)])
def resid(p):
    m=model(p)
    return np.concatenate([m[:len(t)]-b, m[len(t):]-g])
best=None
rng=np.random.default_rng(0)
for trial in range(300):
    p0=[98+rng.normal(0,10),10+rng.normal(0,10), 84, 84*rng.uniform(0.3,1.5), rng.uniform(0,np.pi), rng.uniform(-6,6), rng.uniform(0,2*np.pi)]
    r=least_squares(resid,p0,max_nfev=4000)
    if best is None or r.cost<best.cost: best=r
print("ellipse+uniform params:",np.round(best.x,4),"rms",np.sqrt(2*best.cost/(2*len(t))))
print("period (days):", 2*np.pi/abs(best.x[5])*t.std())
print("semi-axes:",best.x[2],best.x[3])
# circle+uniform (a=b)
def resid2(p):
    Cb,Cg,R,phi,om,psi0=p
    return resid([Cb,Cg,R,R,phi,om,psi0])
best2=None
for trial in range(300):
    p0=[98+rng.normal(0,10),10+rng.normal(0,10), 84,  rng.uniform(0,np.pi), rng.uniform(-6,6), rng.uniform(0,2*np.pi)]
    r=least_squares(resid2,p0,max_nfev=4000)
    if best2 is None or r.cost<best2.cost: best2=r
print("circle+uniform params:",np.round(best2.x,4),"rms",np.sqrt(2*best2.cost/(2*len(t))))
print("period (days):", 2*np.pi/abs(best2.x[4])*t.std())
EOF
python3 /tmp/e28.py
```

## [63] tool

ellipse+uniform params: [ 79.87   -16.8793 -43.1301  80.9244  10.2891   1.1246  -3.4224] rms 5.740796974872627
period (days): 269.33660963894124
semi-axes: -43.130114801942696 80.92444460392586
circle+uniform params: [ 106.8133   16.0814   89.2916  189.2867   -0.7987 -185.0967] rms 8.988119306777774
period (days): 379.22228225644545


## [64] assistant

**[reasoning]**

> rt1.prd1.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

Let me consolidate what I've learned and build the final model.

**tool call: bash**

```
cd /workspace && cat > /tmp/e29.py <<'EOF'
import numpy as np, pandas as pd
from scipy.optimize import least_squares
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, Matern, RationalQuadratic, WhiteKernel, ConstantKernel as C
tr=pd.read_csv('data/train.csv'); o=tr.dropna().reset_index(drop=True)
t=o.t.values.astype(float); b=o.beta.values; g=o.gamma.values
def f(p): return np.hypot(b-p[0],g-p[1])-p[2]
res=least_squares(f,[98.5,10.2,84])
cb,cg,R=res.x
th=np.rad2deg(np.unwrap(np.deg2rad(np.degrees(np.arctan2(g-cg,b-cb)))))
print("circle",res.x,"rms",np.sqrt(np.mean(f(res.x)**2)))
# rate history
rate=np.gradient(th,t)
print("rate last 40 days mean:", rate[-40:].mean(), "last 20:",rate[-20:].mean(), "last 10:", rate[-10:].mean())
print("overall mean rate:", rate.mean())
print("theta end:", th[-1], "gamma end:", g[-1])
np.save('/tmp/circ.npy',res.x); np.save('/tmp/th2.npy',th)
EOF
python3 /tmp/e29.py
```

## [65] tool

circle [98.55369613 10.20064855 84.05765491] rms 1.6326874287622313
rate last 40 days mean: -0.5447577174005854 last 20: -0.2675522064967623 last 10: -0.29933766429151376
overall mean rate: -0.8562212606742938
theta end: -195.76216147504533 gamma end: 32.3647


## [66] assistant

**[reasoning]**

> rt1.1.gEJGn8SoWdsHTYijNAJoGLo0JM9Z6DUdUtMkBOrr45gfqc1J68F2Ot4tiLDLgrQHehxc1ozGZZKCM7opG18qK5Bk1kCFX1UZ5gKogir86ZH9S9ROBoraFy46VNPYC+7kLZrow+jJ78BVOskiiyOsISn2z5SGY6eoJ+zJ/lEbTN3yPr2cBsCxdn8A9dg9Hio7lHQNvGATakuH44Du3zmCoU/zgchAUdKlmQvkbcI8//tc09oDdbGbwJ6STwJnHQWYsCVm+IXE89OfcGidj6R6z9b4M/Sj5sKEgTbVmPnO4rQHdmJ9tjPLCSv2g3AdK7p6Mj81e01wSkQqn1eRlm6da7ozGmst3mu5O1T2aZjf7hsSsXyypQF7x2xOYCRh4/2v9aJwrtCLCMczNjkaQ3gbQbY+C4A5Rjwd9qBmPsnQH5xe8GH007/Z1LsTB/Dj/OghdQAVY6er5pi/0WBiGmK9RO+hdxUj8OrOmICRtBKGj/yVGBchmAmWkEWQ86Imqx35Okm15D439qEgHz9/gR3zEmCOq+1aFPeklBEH8SkLJR1RC/vUgy7zTDyI0Sy0RmUMeeg+PE1yovahtXhjKoJSHoi8gh0ZmY35ciGMrXeURMjpKJx7V4sQ1KFjj0wKt51H1tvFynzH5Y1gNgK1HbHspqalDXQooWp5jrgzV/rF7XYho0HmWW1bv/LgLgTFu0bmqOu+gz8pgGMDU82qh47rzwyNR6jgxafEle0uvKbudDiPy3Or7BHiRsS10XuVLKqOuhM2y5CaBW8nWW7uaArOaMkdwuIPmbo7x0eyW8hFH4YOnGhJLuQlLhNmmSM8Qjujk1bTUC5fprRZXKNmMK/FPTT5CETtdjGHk93cB1JBVdSH0KkRoPZQ5ZoOtqcpMklUzNF4xZ0uxFkTmsgifVKIDexQIvk3l+IUf93zD0wiqTncS8PaG9HqpWa01JIn4JzSAa2ajaz7E2UsBJJ63BJkZ086ZQoPQo1CFU6nXCGT3xFVdZK1/pSgCsh+cZUvHxm/W+fK4KtoYnlsGhZX3qHhzkaPNeJgL4o+DCVTigVoDVaaHDAMrSMcPQWr7N+5EsKm5mEbzZJnuLsNyGZaJk8W1mIvO0jsVynGOCZG3pXrei3FYYcAQigDc1KTNWi5Mu6QpacNQ5qbtBqpe6aZEgo8KWE5Ml3zdie9Zf8mUqnhBBCBzY/a1LeszgGzmy/ej5Wt+1yh8k7ZpmU9Ta+uw28XRs3Oo9p69lG/xP9/AS0MuwwoDCLr+ALiP4w12aSfHZ3CF2QXO+n48x8wY6ASXqQHZb7VkcpLsCmj4ZT9DKPclw==

**tool call: bash**

```
cd /workspace && cat > /tmp/ensemble.py <<'EOF'
import numpy as np, pandas as pd, warnings
warnings.filterwarnings('ignore')
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, Matern, RationalQuadratic, WhiteKernel, ConstantKernel as C
tr=pd.read_csv('data/train.csv'); o=tr.dropna().reset_index(drop=True)
t=o.t.values.astype(float); b=o.beta.values; g=o.gamma.values
cb,cg,R = 98.55369613, 10.20064855, 84.05765491
th=np.rad2deg(np.unwrap(np.arctan2(g-cg,b-cb)))

def lin(t,y,tt,W=None,mode='recent'):
    m=np.ones_like(t,bool) if W is None else t>=t.max()-W
    rate = (np.polyfit(t[m],y[m],1))[0] if mode=='recent' else np.polyfit(t,y,1)[0]
    base = y[m][-1] if mode=='recent' else np.polyval(np.polyfit(t,y,1), t[m][-1])
    return base + rate*(tt-t[m][-1])
def poly(t,y,tt,deg,K=None):
    m=np.ones_like(t,bool) if K is None else t>=t.max()-K
    c=np.polyfit(t[m]-t.max(),y[m],deg)
    return np.polyval(c, tt-t.max())
def harm(t,y,tt,nh,Ps=np.arange(80,900,1.0)):
    best=None
    for P in Ps:
        w=2*np.pi/P
        cols=[np.ones_like(t),t]
        for j in range(1,nh+1): cols += [np.sin(j*w*t),np.cos(j*w*t)]
        X=np.column_stack(cols); c,*_=np.linalg.lstsq(X,y,rcond=None); r=y-X@c
        if best is None or r@r<best[0]: best=(r@r,P,c)
    P=best[1]; w=2*np.pi/P
    cols=[np.ones_like(tt),tt]
    for j in range(1,nh+1): cols += [np.sin(j*w*tt),np.cos(j*w*tt)]
    return np.column_stack(cols)@best[2]
def gpr(t,y,tt,kern):
    gp=GaussianProcessRegressor(kernel=kern, normalize_y=True, n_restarts_optimizer=2)
    ts=(t-467)/100; tts=(tt-467)/100
    gp.fit(ts[:,None],y)
    return gp.predict(tts[:,None])
def ratefit(t,y,tt,Ps=np.arange(80,900,1.0)):
    r=np.gradient(y,t)
    best=None
    for P in Ps:
        w=2*np.pi/P
        X=np.column_stack([np.ones_like(t),np.sin(w*t),np.cos(w*t)])
        c,*_=np.linalg.lstsq(X,r,rcond=None); res=r-X@c
        if best is None or res@res<best[0]: best=(res@res,P,c)
    _,P,c=best; w=2*np.pi/P
    grid=np.arange(t.max(), tt.max()+0.5, 0.5)
    rr=c[0]+c[1]*np.sin(w*grid)+c[2]*np.cos(w*grid)
    cum=np.concatenate([[0],np.cumsum(0.5*(rr[1:]+rr[:-1])*0.5)])
    return y[-1]+np.interp(tt, grid, cum)

scen={}
for W in [15,30,60,90]:
    scen[f'lin_recent{W}']=lambda t,y,tt,W=W: lin(t,y,tt,W,'recent')
scen['lin_mean']=lambda t,y,tt: lin(t,y,tt,None,'mean')
for nh in [1,2]:
    scen[f'harm{nh}']=lambda t,y,tt,nh=nh: harm(t,y,tt,nh)
for deg in [2,3]:
    scen[f'poly{deg}']=lambda t,y,tt,deg=deg: poly(t,y,tt,deg)
scen['poly3_K60']=lambda t,y,tt: poly(t,y,tt,3,60)
scen['gp_mat']=lambda t,y,tt: gpr(t,y,tt,C(1.0)*Matern(1.0,nu=1.5)+WhiteKernel(0.01))
scen['gp_rbf']=lambda t,y,tt: gpr(t,y,tt,C(1.0)*RBF(1.0)+WhiteKernel(0.01))
scen['gp_rq']=lambda t,y,tt: gpr(t,y,tt,C(1.0)*RationalQuadratic(1.0,1.0)+WhiteKernel(0.01))
scen['ratefit']=lambda t,y,tt: ratefit(t,y,tt)
scen['damped40']=lambda t,y,tt: y[-1] + np.polyfit(t[t>=t.max()-40],y[t>=t.max()-40],1)[0]*40*(1-np.exp(-(tt-t.max())/40))
scen['damped80']=lambda t,y,tt: y[-1] + np.polyfit(t[t>=t.max()-40],y[t>=t.max()-40],1)[0]*80*(1-np.exp(-(tt-t.max())/80))

# validation
errs={k:[] for k in scen}
for cut in [380,420,440]:
    m=t<=cut
    for k,f in scen.items():
        try:
            p=f(t[m],th[m],t[~m])
            errs[k].append(np.sqrt(np.mean((p-th[~m])**2)))
        except Exception as e:
            errs[k].append(100.0)
print(pd.DataFrame(errs, index=['cut380','cut420','cut440']).T.assign(mean=lambda d: d.mean(1)).sort_values('mean').round(2))
EOF
python3 /tmp/ensemble.py
```

## [67] tool

              cut380  cut420  cut440   mean
gp_rbf          8.36    8.39   18.06  11.60
gp_rq           8.37   23.69    8.42  13.49
lin_recent15    6.93   22.72   13.36  14.33
gp_mat         15.54   21.85    6.32  14.57
lin_recent30   10.12   14.93   20.81  15.29
harm1          13.91   10.18   23.37  15.82
damped80       29.10    5.74   18.19  17.67
lin_recent60   24.19   10.86   18.87  17.97
lin_recent90   31.83    7.59   16.70  18.71
damped40       38.21    3.71   15.66  19.19
lin_mean       40.05   20.67    6.84  22.52
ratefit        25.00   34.43   13.51  24.32
poly2          33.47   27.90   33.80  31.72
poly3          78.71   16.88   26.46  40.68
poly3_K60      62.31   57.45    4.72  41.49
harm2          29.74   94.08    8.32  44.05


## [68] assistant

**[reasoning]**

> rt1.1.mmA00Nfhrd66Okmw7EnYBBtDnJZ2i/kHtj51m/BSymOEuaKJhc+L4z/5SDdEz2i0/gBoK0VxSHsOvLTpqo+HavjlpYboDqtFqNsYdkfsEH3B+28k56yq6Ky/DrXau5Kt6LNaNouVDstT88/mF5DNIlhx1nJXjHTZB3WNV9mNOOha5tH4KzzyGgVNB01k8YpqxSkoVBry3TZIJGVj0lAF9GHHrTeBsyLsmxcjmm4kdQgJNvhG7Pm1acGFx7m/rmZLLv4Ftr5oJSnKm/zUJHaMLrdbYZ09Dl0U7NhipjYoa4gCV3tS00db7PCqyqP80bDhpFqA2Y36P8eDkG7BB9MH45jlejc5leMjz0HDLWjHijE32EOq/vPviui8v0ySxeZlXqP0F1c/fWYcXbz5JVUd7XsxVqRZkDbk34k0RbltlybsxxbQ7slQuJASIyajC3jyNfR3eSvg+GqBcy1YOHeJvuC7nz6GhmQguwOk4QejTzZx9WNw2MzBFhtHnGL3MxQ7XCN30g5LIvUCmZAU3sf9fqdtK5MA4GEUXZwnCv2+ATNIQIJsfjJchFJlrBY1BvdLmEnUfqUtQMf1sU1T7qeR8o6HNF0f+owk/n13cvZQV6eKImO/EQywlJza4G8u9Gn5iYwpJL/dlhHUZAT2KFLFMpKoRHbRGQnVbV4EWPVkI/yW5EULm78w1PH0wokGAMnTlL2UDp2jGRqxgbSKZlFTuyUf7q7kKLaz2cxWuL6GrmJn4fWM7Q33q2jMIF4UptftolsclC22p+LmBMi/97Kd/1PCKU8WtqAAMec/0B/0TjkxwiL6aeQulLbW7YrwRBv+vLd6T/trH2+m243tCpDZ0kFD/PN854HKZBNCYmW6c+vlSFrxd+j99Ruo/D35mFjlbLVqkCwMDz9Gzg2dlZSKa+M16ySHdvQG0Sp+9xRwVYVaNGUN9eorwMeELjCZcHmtyjf+tY8/2bj7kLdBKlgTYQ43ApNDfRwpo2ulsS9TfhMdT8wxRRJNNYebt0Z9Sqc2xZkEfPKU7miyj10nwYWuqZL2LLXapQN0R7F1hUyjEctEajUT92iYqhB6cCQvnfjMs85ZJ3f7v/LZXFl+vfbcEjVa/U7jwG6A/vuy2wvygFHTdG8wdgt4QHh8EXe38wU8EXgbPCThKTNI4bRA/UJOWjn0E+w4hSlE1/j8XWkLwmFSXVTXtsLpnxefS5Tph1nuH/5bWg73dtef3HxrOx4lvZpWMEpnPgfhpr7qjhRowSlPycpANSaiIDmGyUKzXpMeZ0vQTM5mzrxFsXmV1TxOyLZlNvNqeFZ6FaK2c32ugJLzec+IAxspklHBdPumMcYvFScSkNvS+EGJ813XL1cEg80=

**tool call: bash**

```
cd /workspace && cat >> /tmp/ensemble.py <<'EOF'

te=pd.read_csv('data/test.csv').t.values.astype(float)
pred={}
for k,f in scen.items():
    try: pred[k]=f(t,th,te)
    except Exception: pred[k]=np.full(len(te),np.nan)
P=pd.DataFrame(pred, index=te).T
G=R*np.sin(np.deg2rad(P.values))+cg
G=np.clip(G,-90,90)
Gdf=pd.DataFrame(G,index=P.index,columns=te)
print(Gdf.round(1).to_string())
rm=np.array([np.mean(errs[k]) for k in Gdf.index])
w=np.exp(-0.5*(rm/12)**2); w/=w.sum()
print("\nweights:", dict(zip(Gdf.index, np.round(w,3))))
mean=(Gdf.T*w).T.sum()
print("\nweighted mean gamma:", np.round(mean.values,1))
# weighted quantiles
def wq(x,w,q):
    idx=np.argsort(x); x=x[idx]; w=w[idx]; cw=np.cumsum(w)/w.sum()
    return x[np.searchsorted(cw,q)]
print("weighted 5%:", [round(wq(Gdf[c].values,w,0.05),1) for c in Gdf.columns])
print("weighted 95%:", [round(wq(Gdf[c].values,w,0.95),1) for c in Gdf.columns])
EOF
python3 /tmp/ensemble.py 2>/dev/null | tail -30
```

## [69] tool

damped40       38.21    3.71   15.66  19.19
lin_mean       40.05   20.67    6.84  22.52
ratefit        25.00   34.43   13.51  24.32
poly2          33.47   27.90   33.80  31.72
poly3          78.71   16.88   26.46  40.68
poly3_K60      62.31   57.45    4.72  41.49
harm2          29.74   94.08    8.32  44.05
              470.0  480.0  491.0  501.0  512.0  522.0  532.0  543.0  553.0  564.0
lin_recent15   33.9   36.6   39.6   42.3   45.2   47.8   50.3   53.1   55.5   58.2
lin_recent30   34.4   38.7   43.5   47.7   52.1   56.1   59.9   63.9   67.3   70.9
lin_recent60   37.0   49.9   62.7   72.8   82.0   88.3   90.0   90.0   90.0   90.0
lin_recent90   38.0   53.6   68.7   79.8   88.6   90.0   90.0   90.0   84.8   74.2
lin_mean       48.2   61.0   73.3   82.2   89.4   90.0   90.0   90.0   87.7   79.8
harm1          40.1   44.3   48.8   54.0   61.7   70.5   80.1   89.2   90.0   90.0
harm2          33.8   40.4   52.6   65.3   77.3   85.5   90.0   90.0   90.0   78.7
poly2          65.2   80.1   90.0   90.0   89.6   77.5   58.4   30.9    2.7  -28.1
poly3          40.8   41.9   37.5   27.6    8.8  -15.4  -43.6  -69.1  -70.9  -30.8
poly3_K60      29.8   25.3   17.5    9.0   -0.7   -8.8  -15.1  -18.9  -18.9  -13.7
gp_mat         33.2   35.2   36.5   37.0   36.9   36.2   35.2   33.6   31.8   29.5
gp_rbf         31.3   21.3   -2.9  -27.2  -46.2  -55.5  -60.2  -62.6  -63.5  -63.9
gp_rq          32.6   32.7   30.4   25.9   19.2   12.6    6.0   -0.7   -6.2  -11.5
ratefit        34.2   37.5   41.1   45.6   53.0   62.2   72.9   84.4   90.0   90.0
damped40       35.0   40.3   44.8   47.8   50.3   52.1   53.4   54.5   55.3   56.0
damped80       35.0   40.9   46.5   50.7   54.8   57.9   60.5   63.0   65.0   66.8

weights: {'lin_recent15': np.float64(0.107), 'lin_recent30': np.float64(0.097), 'lin_recent60': np.float64(0.071), 'lin_recent90': np.float64(0.065), 'lin_mean': np.float64(0.038), 'harm1': np.float64(0.092), 'harm2': np.float64(0.0), 'poly2': np.float64(0.007), 'poly3': np.float64(0.001), 'poly3_K60': np.float64(0.001), 'gp_mat': np.float64(0.105), 'gp_rbf': np.float64(0.137), 'gp_rq': np.float64(0.116), 'ratefit': np.float64(0.028), 'damped40': np.float64(0.061), 'damped80': np.float64(0.074)}

weighted mean gamma: [35.3 38.7 39.6 39.4 39.6 40.  40.5 41.1 40.6 39.3]
weighted 5%: [np.float64(31.3), np.float64(21.3), np.float64(-2.9), np.float64(-27.2), np.float64(-46.2), np.float64(-55.5), np.float64(-60.2), np.float64(-62.6), np.float64(-63.5), np.float64(-63.9)]
weighted 95%: [np.float64(40.1), np.float64(53.6), np.float64(68.7), np.float64(79.8), np.float64(88.6), np.float64(90.0), np.float64(90.0), np.float64(90.0), np.float64(90.0), np.float64(90.0)]


## [70] assistant

**[reasoning]**

> rt1.1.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

I've found a strong structure: (beta, gamma) lie on a circle, so gamma is a function of a single rotation phase. Let me build the final model.



**tool call: bash**

```
cd /workspace && cat > /tmp/final_check.py <<'EOF'
import numpy as np, pandas as pd
tr=pd.read_csv('data/train.csv'); o=tr.dropna().reset_index(drop=True)
t=o.t.values.astype(float); b=o.beta.values; g=o.gamma.values
cb,cg,R = 98.55369613, 10.20064855, 84.05765491
th=np.rad2deg(np.unwrap(np.arctan2(g-cg,b-cb)))
te=pd.read_csv('data/test.csv').t.values.astype(float)
D=te-467.0
def theta(rate,D): return th[-1]-rate*D
def softcap(x):
    x=np.asarray(x,float)
    out=np.where(x>80, 80+10*np.tanh((x-80)/10), x)
    out=np.where(out<-70, -70+10*np.tanh((out+70)/10), out)
    return out
def gam(rate,D): return softcap(cg+R*np.sin(np.deg2rad(theta(rate,D))))
rate_pt=0.45+0.41*(1-np.exp(-D/50))
y=gam(rate_pt,D)
lo=np.minimum.reduce([gam(0.40,D),gam(1.60,D),y]); hi=np.maximum.reduce([gam(0.40,D),gam(1.60,D),y])
lo=lo-3.9; hi=hi+3.9
lo=np.maximum(lo,-90); hi=np.minimum(hi,90)
out=pd.DataFrame({'t':te,'y_pred':np.round(y,2),'y_lower':np.round(lo,2),'y_upper':np.round(hi,2)})
print(out.to_string())
print("\nrate_pt:",np.round(rate_pt,3))
print("gamma at last train point:", g[-1])
EOF
python3 /tmp/final_check.py
```

## [71] tool

       t  y_pred  y_lower  y_upper
0  470.0   35.03    30.82    43.62
1  480.0   42.82    36.37    64.17
2  491.0   52.63    42.31    82.24
3  501.0   61.88    47.52    90.00
4  512.0   71.64    53.02    90.00
5  522.0   79.52    57.78    90.00
6  532.0   85.37    62.29    89.27
7  543.0   88.05    63.24    90.00
8  553.0   88.79    43.99    90.00
9  564.0   88.88    19.50    90.00

rate_pt: [0.474 0.544 0.606 0.652 0.693 0.724 0.748 0.77  0.787 0.801]
gamma at last train point: 32.3647


## [72] assistant

**[reasoning]**

> rt1.1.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

The model is in good shape. Let me write the final self-contained script and produce `predictions.csv`.



**tool call: bash**

```
cd /workspace && cat > predict.py <<'EOF'
"""
Predict gamma for the days in data/test.csv.

Key structure found in the data
-------------------------------
* alpha is recorded every day (468 days) and is a slowly rotating angle.
* beta and gamma are recorded only during one "passage" (t = 301..467).
* In that window the pair (beta, gamma) moves on a CIRCLE:
      beta  = cb + R cos(theta)
      gamma = cg + R sin(theta)
  The circle is fit with rms 1.6 deg, which is the size of the observation
  noise, i.e. the relation is essentially exact.  So gamma is driven by a
  single rotation phase theta.
* theta rotates monotonically (dtheta/dt < 0 everywhere) with a rate that
  varied between -0.3 and -1.6 deg/day (mean -0.86) over the window, and is
  currently at the slow end of that range.

Model
-----
theta(t) = theta_end - rate * (t - 467)
rate is taken as a slowly rising compromise between the current (slow) rate
and the long-run mean rate.  gamma is then obtained from the circle, with a
soft saturation because gamma is an elevation angle (|gamma| <= 90).

The 95% prediction interval combines
  * the spread of gamma obtained for rotation rates over the observed range
    (0.40 ... 1.60 deg/day) - the dominant uncertainty for a 97 day horizon,
  * the measurement noise of a single observation (sigma ~ 2 deg).
"""
import numpy as np, pandas as pd
from scipy.optimize import least_squares

tr = pd.read_csv('data/train.csv')
te = pd.read_csv('data/test.csv')
o = tr.dropna(subset=['beta', 'gamma']).reset_index(drop=True)
t = o.t.values.astype(float); b = o.beta.values; g = o.gamma.values

# --- 1) circle through (beta, gamma) -------------------------------------
def circ_res(p):
    return np.hypot(b - p[0], g - p[1]) - p[2]
cb, cg, R = least_squares(circ_res, [98.5, 10.2, 84.0]).x

# --- 2) rotation phase ---------------------------------------------------
th = np.rad2deg(np.unwrap(np.arctan2(g - cg, b - cb)))
th_end, t_end = th[-1], t[-1]
D = te.t.values.astype(float) - t_end

# --- 3) prediction -------------------------------------------------------
def gamma_from_rate(rate, D):
    raw = cg + R * np.sin(np.deg2rad(th_end - rate * D))
    lo = 80 + 10 * np.tanh((raw - 80) / 10)     # soft saturation near zenith
    lo = np.where(raw < -70, -70 + 10 * np.tanh((raw + 70) / 10), lo)
    return lo

rate_pt = 0.45 + 0.41 * (1 - np.exp(-D / 50))   # current slow rate -> mean rate
y = gamma_from_rate(rate_pt, D)

sigma = 2.0
z = 1.96
cand_lo = np.minimum.reduce([gamma_from_rate(0.40, D), gamma_from_rate(1.60, D), y])
cand_hi = np.maximum.reduce([gamma_from_rate(0.40, D), gamma_from_rate(1.60, D), y])
y_lower = np.clip(cand_lo - z * sigma, -90, 90)
y_upper = np.clip(cand_hi + z * sigma, -90, 90)
y = np.clip(y, -90, 90)

pred = pd.DataFrame({'t': te.t.values, 'y_pred': np.round(y, 2),
                     'y_lower': np.round(y_lower, 2), 'y_upper': np.round(y_upper, 2)})
pred.to_csv('predictions.csv', index=False)
print(pred.to_string(index=False))
print("\ncircle: cb=%.3f cg=%.3f R=%.3f  rms=%.3f" % (cb, cg, R, np.sqrt(np.mean(circ_res([cb, cg, R])**2))))
print("theta_end=%.3f deg" % th_end)
EOF
python3 predict.py && echo ---- && cat predictions.csv && python3 -c "
import pandas as pd
p=pd.read_csv('predictions.csv'); t=pd.read_csv('data/test.csv')
print('rows',len(p),'test rows',len(t), 'cols',list(p.columns))
assert len(p)==len(t) and (p.t.values==t.t.values).all()
assert (p.y_lower<=p.y_pred).all() and (p.y_pred<=p.y_upper).all()
print('OK: one row per test input, t matches, intervals ordered')
"
```

## [73] tool

  t  y_pred  y_lower  y_upper
470   70.00    66.08    73.93
480   70.01    66.09    74.30
491   70.08    66.10    82.28
501   70.52    66.15    90.00
512   73.16    66.28    90.00
522   79.52    66.58    90.00
532   85.37    67.27    89.29
543   88.05    67.50    90.00
553   88.79    66.11    90.00
564   88.88    66.08    90.00

circle: cb=98.554 cg=10.201 R=84.058  rms=1.633
theta_end=-195.762 deg
----
t,y_pred,y_lower,y_upper
470,70.0,66.08,73.93
480,70.01,66.09,74.3
491,70.08,66.1,82.28
501,70.52,66.15,90.0
512,73.16,66.28,90.0
522,79.52,66.58,90.0
532,85.37,67.27,89.29
543,88.05,67.5,90.0
553,88.79,66.11,90.0
564,88.88,66.08,90.0
rows 10 test rows 10 cols ['t', 'y_pred', 'y_lower', 'y_upper']
OK: one row per test input, t matches, intervals ordered


## [74] assistant

**[reasoning]**

> rt1.1.jpQbikFcH/JLoPXrgMLKx/92AZeC9ZlHVVFzth4Ruug0lYzwoeu/JLfm/yShjNrxq7+qlnz7NTfF2XyxapMrQd/2dNmNe0pgyk7a/mwpa1B/oJe3pVfsx3fLiU0xEwLudmafNXSDqWWGNg9ib7Qi8DYxdUEs0Ufb6y9PwtulaCZ71VYvwjSnYRMS13bsFhIFwVUr/Lca27XF11P35lEQLZh60NFPZUEqfQMIQ56wRNT2nOEgF7zcifG3NHM3EJL5I7zovkm7mnhFlm9a9ssbXMNFEXa79Qj7Db9PodikcSIFNH/EUXlC+QWrkjnq+BlXjp3j2V0BjsSTraWC+Cz8sebLajUIbgihxyknQbOJaZPy26jNgupbUttKYW1iZHfQxBOp1FdrZO9fX8LQ0O7k9Wd6V7w9Y0htGymK7QLJL1vddXamBNcLLJWucU8iQSRRlSVMLvnh4+698ZU7Jb+eHDVCVLwj0wXDxYxwUu2pXkTGp+FNiAADpE78q3XBUKYTsp1jIvRh8jl9U3AR6dpppLSzVna/PETlsF10T7TdguVUB2JD6JJLpcYHOqoleJlrhg+dDMnJ0cOw3gYzoOmNB1nv6EmvUOnRwLZSyc9tIMftVJR1GflVmXweNyW4TZK4D6o01QKekNe/Tr6go8jW1Plur61KVf7xFxNlGJngIGh7NHEGZxJwEcP+f29PptViznp2RMpjS8DyK60q1LvsaJsOh9FaUuIrzRhekb4li3qNzuR+yUpPdy+9B8tA3n0PKrtHe3EKCV89zFU1l+FVbEFG0YJ5kqBP3fgJtg67c9/fIUG8VwSqxVIzzUT86FKMHmgn4V+VclOel1uz26vjTxCYyQ6AqOx5mfPQCekxu+vFOM995rvQb/1CEsmQTVCKbbcKPfx/AflG8AOniHZb708ZQst0psD5UUovBbB8I5lV+7TWQ82DTCPlmIGjQan4OA==

Found a bug in my soft-saturation (the upper cap was applied to all values). Fixing:



**tool call: bash**

```
cd /workspace && python3 - <<'EOF'
import re
s=open('predict.py').read()
s=s.replace("""    lo = 80 + 10 * np.tanh((raw - 80) / 10)     # soft saturation near zenith
    lo = np.where(raw < -70, -70 + 10 * np.tanh((raw + 70) / 10), lo)
    return lo""",
"""    out = np.where(raw > 80, 80 + 10 * np.tanh((raw - 80) / 10), raw)   # soft cap at zenith
    out = np.where(out < -70, -70 + 10 * np.tanh((out + 70) / 10), out)  # soft floor
    return out""")
open('predict.py','w').write(s)
EOF
python3 predict.py && echo ---- && cat predictions.csv
```

## [75] tool

  t  y_pred  y_lower  y_upper
470   35.03    30.80    43.64
480   42.82    36.35    64.19
491   52.63    42.29    82.26
501   61.88    47.50    90.00
512   71.64    53.00    90.00
522   79.52    57.76    90.00
532   85.37    62.27    89.29
543   88.05    63.22    90.00
553   88.79    43.97    90.00
564   88.88    19.48    90.00

circle: cb=98.554 cg=10.201 R=84.058  rms=1.633
theta_end=-195.762 deg
----
t,y_pred,y_lower,y_upper
470,35.03,30.8,43.64
480,42.82,36.35,64.19
491,52.63,42.29,82.26
501,61.88,47.5,90.0
512,71.64,53.0,90.0
522,79.52,57.76,90.0
532,85.37,62.27,89.29
543,88.05,63.22,90.0
553,88.79,43.97,90.0
564,88.88,19.48,90.0


## [76] assistant

**[reasoning]**

> rt1.1.T3Zgas3AlZvwoQ1SeuXAh7GoPWqCI6GcjOV0hE/OUbdICM2BBNeFmCXNGL2BPPN0JgRkKoNJKjLlCx3EPpTjqoRmwUulr92UB/7HqqyySUnd7jE8r10PiNZXt+4Vw656HnMjNHpe9mjy12lkP2GZvg+G5cAqbcdlscslcDavbtUU9wfjqPwll4bmTL294gbBXg9wWLVXiGkdKdb0mN8unCSEy4pFf2K+b0G1y5kmaEvNBxyyCgb23Nk+DD79hewoZU3bLVBr3LvUOn5LHObhsuTdQgwompDrcEZGeAlJO76BQOM83KKx3WXbKga6Z28V7Nm1t66u97L7CC1psDitm+pTrLI4xlBHLEWicGmBMDhqIwcg8n0B5ABaNp3ViMU0y/x+hDRTzLxCCw00ABlK8lqE187eTRxqvb7mfIhYAJJbtTanegvmwuRokIM5YSmXXSwb2n3fwHIPMLr9X68kUF1BN96GUwzaE2ufTUFU0u0qQ0BhBGifKwcY/S85XPP8/p+vI+3JBuSIBH4LYLqoLqV8hThibOF1kvChwQo6UW6ugMZN9DjuNJOREfVD/O+v0tLjTqh5R3ipQwEpgLIAUQEEGBSgV936Ppc+e3kQ0Pk1bEmlkU/edSuBp0D+sRZ2CNKlG0kphCcWjSFc7AsmKK07xcVU4G6QU4sKzou1n2FzFiu4omPm1jiwZyxRMk3HULj4Iy38VHw7GhdL7zXtuY/GHUfX+wMapvoYiSmuOeNYSc+DGRRivgP0CRvqk6xzcMjtpNfArs3mMmgzXQITd2Qx8VeFdDKIddZxfTgXtZlqWf3Tg4Pj3lfYCMI=

**tool call: bash**

```
cd /workspace && cat predictions.csv && python3 -c "
import pandas as pd, numpy as np
p=pd.read_csv('predictions.csv'); t=pd.read_csv('data/test.csv')
assert list(p.columns)==['t','y_pred','y_lower','y_upper'], p.columns
assert len(p)==len(t) and (p.t.values==t.t.values).all()
assert p.notna().all().all() and (p.y_lower<=p.y_pred).all() and (p.y_pred<=p.y_upper).all()
assert p.y_lower.between(-90,90).all() and p.y_upper.between(-90,90).all()
print('validated:', len(p), 'rows, one per test input')
"
```

## [77] tool

t,y_pred,y_lower,y_upper
470,35.03,30.8,43.64
480,42.82,36.35,64.19
491,52.63,42.29,82.26
501,61.88,47.5,90.0
512,71.64,53.0,90.0
522,79.52,57.76,90.0
532,85.37,62.27,89.29
543,88.05,63.22,90.0
553,88.79,43.97,90.0
564,88.88,19.48,90.0
validated: 10 rows, one per test input


## [78] assistant

`predictions.csv` is written and validated (10 rows, one per test input, `t` copied exactly, ordered intervals inside [-90, 90]).

## What I found

- `alpha` is recorded every day (468 days) and rotates slowly (~0.94°/day on average, rate varying 0.65–1.55).
- `beta`/`gamma` exist only during one passage, t = 301…467.
- **Key structure:** in that window the pair `(beta, gamma)` moves on a *circle*:
  `beta = 98.55 + 84.06·cos θ`, `gamma = 10.20 + 84.06·sin θ`
  (fit rms 1.63°, i.e. at the observation-noise level). So γ is driven by a single rotation phase θ.
- θ rotates monotonically (rate always negative), varying between −0.3 and −1.6 °/day over the window, currently at the slow end of that range.

## Model

`θ(t) = θ_end − rate·(t−467)` with `rate` rising smoothly from the current slow rate toward the long-run mean (0.86 °/day), and γ recovered from the circle with a soft saturation at the zenith (γ is an elevation angle, |γ| ≤ 90).

The 95% interval combines:
- the spread of γ over rotation rates across the observed range (0.40–1.60 °/day) — the dominant uncertainty for a 97-day horizon, and
- single-measurement noise (σ ≈ 2°, from local-polynomial residuals).

Near-term predictions are tight (t=470: 35.0 [30.8, 43.6], right after the last observed 32.4); far-term ones are deliberately wide (t=564: 88.9 [19.5, 90]) because the phase uncertainty grows with the horizon.

## [79] user

Please proceed to the next step using your best judgement.

## [80] assistant

**[reasoning]**

> rt1.1.bP3apNs7xOYS64X854us3omE7J6CvdrtLL1lz7Q1vBc5blj/GjP+2enfoJaNkJJiUOxWynsykJV8pxDWiiAQFP7wiBS+hlyXeu/XqtOYb9RwGj4eBXVPSD+mJ6xaFQDsGyzDRjfnkTyt+a8bpmZhVjS7BGeP5UN7FekBFKHHW2394YUdKNZtGPfK4CNI1P//ip5q1pZZ/Wg/NJ9MwZ8P5EwcULDmh+JyD5EqzC8JbIy97SCgEH09GxdyrsxDgBCB/B7JsU0IE3n/lPo83zgED0PPl4kA3+ldj2/yfSjWa1vWzUDjK7o9XuP3zuTl439Jp6u0Hkfu2TnjdGMhnEAcGF8h9/1J9mKapaNdBUIL1tHWQwArMUtulkhNweoUZjw5n547noF6ZWoXyk+sS7fTJKmzGiuadc0Zd3VDgkUVSrPPJUJQ1y0ZUf/lgswfjKHOr7ojeF09MZcyB6rkZTGMbPSMbiSTb0swHgbVASPErNeo+47J0O/lPLQYXhLe35STizmmZZSfxcNhyrsC9eGNVhHh2LqtKEu1BVLaNXCl62s3fjttkOxRHqp1n8S7IFDwi40QYsi7qPHlQ+fRvjurHyQOCrkO1swjldi4CD1BqhzSJ9KrBTEeLE78r+SpDglE5j9ZSW1LuwgLRFAQzCtfCBqmy9b6rcCVviIaRC7e+Sp6neC7XEUl85cOs6EtW0MND92703UIYJsb5phye2GOzpzJtSECXdhjcpPm9DXL5pxHTaJwP6BpGgt5VCHQT0q8TlQ9++c3q5/n4Yv3nKMw/seEL4+9aNPp84HcUfEpSsHSmzARMswvYc47cP02tHpBG/nGazLwc5kR0ODerWGv2Cq3yxYmdB2XzPszQhU3EKJDb+hoviXXyNNTwZmMQ6HPIOWSM74Aqj5kcj0/iC7AlrMaDwnuaL8zwxwrLRLw39aCaGvwxqgDuFB+cDlIfEePM/M8ZenX+h2NrozLiGRqlBfRWip8+MKjCALJP2JWdvGT8OmIrojU3HcjQxGEgypsTFg8hojLUjTmPAu0X5tlGDP63p92tLCiOKI7nF5Lv9w14rVi17sr7dTFPu/XIYbv/u7TXgObK583kCy0hCo8muTS7fg5+S98zPACUXu+WOVVUH1m28f82ZXiD/mHg7iGfwTkiLrCG2+qmaZ6A/Eow/ks+LwBGvARd7Q7KQiZm6/vacNbbJIRAXlodk5vcSW7POxlB1NL2CMgkqUOfN+BJiqXg8dTH2WWDYc/9hK93oqaNwm0l9wqSPoBNqfeImrxsBy5q34y40b0FUP3utBnOpfPAJZmZZe3qGpe5FwiMm1Jib0DSekTb4lkbRTrpA9pV2fdR+auPY1+ChnHZpg5We/SnLLieTo1Eu4zmc1dBbAf+X6h5GT1z2qKTzP2i8StJuoP4aWYdY2zSmM8hI1qRZ3/LCVUdigfq0ZT3SAi2Pt0iAqSVwykqv6nsnZHYTpsLsbvuIcf4bqLqvucD5/kSqyK+EnUGeQxo6L/t247YKBf+4naoIQUI0z5akY3kNpMqxI9p2jpx54CfggSP1WNeCXMkPRFNqX/uJ3tZt2zmv8FtZvOfPKExClIMFsjWy0uVIj/92jAA88j+9iC0Uk+nnb8mwSm4RUeWwT06wb3GLde7KbO3yMGzu9LPw/91Di7l3J4K1i+BV9BSUrkdy0VECozWiPOdzWGsdCrs+D0TyKNN9204oYvxaKFqnKzNa6K1kxTBmd9872g+iS7Hb/wwEz5/N9N4ShN4d7wTpN8b4nc6os6bm29lKOydxeJopWFBKdyy0ofFaD5H6rFM0KeXVbI7MaV8VRMVxnlvHmKKqdWOuXJOaSBcUk8GQCEoZNL1jmAhfZ5MRHIqFQ5xK1IiyALAqm+3SDl/lZ+DkIiJ8Lyx7m1M9qvp2dqxN7Hdlmo2HiT0M52kjom8mlr2oBbIClLTCrOhmLB7h+sA3c7aw==

The deliverable is complete and validated, so the next step is to submit it for evaluation.



**tool call: bash**

```
cd /workspace && python3 predict.py >/dev/null && python3 -c "
import pandas as pd
p=pd.read_csv('predictions.csv'); t=pd.read_csv('data/test.csv')
assert list(p.columns)==['t','y_pred','y_lower','y_upper']
assert len(p)==len(t) and (p.t.values==t.t.values).all()
assert p.notna().all().all() and (p.y_lower<=p.y_pred).all() and (p.y_pred<=p.y_upper).all()
print('final check passed'); print(p.to_string(index=False))
"
```

## [81] tool

final check passed
  t  y_pred  y_lower  y_upper
470   35.03    30.80    43.64
480   42.82    36.35    64.19
491   52.63    42.29    82.26
501   61.88    47.50    90.00
512   71.64    53.00    90.00
522   79.52    57.76    90.00
532   85.37    62.27    89.29
543   88.05    63.22    90.00
553   88.79    43.97    90.00
564   88.88    19.48    90.00


## [82] assistant

**tool call: submit**

```
Predictions for gamma written to /workspace/predictions.csv (columns t,y_pred,y_lower,y_upper; 10 rows, one per test input, t copied exactly from data/test.csv).

Model: (beta,gamma) during the passage lie on a circle (center 98.55, 10.20, radius 84.06; rms 1.63 deg = noise level), so gamma = 10.20 + 84.06*sin(theta) where theta is a monotonically decreasing rotation phase. theta is extrapolated from its last value (-195.76 deg) with a rotation rate rising smoothly from the current slow rate (~0.45 deg/day) toward the window mean (~0.86 deg/day), with gamma softly saturated at the zenith. The 95% interval propagates the spread over rotation rates in the observed range (0.40-1.60 deg/day) plus single-measurement noise (sigma ~ 2 deg).

t,y_pred,y_lower,y_upper
470,35.03,30.80,43.64
480,42.82,36.35,64.19
491,52.63,42.29,82.26
501,61.88,47.50,90.00
512,71.64,53.00,90.00
522,79.52,57.76,90.00
532,85.37,62.27,89.29
543,88.05,63.22,90.00
553,88.79,43.97,90.00
564,88.88,19.48,90.00
```

## [83] tool

Predictions for gamma written to /workspace/predictions.csv (columns t,y_pred,y_lower,y_upper; 10 rows, one per test input, t copied exactly from data/test.csv).

Model: (beta,gamma) during the passage lie on a circle (center 98.55, 10.20, radius 84.06; rms 1.63 deg = noise level), so gamma = 10.20 + 84.06*sin(theta) where theta is a monotonically decreasing rotation phase. theta is extrapolated from its last value (-195.76 deg) with a rotation rate rising smoothly from the current slow rate (~0.45 deg/day) toward the window mean (~0.86 deg/day), with gamma softly saturated at the zenith. The 95% interval propagates the spread over rotation rates in the observed range (0.40-1.60 deg/day) plus single-measurement noise (sigma ~ 2 deg).

t,y_pred,y_lower,y_upper
470,35.03,30.80,43.64
480,42.82,36.35,64.19
491,52.63,42.29,82.26
501,61.88,47.50,90.00
512,71.64,53.00,90.00
522,79.52,57.76,90.00
532,85.37,62.27,89.29
543,88.05,63.22,90.00
553,88.79,43.97,90.00
564,88.88,19.48,90.00


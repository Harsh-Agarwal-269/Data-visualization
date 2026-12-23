# Lab Program 6: Sampling Distributions, Z-Test & Confidence Intervals — Output

## Console Output
```text
============================================================
SAMPLING DISTRIBUTION & STANDARD ERROR
============================================================

Population: N(mu=50, sigma=10)
  Population Mean: 50.0097
  Population Std : 10.0090

n        Theoretical SE     Simulated SE       Sim.Mean    
--------------------------------------------------------
5        4.472136           4.409425           50.0867     
10       3.162278           3.189781           50.0843     
30       1.825742           1.848740           49.9643     
50       1.414214           1.415964           50.0436     
100      1.000000           1.014110           49.9875     

============================================================
CONFIDENCE INTERVALS
============================================================

Sample (n=100): x_bar=49.3693, sigma=10, SE=1.0000

Confidence Intervals (known sigma):
  90% CI: (47.7243, 51.0143) [z=1.645, width=3.2900]
    Contains mu=50? True
  95% CI: (47.4093, 51.3293) [z=1.96, width=3.9200]
    Contains mu=50? True
  99% CI: (46.7933, 51.9453) [z=2.576, width=5.1520]
    Contains mu=50? True

CI Coverage Verification (1000 samples, 95% CI):
  Actual coverage: 94.8% (expected ~95%)

============================================================
ONE-SAMPLE Z-TEST (Large Sample, Known sigma)
============================================================

H0: mu=50 vs H1: mu != 50
  n=50, x_bar=52.6376, sigma=10
  Z = (x_bar - mu0) / (sigma/sqrt(n)) = 1.8651
  p-value (two-tailed)  = 0.0622
  p-value (right-tailed)= 0.0311
  Decision (alpha=0.05 two): FAIL TO REJECT H0

============================================================
TWO-SAMPLE Z-TEST (Large Samples)
============================================================

H0: mu1 = mu2 vs H1: mu1 != mu2
  Group 1: n=80, x_bar=77.9581, s=10.8453
  Group 2: n=75, x_bar=69.8539, s=10.0190
  Z = 4.8357, p-value = 0.0000
  Decision: REJECT H0

============================================================
Z-TEST FOR PROPORTION
============================================================

Single Proportion Test:
  H0: p=0.4 vs H1: p != 0.4
  n=200, x=90, p_hat=0.4500
  Z = 1.4434, p-value = 0.1489
  Decision: FAIL TO REJECT H0
  95% CI for p: (0.3811, 0.5189)

Program 6 Completed Successfully.
```

## Visualization Output
![Lab Program 6: Sampling Distributions, Z-Test & Confidence Intervals](plots/P6_sampling_ztest.png)

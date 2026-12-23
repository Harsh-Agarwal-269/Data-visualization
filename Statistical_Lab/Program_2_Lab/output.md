# Lab Program 2: Discrete Probability Distributions — Output

## Console Output
```text
============================================================
BINOMIAL DISTRIBUTION B(n, p)
============================================================

--- Binomial(n=20, p=0.35) ---
  Theoretical Mean     : 7.0000
  Simulated Mean       : 6.9732
  Theoretical Variance : 4.5500
  Simulated Variance   : 4.5601
  Theoretical Std Dev  : 2.1331
  E[X^2] (2nd Moment)  : 53.5500
  Skewness             : 0.1406
  Kurtosis             : -0.0802

CDF Values:
  P(X <= 5) = 0.245396
  P(X = 5)  = 0.127199
  P(X <= 10) = 0.946833
  P(X = 10)  = 0.068614
  P(X <= 15) = 0.999950
  P(X = 15)  = 0.000261

ML Context - Binary Classification:
  If model has accuracy p=0.35 tested on n=20 samples:
  P(>=15 correct)     = 0.0003
  P(exactly 7 correct)= 0.1844

============================================================
POISSON DISTRIBUTION P(lambda)
============================================================

  lambda=1: Mean=1.00, Var=1.00, Sim.Mean=0.98, Sim.Var=0.94

  lambda=3: Mean=3.00, Var=3.00, Sim.Mean=3.03, Sim.Var=3.01

  lambda=5: Mean=5.00, Var=5.00, Sim.Mean=4.98, Sim.Var=5.08

  lambda=10: Mean=10.00, Var=10.00, Sim.Mean=10.02, Sim.Var=9.75

ML Context - Defect Detection (lambda=5):
  P(no defects in batch) = 0.006738
  P(more than 8 defects) = 0.068094
  P(exactly 5 defects)   = 0.175467

============================================================
GEOMETRIC DISTRIBUTION Geo(p)
============================================================

--- Geometric(p=0.3) ---
  Theoretical Mean     : 3.3333
  Simulated Mean       : 3.3478
  Theoretical Variance : 7.7778
  Simulated Variance   : 7.5048
  Theoretical Std Dev  : 2.7889
  E[X^2] (2nd Moment)  : 18.8889
  Skewness             : 2.0319
  Kurtosis             : 6.1286

ML Context - Hyperparameter Tuning:
  If each trial has 30% chance of finding good config:
  P(First success on trial 3) = 0.1470
  P(Need more than 5 trials)  = 0.1681
  Expected trials needed      = 3.33

============================================================
EXPECTATION & MOMENTS ANALYSIS
============================================================

Binomial(20,0.35):
  E[X]      = 7.0000
  E[X^2]    = 53.5500
  Var(X)    = E[X^2] - (E[X])^2 = 53.5500 - 49.0000 = 4.5500
  Std Dev   = 2.1331

Poisson(5):
  E[X]      = 5.0000
  E[X^2]    = 30.0000
  Var(X)    = E[X^2] - (E[X])^2 = 30.0000 - 25.0000 = 5.0000
  Std Dev   = 2.2361

Geometric(0.3):
  E[X]      = 3.3333
  E[X^2]    = 18.8889
  Var(X)    = E[X^2] - (E[X])^2 = 18.8889 - 11.1111 = 7.7778
  Std Dev   = 2.7889

Program 2 Completed Successfully.
```

## Visualization Output
![Lab Program 2: Discrete Probability Distributions](plots/P2_discrete_distributions.png)

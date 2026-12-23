# Lab Program 5: Correlation & Regression Analysis — Output

## Console Output
```text
============================================================
PEARSON COEFFICIENT OF CORRELATION
============================================================

Data: Study Hours vs Exam Marks
  x_bar = 7.30, y_bar = 70.50
  Sum((x-x_bar)(y-y_bar)) = 467.5000
  Manual r = 0.998829
  SciPy  r = 0.998829
  p-value  = 0.000000
  Interpretation: Strong Positive Correlation

============================================================
LINES OF REGRESSION
============================================================

Regression Coefficients:
  byx (Y on X) = r * (sigma_y/sigma_x) = 4.6703
  bxy (X on Y) = r * (sigma_x/sigma_y) = 0.2136
  r^2 = byx * bxy = 0.9977 (should ~ r^2=0.9977)

  Regression Y on X: y = 4.6703x + 36.4066
  Regression X on Y: x = 0.2136y + -7.7600
  Both lines pass through (x_bar, y_bar) = (7.30, 70.50)

Prediction: For study hours = 7.5:
  Expected marks = 71.43

OLS Model Summary (key stats):
  Intercept = 36.4066
  Slope     = 4.6703
  R^2       = 0.9977
  F-stat    = 3410.9442 (p=0.000000)

============================================================
SPEARMAN RANK CORRELATION
============================================================

Without Tied Ranks:
  d values : [-2 -2  1  3  0 -2  0  2  0  0]
  Sum(d^2) = 26
  rho (manual) = 0.8424
  rho (scipy)  = 0.8424

With Tied Ranks (SciPy handles ties): rho = 0.8519

============================================================
PEARSON vs SPEARMAN - COMPARISON
============================================================

Dataset              Pearson r       Spearman rho   
--------------------------------------------------
Linear               0.9723          0.9515         
Monotone             0.9389          1.0000         
With Outlier         0.9959          1.0000         

Program 5 Completed Successfully.
```

## Visualization Output
![Lab Program 5: Correlation & Regression Analysis](plots/P5_correlation_regression.png)

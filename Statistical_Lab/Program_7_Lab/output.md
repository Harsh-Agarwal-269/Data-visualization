# Lab Program 7: Student's t-Test & Chi-Square Test (Goodness of Fit) — Output

## Console Output
```text
============================================================
SECTION A: ONE-SAMPLE t-TEST
============================================================
One-Sample t-Test (mu_0=70): stat=2.1009, p=0.0595
  -> FAIL TO REJECT H0 (alpha=0.05)
  df=11, x_bar=72.6667, s=4.3970

============================================================
SECTION B: TWO-SAMPLE t-TEST
============================================================
Two-Sample t-Test: stat=2.8649, p=0.0103
  -> REJECT H0 (alpha=0.05)

============================================================
SECTION C: PAIRED t-TEST
============================================================
Paired t-Test: stat=-22.5780, p=0.0000
  -> REJECT H0 (alpha=0.05)
  Mean diff = -7.1000

============================================================
SECTION D: CHI-SQUARE GOODNESS OF FIT
============================================================
Chi-Square GoF (Dice Fairness): stat=5.1600, p=0.3967
  -> FAIL TO REJECT H0 (alpha=0.05)
  Critical value (df=5, alpha=0.05) = 11.0705

============================================================
SECTION E: CHI-SQUARE TEST OF INDEPENDENCE
============================================================
Chi-Square Independence (df=1): stat=20.2800, p=0.0000
  -> REJECT H0 (alpha=0.05)
  Cramer's V = 0.2252

Program 7 Completed Successfully.
```

## Visualization Output
![Lab Program 7: Student's t-Test & Chi-Square Test](plots/P7_ttest_chisquare.png)

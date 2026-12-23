# Lab Program 8: Time Series Analysis — Decomposition, Smoothing & ARIMA — Output

## Console Output
```text
============================================================
SECTION B: ADDITIVE DECOMPOSITION
============================================================
Additive Decomposition:
  Trend range  : 106.23 to 152.61
  Seasonal min : -20.69
  Residual std : 3.7521

============================================================
SECTION C: MOVING AVERAGE SMOOTHING
============================================================
MA( 3): RMSE = 7.8077
MA( 6): RMSE = 14.5240
MA(12): RMSE = 14.5975

============================================================
SECTION D: EXPONENTIAL SMOOTHING (HOLT-WINTERS)
============================================================
Holt-Winters Additive RMSE = 4.0972

============================================================
SECTION E: STATIONARITY TEST (ADF)
============================================================
Original: ADF=1.5265, p=0.9976 -> NOT Stationary
1st Difference: ADF=-8.6544, p=0.0000 -> Stationary

============================================================
SECTION G: ARIMA MODEL & FORECAST
============================================================
AIC = 307.3881, BIC = 316.6389
RMSE = 4.4580, MAPE = 2.48%

Program 8 Completed Successfully.
```

## Visualization Outputs

### 1. Additive Time Series Decomposition
![Additive Decomposition](plots/P8_1_decomposition.png)

### 2. ACF & PACF Plots (1st Differenced Series)
![ACF and PACF](plots/P8_2_acf_pacf.png)

### 3. ARIMA Forecast vs. Actual
![ARIMA Forecast](plots/P8_3_arima_forecast.png)

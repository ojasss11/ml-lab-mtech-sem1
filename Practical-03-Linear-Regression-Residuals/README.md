# Practical 3 — Linear Regression & Residual Error Analysis

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-03-Linear-Regression-Residuals/executable/Practical_3_Executable.ipynb)

## Overview

- **Dataset(s):** Inline 5-point sample (`X=[1..5], y=[2,4,5,4,5]`); Offline built-in Diabetes (`442 × 10`)
- **Algorithms & Techniques:** OLS `LinearRegression` (simple & 10-feature), residual error $e_i = y_i - \hat{y}_i$, RSS, MSE, RMSE, MAE, $R^2$, and residual diagnostic plots
- **Executable Notebook:** [Practical_3_Executable.ipynb](./executable/Practical_3_Executable.ipynb)
- **Preserved Original(s):** [Practical_3_Mtech.ipynb](./original/Practical_3_Mtech.ipynb)

## Verified Key Results

- Inline 5-point sample → `slope = 0.6000`, `intercept = 2.2000`, `RSS = 2.4000`, `RMSE = 0.6928`, `R² = 0.6000`
- Diabetes Single-Feature (`bmi`, 89 test) → `RMSE = 63.7325`, `MAE = 52.2600`, `R² = 0.2334`
- Diabetes 10-Feature (89 test) → `RMSE = 53.8534`, `MAE = 42.7941`, `R² = 0.4526` (`19` cells, `3` plots, `0` errors)

---

[← Back to Main Index](../README.md)

# Practical 9 — Support Vector Machine & Hyperparameter Tuning

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-09-SVM-Hyperparameter-Tuning/executable/Practical_9_Executable.ipynb)

## Overview

- **Dataset(s):** Offline built-in Iris (`150 × 4`, stratified 70/30 split, `random_state=42`)
- **Algorithms & Techniques:** Fixed original syntax errors; raw vs. `StandardScaler` `SVC(kernel='rbf')`, 5-fold stratified `GridSearchCV` (`linear`, `rbf`, `poly`), `C × gamma` CV heatmap, and 2D support vector plots
- **Executable Notebook:** [Practical_9_Executable.ipynb](./executable/Practical_9_Executable.ipynb)
- **Preserved Original(s):** [Practical_9_Mtech.ipynb](./original/Practical_9_Mtech.ipynb)

## Verified Key Results

- Baseline `SVC(rbf, C=1.0)` → Raw `Test Acc = 0.9556` (`45` SVs) vs. Scaled `Test Acc = 0.9333` (`40` SVs)
- `GridSearchCV` Best Parameters → `svm__kernel='linear'`, `svm__C=100.0` (`5-Fold CV = 0.9905`)
- Best Estimator Held-Out → `Train Acc = 1.0000`, `Test Acc = 0.9333` using only `9` support vectors (`15` cells, `3` plots, `0` errors)

---

[← Back to Main Index](../README.md)

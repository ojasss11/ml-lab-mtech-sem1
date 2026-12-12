# Practical 6 — k-Nearest Neighbors (kNN) & Accuracy Evaluation

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-06-KNN-Classification/executable/Practical_6_Executable.ipynb)

## Overview

- **Dataset(s):** Offline built-in Iris (`150 × 4`, stratified 70/30 split, `random_state=42`)
- **Algorithms & Techniques:** Baseline raw `KNeighborsClassifier(n_neighbors=3)`, leak-free `StandardScaler` Pipeline, `k = 1..25` sweep with 5-fold stratified CV, and 2D petal decision boundaries
- **Executable Notebook:** [Practical_6_Executable.ipynb](./executable/Practical_6_Executable.ipynb)
- **Preserved Original(s):** [Practical_6_Mtech.ipynb](./original/Practical_6_Mtech.ipynb)

## Verified Key Results

- Baseline `k=3` → Raw `Test Acc = 0.9556` vs. `StandardScaler` Pipeline `Test Acc = 0.9111`
- Peak Raw Test Accuracy → `0.9778` at `k=5`
- Peak Scaled 5-Fold CV → `0.9714` at `k=8`; Peak Scaled Test → `0.9556` at `k=9, 11, 12, 14` (`17` cells, `3` plots, `0` errors)

---

[← Back to Main Index](../README.md)

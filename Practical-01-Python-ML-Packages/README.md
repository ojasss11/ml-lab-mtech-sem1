# Practical 1 — Basic Exercises on Python ML Packages

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-01-Python-ML-Packages/executable/Practical_1_Executable.ipynb)

## Overview

- **Dataset(s):** Inline NumPy array & Pandas DataFrame; Offline built-in Iris (`150 × 4`, 3 classes)
- **Algorithms & Techniques:** NumPy descriptive stats, Pandas `.describe()`, Matplotlib line plotting, `KNeighborsClassifier(n_neighbors=3)`, `KMeans(n_clusters=3)`, and 2D `PCA`
- **Executable Notebook:** [Practical_1_Executable.ipynb](./executable/Practical_1_Executable.ipynb)
- **Preserved Original(s):** [Practical_1_Mtech.ipynb](./original/Practical_1_Mtech.ipynb)

## Verified Key Results

- NumPy `[1, 2, 3, 4, 5]` → `Mean = 3.0`, `Std = 1.414214`
- Pandas 3-row DataFrame → `Score mean = 87.666667`, `std = 2.516611`
- KNN (`k=3`, 70/30 split) → `Test Accuracy = 1.00` (45/45)
- K-Means (`k=3`) → cluster counts `{0: 39, 1: 50, 2: 61}`
- 2D PCA → explained variance ratios `[0.9246, 0.0531]` (`20` cells, `2` plots, `0` errors)

---

[← Back to Main Index](../README.md)

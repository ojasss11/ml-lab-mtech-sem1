# Practical 2 — Covariance & Correlation Matrix Analysis

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-02-Covariance-and-Correlation/executable/Practical_2_Executable.ipynb)

## Overview

- **Dataset(s):** Inline pairwise `X/Y` vectors; Student Performance (`5 × 3`); Offline built-in Iris (`150 × 4`)
- **Algorithms & Techniques:** Sample mean & standard deviation, NumPy `cov`/`corrcoef`, Pandas `.cov()`/`.corr()`, scatter plots (`Study_Hours`/`Attendance` vs. `Marks`), and annotated Seaborn heatmaps
- **Executable Notebook:** [Practical_2_Executable.ipynb](./executable/Practical_2_Executable.ipynb)
- **Preserved Original(s):** [Practical_2_Mtech.ipynb](./original/Practical_2_Mtech.ipynb), [ml exp2.ipynb](./original/ml%20exp2.ipynb), [p2.docx](./original/p2.docx)

## Verified Key Results

- Pairwise NumPy `X, Y` → `Cov(X, Y) = 0.3625`, `Corr(X, Y) = 0.977590`
- Student Performance → `Corr(Study_Hours, Marks) = 0.998011`, `Corr(Attendance, Marks) = 0.992577`
- Iris (`150 × 4`) → `Corr(petal length, petal width) = 0.962865` (`17` cells, `4` plots, `0` errors)

---

[← Back to Main Index](../README.md)

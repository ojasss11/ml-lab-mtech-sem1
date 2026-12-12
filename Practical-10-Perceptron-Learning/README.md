# Practical 10 — Perceptron Learning Algorithm & Performance Evaluation

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-10-Perceptron-Learning/executable/Practical_10_Executable.ipynb)

## Overview

- **Dataset(s):** Offline built-in Iris (`150 × 4`, stratified 70/30 split, `random_state=42`)
- **Algorithms & Techniques:** Raw & `StandardScaler` binary `Perceptron` (*Setosa vs. Rest*), 3-class One-vs-Rest `Perceptron`, from-scratch `ScratchPerceptron` convergence study, and 2D hyperplane plot
- **Executable Notebook:** [Practical_10_Executable.ipynb](./executable/Practical_10_Executable.ipynb)
- **Preserved Original(s):** [Practical_10_Mtech.ipynb](./original/Practical_10_Mtech.ipynb)

## Verified Key Results

- Binary *Setosa vs. Rest* → `Test Acc = 1.0000` (`45/45` correct; converged in `7` raw / `8` scaled epochs)
- 3-Class OvR Scaled `Perceptron` → `Train Acc = 0.8857`, `Test Acc = 0.8000` (`36/45` correct)
- From-scratch convergence → *Setosa* hits `0` errors at epoch `3`; *Versicolor* oscillates `29–41` errors (`13` cells, `2` plots, `0` errors)

---

[← Back to Main Index](../README.md)

# Practical 5 — Decision Tree (ID3 / Entropy) & Performance Analysis

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-05-Decision-Tree-ID3/executable/Practical_5_Executable.ipynb)

## Overview

- **Dataset(s):** Offline built-in Iris (`150 × 4`, stratified 70/30 split, `random_state=42`)
- **Algorithms & Techniques:** Root Shannon Entropy & Information Gain verification, `DecisionTreeClassifier(criterion='entropy')`, `max_depth` pruning sensitivity, confusion matrices, and `plot_tree`
- **Executable Notebook:** [Practical_5_Executable.ipynb](./executable/Practical_5_Executable.ipynb)
- **Preserved Original(s):** [Practical_5_Mtech.ipynb](./original/Practical_5_Mtech.ipynb)

## Verified Key Results

- Root Information Gain ($H(S)=1.5850$ bits) → `petal length` & `petal width` tie at `0.9183` bits
- Unconstrained tree (`depth=6`, `8` leaves) → `Train Acc = 1.0000`, `Test Acc = 0.8889`
- Best pre-pruned tree (`max_depth=3`, `5` leaves) → `Train Acc = 0.9810`, `Test Acc = 0.9333` (`17` cells, `3` plots, `0` errors)

---

[← Back to Main Index](../README.md)

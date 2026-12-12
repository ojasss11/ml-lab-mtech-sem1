# Practical 7 — Feature Reduction & Visualization Using PCA

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-07-PCA-Feature-Reduction/executable/Practical_7_Executable.ipynb)

## Overview

- **Dataset(s):** Offline built-in Iris (`150 × 4` reduced to `150 × 2`)
- **Algorithms & Techniques:** Unstandardized vs. `StandardScaler` `PCA(n_components=2)`, 4-component scree & cumulative variance curves, loadings heatmap, 2D biplot, orthogonality & reconstruction MSE
- **Executable Notebook:** [Practical_7_Executable.ipynb](./executable/Practical_7_Executable.ipynb)
- **Preserved Original(s):** [Practical_7_Mtech.ipynb](./original/Practical_7_Mtech.ipynb)

## Verified Key Results

- Unstandardized PCA (`PC1+PC2`) → retains `97.77%` variance (`[0.9246, 0.0531]`), `MSE = 0.025341`
- Standardized PCA (`PC1+PC2`) → retains `95.81%` variance (`[0.7296, 0.2285]`), `MSE = 0.041868`
- Orthogonality verified → max off-diagonal covariance `<= 2.15e-14` (`15` cells, `3` plots, `0` errors)

---

[← Back to Main Index](../README.md)

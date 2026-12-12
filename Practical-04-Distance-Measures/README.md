# Practical 4 — Distance Measures (Euclidean, Manhattan, Cosine)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-04-Distance-Measures/executable/Practical_4_Executable.ipynb)

## Overview

- **Dataset(s):** Original 3D vectors `a=[1,2,3], b=[4,5,6]`; 2D scaled/rotated docs; 6 representative Iris samples
- **Algorithms & Techniques:** From-scratch NumPy vs. `scipy.spatial.distance` verification ($L_2$, $L_1$, Cosine), magnitude-vs.-angle geometry, and `pdist`/`squareform` distance heatmaps
- **Executable Notebook:** [Practical_4_Executable.ipynb](./executable/Practical_4_Executable.ipynb)
- **Preserved Original(s):** [Practical_4_Mtech.ipynb](./original/Practical_4_Mtech.ipynb)

## Verified Key Results

- Vectors `a, b` → `Euclidean = 5.196152`, `Manhattan = 9.000000`, `Cosine = 0.025368` (`Exact Match = True`)
- Magnitude vs. Angle → `3x` scaled vector gives `Cosine = 0.0000` (collinear) vs. `Euclidean = 4.4721`
- Iris 6×6 matrices → intra-class pairs cluster tightly across all three metrics (`17` cells, `2` plots, `0` errors)

---

[← Back to Main Index](../README.md)

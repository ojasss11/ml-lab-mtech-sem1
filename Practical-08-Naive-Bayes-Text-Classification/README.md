# Practical 8 — Naive Bayes Classifier for Text Classification

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-08-Naive-Bayes-Text-Classification/executable/Practical_8_Executable.ipynb)

## Overview

- **Dataset(s):** Original 4-doc sentiment baseline; Curated 40-doc offline sentiment corpus (`28/12` split)
- **Algorithms & Techniques:** `CountVectorizer` & `TfidfVectorizer` + `MultinomialNB`, add-$\alpha$ Laplace smoothing check, 5-fold CV, and log-odds informative token extraction
- **Executable Notebook:** [Practical_8_Executable.ipynb](./executable/Practical_8_Executable.ipynb)
- **Preserved Original(s):** [Practical_8_Mtech.ipynb](./original/Practical_8_Mtech.ipynb)

## Verified Key Results

- 4-doc baseline `["I love Python", "I hate errors"]` → `[1, 0]` (`P(Pos) = 0.7785`, `P(Neg) = 0.6809`)
- 40-doc corpus → `1.0000` Test Accuracy (both pipelines); 5-fold CV `0.9667–1.0000` (`Count`) / `0.8867–0.9267` (`TF-IDF`)
- Top log-odds tokens → Positive `fast (+2.0953)`, Negative `slow (-2.0636)` (`15` cells, `2` plots, `0` errors)

---

[← Back to Main Index](../README.md)

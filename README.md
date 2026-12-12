<div align="center">

# Machine Learning Laboratory (`03023401PC06`)

**End-to-End Executable Python ML Notebooks — MTech AI-DS (Sem 1)**

[![CI](https://github.com/ojasss11/ml-lab-mtech-sem1/actions/workflows/ci.yml/badge.svg)](https://github.com/ojasss11/ml-lab-mtech-sem1/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Python 3.14](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Scikit-Learn 1.9](https://img.shields.io/badge/scikit--learn-1.9.0-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![NumPy 2.5](https://img.shields.io/badge/NumPy-2.5.1-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![Pandas 3.0](https://img.shields.io/badge/Pandas-3.0.5-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Matplotlib 3.11](https://img.shields.io/badge/Matplotlib-3.11.1-11557C)](https://matplotlib.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-nbclient-F37626?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![Practicals Verified](https://img.shields.io/badge/Practicals-10%2F10%20Verified-2EA44F)](#practicals-index)

A clean, self-contained collection of 10 Machine Learning practicals featuring mathematical theory, reproducible implementations, embedded plots, and zero-error end-to-end execution alongside untouched original submissions.

</div>

---

## Key Highlights & Tech Stack

- **100% Offline-Safe Execution:** Built-in Scikit-learn datasets (`load_iris`, `load_diabetes`) and curated inline corpora run cleanly with zero external downloads or API keys.
- **Reproducible & Leak-Free:** Stratified splits (`random_state=42`), `StandardScaler` / vectorizer `Pipeline` workflows, cross-validation, and from-scratch mathematical verifications.
- **Complete Lab Documentation:** Every `executable/` notebook contains **Aim**, **Theory & Math Formulas**, **Dataset Descriptions**, **Implementation**, **Output Observations**, and **Conclusion** (`27` saved plots, `0` errors).
- **Non-Destructive Archive:** Every `original/` directory preserves the initial submitted notebooks and documents byte-for-byte.

| Layer | Libraries (`requirements.txt`) |
| :--- | :--- |
| **Numerics & Data** | `numpy==2.5.1`, `pandas==3.0.5`, `scipy==1.18.1` |
| **Machine Learning** | `scikit-learn==1.9.0` |
| **Visualization** | `matplotlib==3.11.1`, `seaborn==0.13.2` |
| **Notebook Runtime** | `nbformat==5.11.1`, `nbclient==0.11.0`, `ipykernel==7.3.0`, `jupyter_client==8.9.1`, `jupyter_core==5.9.1` |

---

## Repository Structure

```text
ml-lab-mtech-sem1/
├── .github/workflows/ci.yml
├── .gitattributes
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
├── tests/test_notebooks.py
├── Practical-01-Python-ML-Packages/
│   ├── README.md
│   ├── executable/Practical_1_Executable.ipynb
│   └── original/Practical_1_Mtech.ipynb
├── Practical-02-Covariance-and-Correlation/
│   ├── README.md
│   ├── executable/Practical_2_Executable.ipynb
│   └── original/ (Practical_2_Mtech.ipynb, ml exp2.ipynb, p2.docx)
├── Practical-03-Linear-Regression-Residuals/
│   ├── README.md
│   ├── executable/Practical_3_Executable.ipynb
│   └── original/Practical_3_Mtech.ipynb
├── Practical-04-Distance-Measures/
│   ├── README.md
│   ├── executable/Practical_4_Executable.ipynb
│   └── original/Practical_4_Mtech.ipynb
├── Practical-05-Decision-Tree-ID3/
│   ├── README.md
│   ├── executable/Practical_5_Executable.ipynb
│   └── original/Practical_5_Mtech.ipynb
├── Practical-06-KNN-Classification/
│   ├── README.md
│   ├── executable/Practical_6_Executable.ipynb
│   └── original/Practical_6_Mtech.ipynb
├── Practical-07-PCA-Feature-Reduction/
│   ├── README.md
│   ├── executable/Practical_7_Executable.ipynb
│   └── original/Practical_7_Mtech.ipynb
├── Practical-08-Naive-Bayes-Text-Classification/
│   ├── README.md
│   ├── executable/Practical_8_Executable.ipynb
│   └── original/Practical_8_Mtech.ipynb
├── Practical-09-SVM-Hyperparameter-Tuning/
│   ├── README.md
│   ├── executable/Practical_9_Executable.ipynb
│   └── original/Practical_9_Mtech.ipynb
└── Practical-10-Perceptron-Learning/
    ├── README.md
    ├── executable/Practical_10_Executable.ipynb
    └── original/Practical_10_Mtech.ipynb
```

---

## Quickstart

### Run in the Cloud (One Click)

Click any **Open in Colab** badge in the [Practicals Index](#practicals-index) below to launch and execute the notebook directly in Google Colab with zero local setup.

### Run Locally

```powershell
git clone https://github.com/ojasss11/ml-lab-mtech-sem1.git
cd ml-lab-mtech-sem1

python -m venv .venv
.\.venv\Scripts\Activate.ps1        # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -v                  # Structural validation; set EXECUTE_NOTEBOOKS=1 to re-run all 10 notebooks
```

Open any `Practical-XX-<Topic>/executable/Practical_X_Executable.ipynb` in VS Code or Jupyter (`jupyter lab` / `jupyter notebook`). When executing programmatically via `nbclient` on Windows, set `asyncio.WindowsSelectorEventLoopPolicy()`.

---

## Practicals Index

| # | Practical & Topic | Dataset | Notebook | Colab |
| :-: | :--- | :--- | :-: | :-: |
| 1 | Python ML Packages (NumPy, Pandas, Matplotlib, Sklearn) | Inline & Iris | [View](./Practical-01-Python-ML-Packages/executable/Practical_1_Executable.ipynb) | <a href="https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-01-Python-ML-Packages/executable/Practical_1_Executable.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab" width="117" height="20"></a> |
| 2 | Covariance & Correlation Matrix Analysis | Student & Iris | [View](./Practical-02-Covariance-and-Correlation/executable/Practical_2_Executable.ipynb) | <a href="https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-02-Covariance-and-Correlation/executable/Practical_2_Executable.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab" width="117" height="20"></a> |
| 3 | Linear Regression & Residual Error Analysis | Inline & Diabetes | [View](./Practical-03-Linear-Regression-Residuals/executable/Practical_3_Executable.ipynb) | <a href="https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-03-Linear-Regression-Residuals/executable/Practical_3_Executable.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab" width="117" height="20"></a> |
| 4 | Distance Measures (Euclidean, Manhattan, Cosine) | Vectors & Iris | [View](./Practical-04-Distance-Measures/executable/Practical_4_Executable.ipynb) | <a href="https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-04-Distance-Measures/executable/Practical_4_Executable.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab" width="117" height="20"></a> |
| 5 | Decision Tree (ID3 / Entropy) & Pruning | Iris (70/30) | [View](./Practical-05-Decision-Tree-ID3/executable/Practical_5_Executable.ipynb) | <a href="https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-05-Decision-Tree-ID3/executable/Practical_5_Executable.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab" width="117" height="20"></a> |
| 6 | k-Nearest Neighbors (kNN) & Accuracy Sweep | Iris (70/30) | [View](./Practical-06-KNN-Classification/executable/Practical_6_Executable.ipynb) | <a href="https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-06-KNN-Classification/executable/Practical_6_Executable.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab" width="117" height="20"></a> |
| 7 | Feature Reduction & Visualization with PCA | Iris (`150×4→2`) | [View](./Practical-07-PCA-Feature-Reduction/executable/Practical_7_Executable.ipynb) | <a href="https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-07-PCA-Feature-Reduction/executable/Practical_7_Executable.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab" width="117" height="20"></a> |
| 8 | Naive Bayes Text Classification (BoW & TF-IDF) | 40-Doc Corpus | [View](./Practical-08-Naive-Bayes-Text-Classification/executable/Practical_8_Executable.ipynb) | <a href="https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-08-Naive-Bayes-Text-Classification/executable/Practical_8_Executable.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab" width="117" height="20"></a> |
| 9 | Support Vector Machine & GridSearchCV Tuning | Iris (70/30) | [View](./Practical-09-SVM-Hyperparameter-Tuning/executable/Practical_9_Executable.ipynb) | <a href="https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-09-SVM-Hyperparameter-Tuning/executable/Practical_9_Executable.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab" width="117" height="20"></a> |
| 10 | Perceptron Learning & Convergence Analysis | Iris (70/30) | [View](./Practical-10-Perceptron-Learning/executable/Practical_10_Executable.ipynb) | <a href="https://colab.research.google.com/github/ojasss11/ml-lab-mtech-sem1/blob/main/Practical-10-Perceptron-Learning/executable/Practical_10_Executable.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab" width="117" height="20"></a> |

---

## Verified Execution Summaries & Original Archives

Expand any practical below to inspect its exact verified metrics, algorithmic techniques, and preserved `original/` reference files.

<details>
<summary><strong>Practical 1 — Basic Exercises on Python ML Packages</strong> · <code>20 cells</code> · <code>2 plots</code> · <code>0 errors</code></summary>

- **Algorithms & Exercises:** NumPy array statistics, Pandas DataFrame `.describe()`, Matplotlib line plotting, `KNeighborsClassifier(n_neighbors=3)`, `KMeans(n_clusters=3)`, and 2D `PCA`.
- **Verified Outputs:** NumPy `Mean = 3.0`, `Std = 1.4142`; KNN test accuracy `1.00` (45/45); K-Means cluster counts `{0: 39, 1: 50, 2: 61}`; PCA explained variance ratios `[0.9246, 0.0531]`.
- **Files:** [Executable](./Practical-01-Python-ML-Packages/executable/Practical_1_Executable.ipynb) · Original: [Practical_1_Mtech.ipynb](./Practical-01-Python-ML-Packages/original/Practical_1_Mtech.ipynb)

</details>

<details>
<summary><strong>Practical 2 — Covariance & Correlation Matrix</strong> · <code>17 cells</code> · <code>4 plots</code> · <code>0 errors</code></summary>

- **Algorithms & Exercises:** Sample mean and standard deviation, NumPy `cov`/`corrcoef`, Pandas `.cov()`/`.corr()`, scatter plots (`Study_Hours`/`Attendance` vs. `Marks`), and annotated Seaborn heatmaps on `load_iris()`.
- **Verified Outputs:** Pairwise `Cov = 0.3625`, `Corr = 0.977590`; Student `Corr(Study_Hours, Marks) = 0.998011`; Iris `Corr(petal length, petal width) = 0.962865`.
- **Files:** [Executable](./Practical-02-Covariance-and-Correlation/executable/Practical_2_Executable.ipynb) · Originals: [Practical_2_Mtech.ipynb](./Practical-02-Covariance-and-Correlation/original/Practical_2_Mtech.ipynb), [ml exp2.ipynb](./Practical-02-Covariance-and-Correlation/original/ml%20exp2.ipynb), [p2.docx](./Practical-02-Covariance-and-Correlation/original/p2.docx)

</details>

<details>
<summary><strong>Practical 3 — Linear Regression & Residual Error</strong> · <code>19 cells</code> · <code>3 plots</code> · <code>0 errors</code></summary>

- **Algorithms & Exercises:** OLS `LinearRegression` on an inline 5-point sample, single-feature (`bmi`) `load_diabetes()`, and 10-feature `load_diabetes()`, computing residual error $e_i = y_i - \hat{y}_i$, RSS, MSE, RMSE, MAE, and $R^2$ with residual diagnostic plots.
- **Verified Outputs:** Inline `slope = 0.6000`, `intercept = 2.2000`, `RSS = 2.4000`, `R² = 0.6000`; Diabetes BMI test `RMSE = 63.7325`, `R² = 0.2334`; 10-feature test `RMSE = 53.8534`, `R² = 0.4526`.
- **Files:** [Executable](./Practical-03-Linear-Regression-Residuals/executable/Practical_3_Executable.ipynb) · Original: [Practical_3_Mtech.ipynb](./Practical-03-Linear-Regression-Residuals/original/Practical_3_Mtech.ipynb)

</details>

<details>
<summary><strong>Practical 4 — Distance Measures (Euclidean, Manhattan, Cosine)</strong> · <code>17 cells</code> · <code>2 plots</code> · <code>0 errors</code></summary>

- **Algorithms & Exercises:** From-scratch NumPy vs. `scipy.spatial.distance` verification ($L_2$, $L_1$, Cosine), magnitude-vs.-angle experiment on scaled/rotated 2D vectors, and 6×6 `load_iris()` pairwise distance matrices with annotated heatmaps.
- **Verified Outputs:** `a = [1,2,3], b = [4,5,6]` → Euclidean `5.196152`, Manhattan `9.0`, Cosine `0.025368` (`Exact Match = True`); 3× scaled vector Cosine `0.0000`; Iris intra-class clustering verified across all three metrics.
- **Files:** [Executable](./Practical-04-Distance-Measures/executable/Practical_4_Executable.ipynb) · Original: [Practical_4_Mtech.ipynb](./Practical-04-Distance-Measures/original/Practical_4_Mtech.ipynb)

</details>

<details>
<summary><strong>Practical 5 — Decision Tree (ID3 / Entropy)</strong> · <code>17 cells</code> · <code>3 plots</code> · <code>0 errors</code></summary>

- **Algorithms & Exercises:** Root Shannon Entropy & Information Gain verification, `DecisionTreeClassifier(criterion='entropy')` on stratified 70/30 `load_iris()`, `max_depth` sensitivity pruning study, confusion matrices, and `plot_tree`.
- **Verified Outputs:** Root IG `0.9183` bits (`petal length` / `petal width`); unconstrained tree (`depth=6`, `8` leaves): Train `1.0000` / Test `0.8889`; optimal pre-pruned `max_depth=3` (`5` leaves): Train `0.9810` / Test `0.9333`.
- **Files:** [Executable](./Practical-05-Decision-Tree-ID3/executable/Practical_5_Executable.ipynb) · Original: [Practical_5_Mtech.ipynb](./Practical-05-Decision-Tree-ID3/original/Practical_5_Mtech.ipynb)

</details>

<details>
<summary><strong>Practical 6 — k-Nearest Neighbors (kNN)</strong> · <code>17 cells</code> · <code>3 plots</code> · <code>0 errors</code></summary>

- **Algorithms & Exercises:** Baseline raw `KNeighborsClassifier(n_neighbors=3)`, leak-free `StandardScaler` Pipeline comparison, `k = 1..25` sweep with 5-fold stratified CV, confusion matrices, and 2D petal decision boundaries.
- **Verified Outputs:** Raw `k=3` Test `0.9556` vs. Scaled `k=3` Test `0.9111`; Peak Raw Test `0.9778` (`k=5`); Peak Scaled 5-Fold CV `0.9714` (`k=8`) and Scaled Test `0.9556` (`k=9, 11, 12, 14`).
- **Files:** [Executable](./Practical-06-KNN-Classification/executable/Practical_6_Executable.ipynb) · Original: [Practical_6_Mtech.ipynb](./Practical-06-KNN-Classification/original/Practical_6_Mtech.ipynb)

</details>

<details>
<summary><strong>Practical 7 — Feature Reduction using PCA</strong> · <code>15 cells</code> · <code>3 plots</code> · <code>0 errors</code></summary>

- **Algorithms & Exercises:** Unstandardized vs. `StandardScaler` `PCA(n_components=2)` on `load_iris()`, 4-component scree & cumulative variance curves, feature loadings heatmap, 2D biplot, orthogonality check, and reconstruction MSE.
- **Verified Outputs:** Unstandardized `PC1+PC2` retains `97.77%` (`MSE = 0.025341`); Standardized retains `95.81%` (`MSE = 0.041868`); max off-diagonal covariance $\le 2.15 \times 10^{-14}$.
- **Files:** [Executable](./Practical-07-PCA-Feature-Reduction/executable/Practical_7_Executable.ipynb) · Original: [Practical_7_Mtech.ipynb](./Practical-07-PCA-Feature-Reduction/original/Practical_7_Mtech.ipynb)

</details>

<details>
<summary><strong>Practical 8 — Naive Bayes Text Classification</strong> · <code>15 cells</code> · <code>2 plots</code> · <code>0 errors</code></summary>

- **Algorithms & Exercises:** Original 4-sentence baseline with `alpha` smoothing check, plus a curated 40-document offline corpus (`28/12` split) comparing `CountVectorizer` and `TfidfVectorizer` + `MultinomialNB`, 5-fold CV, and log-odds token extraction.
- **Verified Outputs:** Baseline `["I love Python", "I hate errors"]` → `[1, 0]` (`P(Pos) = 0.7785`, `P(Neg) = 0.6809`); 40-doc Test `1.0000` (both pipelines); top tokens `fast (+2.0953)` / `slow (-2.0636)`.
- **Files:** [Executable](./Practical-08-Naive-Bayes-Text-Classification/executable/Practical_8_Executable.ipynb) · Original: [Practical_8_Mtech.ipynb](./Practical-08-Naive-Bayes-Text-Classification/original/Practical_8_Mtech.ipynb)

</details>

<details>
<summary><strong>Practical 9 — Support Vector Machine & Hyperparameter Tuning</strong> · <code>15 cells</code> · <code>3 plots</code> · <code>0 errors</code></summary>

- **Algorithms & Exercises:** Fixed original syntax errors; evaluated raw vs. `StandardScaler` `SVC(kernel='rbf')`, ran 5-fold stratified `GridSearchCV` (`linear`, `rbf`, `poly`), plotted `C × gamma` CV heatmap and 2D support vector decision boundaries.
- **Verified Outputs:** Baseline RBF Test `0.9556` raw (`45` SVs) / `0.9333` scaled (`40` SVs); Best 5-Fold CV `0.9905` (`svm__kernel='linear'`, `svm__C=100.0`), Test `0.9333` with `9` SVs.
- **Files:** [Executable](./Practical-09-SVM-Hyperparameter-Tuning/executable/Practical_9_Executable.ipynb) · Original: [Practical_9_Mtech.ipynb](./Practical-09-SVM-Hyperparameter-Tuning/original/Practical_9_Mtech.ipynb)

</details>

<details>
<summary><strong>Practical 10 — Perceptron Learning Algorithm</strong> · <code>13 cells</code> · <code>2 plots</code> · <code>0 errors</code></summary>

- **Algorithms & Exercises:** Raw & scaled binary `Perceptron` (*Setosa vs. Rest*), 3-class One-vs-Rest `Perceptron`, from-scratch `ScratchPerceptron` epoch convergence study (*Setosa* vs. *Versicolor*), and 2D hyperplane plot.
- **Verified Outputs:** *Setosa vs. Rest*: `1.0000` Test Acc (`7`–`8` epochs; scratch `0` errors at epoch 3); 3-Class OvR Test `0.8000`; *Versicolor vs. Rest* oscillates (`29`–`41` training errors).
- **Files:** [Executable](./Practical-10-Perceptron-Learning/executable/Practical_10_Executable.ipynb) · Original: [Practical_10_Mtech.ipynb](./Practical-10-Perceptron-Learning/original/Practical_10_Mtech.ipynb)

</details>

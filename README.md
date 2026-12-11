# Machine Learning Laboratory (`03023401PC06`) — Practicals 1–10

Structured, self-contained collection of all **10 Machine Learning Laboratory practicals** for **MTech AI-DS (1st Year, 1st Semester)** aligned with [ML CERTIFICATE_INDEX (1).pdf](./ML%20CERTIFICATE_INDEX%20%281%29.pdf).

Every practical preserves its original submission untouched inside `original/` while providing a clean, offline-safe, end-to-end executed notebook inside `executable/` with theory, mathematical formulas, outputs, embedded plots, and observations.

---

## Repository Structure

```text
PRACTICAL/
├── ML CERTIFICATE_INDEX (1).pdf          # Official lab manual cover, certificate, and experiment index (1–10)
├── README.md                             # Repository documentation and verified practical index
├── requirements.txt                      # Verified Python package versions (Python 3.14.0)
├── Practical-1/
│   ├── original/                         # Untouched original files (Practical_1_Mtech.ipynb)
│   └── executable/                       # Executed, self-contained notebook (Practical_1_Executable.ipynb)
├── Practical-2/
│   ├── original/                         # Practical_2_Mtech.ipynb, ml exp2.ipynb, p2.docx
│   └── executable/                       # Practical_2_Executable.ipynb
...
└── Practical-10/
    ├── original/                         # Practical_10_Mtech.ipynb
    └── executable/                       # Practical_10_Executable.ipynb
```

- **`Practical-X/original/`**: Preserves the original notebooks and supporting documents (`p2.docx`) byte-for-byte without modification.
- **`Practical-X/executable/`**: Contains `Practical_X_Executable.ipynb`, standardized with **Aim**, **Theory & Mathematical Formulas**, **Dataset Descriptions**, **Implementation**, **Output Observations**, and **Conclusion**, executed end-to-end with **0 errors** and **0 internet dependencies**.

---

## Environment Setup

Verified on **Python 3.14.0** (Windows 64-bit) with package versions pinned in [requirements.txt](./requirements.txt):

```powershell
# 1. Create and activate a virtual environment (optional, recommended)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install verified dependencies
pip install -r requirements.txt
```

### Opening or Re-Executing Notebooks

- **Interactive:** Open any `Practical-X/executable/Practical_X_Executable.ipynb` in VS Code or Jupyter (`jupyter notebook` / `jupyter lab`).
- **Headless (Windows):** If executing programmatically with `nbclient`, configure `asyncio.WindowsSelectorEventLoopPolicy()` so ZeroMQ kernel channels do not block on Windows.

---

## Practicals Index & Verified Results

> **Note (Google Colab Links):** No GitHub remote is configured in this workspace yet. Before pushing to GitHub, replace `<GITHUB_USERNAME>/<REPO_NAME>` (and `main` if your default branch differs) in the **Open in Colab** badge URLs below with your GitHub repository path to activate one-click Colab launching.

| # | Official Experiment Title (`ML CERTIFICATE_INDEX`) | Executable Notebook | Open in Colab | Dataset(s) | Core Algorithm(s) / Techniques | Key Verified Results |
| :-: | :--- | :--- | :-: | :--- | :--- | :--- |
| 1 | Basic exercises on Python ML packages (NumPy, Pandas, Matplotlib, Scikit-learn). | [Practical_1_Executable.ipynb](./Practical-1/executable/Practical_1_Executable.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/<GITHUB_USERNAME>/<REPO_NAME>/blob/main/Practical-1/executable/Practical_1_Executable.ipynb) | Inline array & DataFrame; Built-in Iris (`150×4`) | NumPy stats, Pandas `.describe()`, Matplotlib plot, KNN (`k=3`), K-Means (`k=3`), 2D PCA | NumPy `Mean=3.0`, `Std=1.4142`; KNN Test Acc `1.00`; K-Means counts `{0: 39, 1: 50, 2: 61}`; PCA variance `[0.9246, 0.0531]`; **2 plots**, **0 errors** |
| 2 | Compute Covariance, Correlation Matrix for a given dataset. | [Practical_2_Executable.ipynb](./Practical-2/executable/Practical_2_Executable.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/<GITHUB_USERNAME>/<REPO_NAME>/blob/main/Practical-2/executable/Practical_2_Executable.ipynb) | Inline `X/Y` vectors; Student Performance (`5×3`); Built-in Iris (`150×4`) | Sample mean/std, NumPy `cov`/`corrcoef`, Pandas `.cov()`/`.corr()`, scatter plots & Seaborn heatmaps | Pairwise `Cov=0.3625`, `Corr=0.977590`; Student `Corr(Study_Hours, Marks)=0.998011`; Iris `Corr(petal L, petal W)=0.962865`; **4 plots**, **0 errors** |
| 3 | Implement Linear Regression and compute residual error. | [Practical_3/executable/Practical_3_Executable.ipynb](./Practical-3/executable/Practical_3_Executable.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/<GITHUB_USERNAME>/<REPO_NAME>/blob/main/Practical-3/executable/Practical_3_Executable.ipynb) | Inline 5-point sample; Built-in Diabetes (`442×10`) | OLS `LinearRegression`, residual error $e_i = y_i - \hat{y}_i$, RSS, MSE, RMSE, MAE, $R^2$ | Inline `slope=0.60`, `intercept=2.20`, `R²=0.6000`; Diabetes BMI `RMSE=63.73`, `R²=0.2334` vs. 10-feature `RMSE=53.85`, `R²=0.4526`; **3 plots**, **0 errors** |
| 4 | Implement different distance measures (Euclidean, Manhattan, Cosine) on sample datasets. | [Practical-4/executable/Practical_4_Executable.ipynb](./Practical-4/executable/Practical_4_Executable.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/<GITHUB_USERNAME>/<REPO_NAME>/blob/main/Practical-4/executable/Practical_4_Executable.ipynb) | Inline 3D vectors `a, b`; 2D scaled/rotated docs; 6 Iris representatives | From-scratch NumPy & `scipy.spatial.distance` ($L_2$, $L_1$, Cosine), `pdist`/`squareform` heatmaps | `a, b`: Euclidean `5.196152`, Manhattan `9.0`, Cosine `0.025368`; 3× scaled vector Cosine `0.0000`; Iris intra-class clustering verified; **2 plots**, **0 errors** |
| 5 | Implement Decision Tree (ID3) on a dataset and analyze performance. | [Practical-5/executable/Practical_5_Executable.ipynb](./Practical-5/executable/Practical_5_Executable.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/<GITHUB_USERNAME>/<REPO_NAME>/blob/main/Practical-5/executable/Practical_5_Executable.ipynb) | Built-in Iris (`150×4`, stratified 70/30 split) | Entropy & Information Gain verification, `DecisionTreeClassifier(criterion='entropy')`, `max_depth` pruning | Root IG `0.9183` bits (`petal length/width`); Full tree (`depth=6`, `8` leaves): Train `1.0000` / Test `0.8889`; Best pruned `max_depth=3`: Test `0.9333`; **3 plots**, **0 errors** |
| 6 | Implement k-Nearest Neighbors (kNN) and evaluate accuracy. | [Practical-6/executable/Practical_6_Executable.ipynb](./Practical-6/executable/Practical_6_Executable.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/<GITHUB_USERNAME>/<REPO_NAME>/blob/main/Practical-6/executable/Practical_6_Executable.ipynb) | Built-in Iris (`150×4`, stratified 70/30 split) | `KNeighborsClassifier`, `StandardScaler` Pipeline, `k = 1..25` sweep & 5-fold CV, 2D boundary | Raw `k=3` Test `0.9556` vs. Scaled `k=3` Test `0.9111`; Peak Raw Test `0.9778` (`k=5`); Peak Scaled 5-Fold CV `0.9714` (`k=8`) & Scaled Test `0.9556` (`k=9`); **3 plots**, **0 errors** |
| 7 | Perform Feature Reduction using PCA and visualize transformed features. | [Practical-7/executable/Practical_7_Executable.ipynb](./Practical-7/executable/Practical_7_Executable.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/<GITHUB_USERNAME>/<REPO_NAME>/blob/main/Practical-7/executable/Practical_7_Executable.ipynb) | Built-in Iris (`150×4 -> 150×2`) | Unstandardized vs. `StandardScaler` PCA, scree/cumulative variance, loadings, biplot, reconstruction MSE | Unstandardized `PC1+PC2` retains `97.77%` (`MSE=0.025341`); Standardized retains `95.81%` (`MSE=0.041868`); off-diag cov $\le 2.15\times 10^{-14}$; **3 plots**, **0 errors** |
| 8 | Implement Naive Bayes classifier for text classification. | [Practical-8/executable/Practical_8_Executable.ipynb](./Practical-8/executable/Practical_8_Executable.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/<GITHUB_USERNAME>/<REPO_NAME>/blob/main/Practical-8/executable/Practical_8_Executable.ipynb) | Original 4-doc baseline; Curated 40-doc offline sentiment corpus (`28/12` split) | `CountVectorizer` & `TfidfVectorizer` + `MultinomialNB`, $\alpha$-smoothing, log-odds token extraction | Baseline `["I love Python", "I hate errors"]` → `[1, 0]` (`0.7785` / `0.6809`); 40-doc Test Acc `1.0000` (both pipelines); Top tokens `fast (+2.0953)` / `slow (-2.0636)`; **2 plots**, **0 errors** |
| 9 | Implement Support Vector Machine and tune hyperparameters. | [Practical-9/executable/Practical_9_Executable.ipynb](./Practical-9/executable/Practical_9_Executable.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/<GITHUB_USERNAME>/<REPO_NAME>/blob/main/Practical-9/executable/Practical_9_Executable.ipynb) | Built-in Iris (`150×4`, stratified 70/30 split) | Raw vs. `StandardScaler` `SVC`, 5-fold `GridSearchCV` (`linear`, `rbf`, `poly`), 2D support vector plots | Baseline RBF Test `0.9556` raw (`45` SVs) / `0.9333` scaled (`40` SVs); Best CV `0.9905` (`linear, C=100.0`), Test `0.9333` with `9` SVs; **3 plots**, **0 errors** |
| 10 | Implement Perceptron learning algorithm and evaluate performance. | [Practical-10/executable/Practical_10_Executable.ipynb](./Practical-10/executable/Practical_10_Executable.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/<GITHUB_USERNAME>/<REPO_NAME>/blob/main/Practical-10/executable/Practical_10_Executable.ipynb) | Built-in Iris (`150×4`, stratified 70/30 split) | Raw & scaled `Perceptron`, 3-class OvR, from-scratch NumPy `ScratchPerceptron` convergence study | *Setosa vs. Rest*: `1.0000` Test Acc (`7`–`8` epochs; scratch `0` errors at epoch 3); 3-Class OvR Test `0.8000`; *Versicolor vs. Rest* oscillates (`29`–`41` errors); **2 plots**, **0 errors** |

---

## Original Reference Files Preserved

- **Practical 1:** [Practical_1_Mtech.ipynb](./Practical-1/original/Practical_1_Mtech.ipynb)
- **Practical 2:** [Practical_2_Mtech.ipynb](./Practical-2/original/Practical_2_Mtech.ipynb), [ml exp2.ipynb](./Practical-2/original/ml%20exp2.ipynb), [p2.docx](./Practical-2/original/p2.docx)
- **Practical 3:** [Practical_3_Mtech.ipynb](./Practical-3/original/Practical_3_Mtech.ipynb)
- **Practical 4:** [Practical_4_Mtech.ipynb](./Practical-4/original/Practical_4_Mtech.ipynb)
- **Practical 5:** [Practical_5_Mtech.ipynb](./Practical-5/original/Practical_5_Mtech.ipynb)
- **Practical 6:** [Practical_6_Mtech.ipynb](./Practical-6/original/Practical_6_Mtech.ipynb)
- **Practical 7:** [Practical_7_Mtech.ipynb](./Practical-7/original/Practical_7_Mtech.ipynb)
- **Practical 8:** [Practical_8_Mtech.ipynb](./Practical-8/original/Practical_8_Mtech.ipynb)
- **Practical 9:** [Practical_9_Mtech.ipynb](./Practical-9/original/Practical_9_Mtech.ipynb)
- **Practical 10:** [Practical_10_Mtech.ipynb](./Practical-10/original/Practical_10_Mtech.ipynb)

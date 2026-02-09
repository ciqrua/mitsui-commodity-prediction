# MITSUI & CO. Commodity Prediction Challenge

### End-to-End Ranking Pipeline with Time-Series Features

This repository contains an end-to-end solution for the **MITSUI & CO. Commodity Prediction Challenge**.
The problem is formulated as a **daily cross-sectional ranking task** and solved using a
**LambdaRank (LightGBM)** model with time-series lag features.

---

## Key Ideas

- Reformulate the task as **per-day ranking** instead of regression
- Leverage **recent target dynamics** via lagged labels
- Use **time-aware cross-validation** to prevent leakage
- Apply **multi-seed ensembling** for stability
- Include explicit **diagnostic visualizations** to validate correctness

---

## Repository Structure

```text
.
├── src/ # Core feature engineering & training logic
│ ├── utils.py
│ ├── targets.py
│ ├── features.py
│ ├── metrics.py
│ └── init.py
│
├── notebooks/
│ └── MITSUI_CO_End_to_End.ipynb
│
├── outputs/
│ └── submission.csv
│
├── README.md
├── README_ZH.md
└── requirements.txt
```

---

## Data

All data files are provided by the official Kaggle competition:

- `train.csv`
- `train_labels.csv`
- `test.csv`
- `target_pairs.csv`
- `lagged_test_labels/`

No external data sources are used.

---

## Feature Engineering

Each training example corresponds to a `(date, target)` pair.

Feature groups include:

- **Lagged target labels** (`lag_y_1`, `lag_y_2`, …)
- **Target identity** (`target_id`)
- **Market indicators** (volume, open interest, adjusted stock features)

The same lag construction logic is applied consistently to both training and test-time data.

---

## Model & Training

- **Model**: LightGBM LambdaRank
- **Objective**: Direct optimization of ranking quality
- **Label processing**:
  Continuous target values are discretized into relevance levels within each day.
- **Validation**:
  Time-based cross-validation with a temporal gap.
- **Stability**:
  Multi-seed ensemble averaging.

---

## Validation & Diagnostics

To ensure correctness and robustness, the notebook includes:

- **Per-day Spearman Sharpe** for ranking stability
- **Prediction vs. ground truth scatter plots**
- **Gain-based feature importance**

The dominance of recent lag features is expected in time-series ranking settings and does
not indicate data leakage.

---

## How to Run

### Option 1: Run on Kaggle (Recommended)

1. Open the Kaggle notebook.
2. Add the competition dataset as input.
3. Add the custom `src/` code as a separate dataset input.
4. Click **Run All**.

The final submission file will be generated as `outputs/submission.csv`.

---

### Option 2: Run Locally

```bash
pip install -r requirements.txt
```

Place the Kaggle data under:

```bash
data/mitsui-commodity-prediction-challenge/
```

Then run the notebook:

```bash
notebooks/MITSUI_CO_End_to_End.ipynb
```

### Reproducibility

- All randomness is controlled via fixed seeds.
- No future information is used.
- The full pipeline can be executed end-to-end from a clean environment.

import numpy as np
import pandas as pd
def spearman_by_day_sharpe(y_true, y_pred, dates):
    df = pd.DataFrame({"d": dates, "y": y_true, "p": y_pred})
    scores = []
    for d, g in df.groupby("d"):
        ry = g["y"].rank(method="average")
        rp = g["p"].rank(method="average")
        c = np.corrcoef(ry.values, rp.values)[0, 1]
        if np.isfinite(c):
            scores.append(c)
    if len(scores) == 0:
        return 0.0
    scores = np.array(scores, dtype=float)
    return float(scores.mean() / (scores.std(ddof=0) + 1e-12))

def time_folds(unique_dates, n_splits=5, gap=1):
    uniq = np.array(sorted(unique_dates))
    n = len(uniq)
    fold_sizes = np.full(n_splits, n // n_splits, dtype=int)
    fold_sizes[: n % n_splits] += 1
    starts = np.cumsum(np.r_[0, fold_sizes[:-1]])
    ends = starts + fold_sizes
    for i in range(n_splits):
        val_dates = uniq[starts[i]:ends[i]]
        train_end = starts[i] - gap
        if train_end <= 0:
            continue
        train_dates = uniq[:train_end]
        yield train_dates, val_dates

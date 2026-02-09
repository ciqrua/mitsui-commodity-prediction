import os
import pandas as pd

from src.targets import melt_targets
from src.utils import clean_columns, detect_date_col

def make_train_lags(train_labels_df: pd.DataFrame, date_col: str, max_lag: int = 20):
    long, target_cols = melt_targets(train_labels_df, date_col)
    long = long.sort_values(["target_id", date_col])

    out = long[[date_col, "target", "target_id", "y"]].copy()
    for k in range(1, max_lag + 1):
        out[f"lag_y_{k}"] = long.groupby("target_id")["y"].shift(k).values

    return out, target_cols


def load_lag_files(lag_files, date_col: str, target_cols):
    frames = []
    for path in lag_files:
        if not os.path.exists(path):
            print(f"[WARN] lag file not found: {path}")
            continue
        df = clean_columns(pd.read_csv(path))
        # ensure date col exists (sometimes same as train/test)
        if date_col not in df.columns:
            df = df.rename(columns={detect_date_col(df): date_col})
        keep_cols = [date_col] + [c for c in target_cols if c in df.columns]
        df = df[keep_cols]

        # parse lag k from filename
        base = os.path.basename(path)
        k = None
        for kk in range(1, 21):
            if f"lag_{kk}" in base:
                k = kk
                break
        if k is None:
            try:
                k = int(base.split("_")[-1].split(".")[0])
            except:
                k = len(frames) + 1

        long, _ = melt_targets(df, date_col)
        long = long.rename(columns={"y": f"lag_y_{k}"})
        frames.append(long[[date_col, "target", "target_id", f"lag_y_{k}"]])

    if not frames:
        return None

    out = frames[0]
    for f in frames[1:]:
        out = out.merge(f, on=[date_col, "target", "target_id"], how="outer")
    return out
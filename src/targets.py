import pandas as pd
from src.utils import clean_columns, detect_date_col

def melt_targets(labels_df: pd.DataFrame, date_col: str):
    target_cols = [c for c in labels_df.columns if c != date_col]
    long = labels_df.melt(
        id_vars=[date_col],
        value_vars=target_cols,
        var_name="target",
        value_name="y"
    )
    long["target_id"] = long["target"].str.replace("target_", "", regex=False).astype(int)
    return long, target_cols

def attach_target_table(feat_df: pd.DataFrame, target_cols):
    t = pd.DataFrame({"target": target_cols})
    t["target_id"] = t["target"].str.replace("target_", "", regex=False).astype(int)

    feat_df = feat_df.copy()
    feat_df["_k"] = 1
    t["_k"] = 1
    out = feat_df.merge(t, on="_k", how="left").drop(columns="_k")
    return out
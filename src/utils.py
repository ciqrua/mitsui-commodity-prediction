import pandas as pd
def clean_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    return df

def detect_date_col(df: pd.DataFrame) -> str:
    # Common possibilities; your screenshot shows date_id
    candidates = ["date_id", "date", "time_id", "day", "dt"]
    for c in candidates:
        if c in df.columns:
            return c
    return df.columns[0]

def ensure_column(df: pd.DataFrame, wanted: str) -> pd.DataFrame:
    """
    Ensure df has a column named exactly `wanted`, case/space-insensitive.
    """
    df = clean_columns(df)
    lower_map = {c.lower(): c for c in df.columns}
    if wanted.lower() not in lower_map:
        raise ValueError(f"Expected column '{wanted}'. Got columns={df.columns.tolist()}")
    return df.rename(columns={lower_map[wanted.lower()]: wanted})

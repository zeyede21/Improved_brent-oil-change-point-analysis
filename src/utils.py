# src/utils.py
import pandas as pd
import numpy as np

def load_events(path="../data/processed/events.csv") -> pd.DataFrame:
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip().str.lower()
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    return df.dropna(subset=["date"]).sort_values("date").reset_index(drop=True)

def nearest_event(event_df: pd.DataFrame, target_date: pd.Timestamp, within_days: int = 30):
    diffs = (event_df["date"] - target_date).abs()
    idx = diffs.idxmin()
    nearest = event_df.loc[idx]
    if diffs.loc[idx].days <= within_days:
        return nearest
    return None

def quantify_shift(df_returns: pd.DataFrame, tau_idx: int, window: int = 60) -> dict:
    """
    Compute mean of returns in a window before/after tau for interpretability (original space).
    """
    lo = max(0, tau_idx - window)
    hi = min(len(df_returns)-1, tau_idx + window)
    before = df_returns.iloc[lo:tau_idx]["log_return"].mean()
    after = df_returns.iloc[tau_idx+1:hi]["log_return"].mean()
    pct_change = (np.exp(after) - np.exp(before)) * 100.0  # rough daily effect %
    return {
        "mean_before": float(before),
        "mean_after": float(after),
        "approx_daily_pct_change": float(pct_change)
    }

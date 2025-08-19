# src/change_point_model.py
# Single-change-point Bayesian model for Brent log-returns (PyMC3)
import os
import json
from dataclasses import dataclass
from typing import Tuple, Dict, Optional

import numpy as np
import pandas as pd
import pymc as pm
import arviz as az
import aesara.tensor as at   # since you have aesara 2.8.7



# --------- Data Prep ---------
def compute_log_returns(df: pd.DataFrame) -> pd.DataFrame:
    """Adds log_return column to a Date/Price dataframe and drops first NA."""
    out = df.copy()
    out['log_return'] = np.log(out['Price'] / out['Price'].shift(1))
    return out.dropna(subset=['log_return']).reset_index(drop=True)


def standardize_series(x: np.ndarray) -> Tuple[np.ndarray, float, float]:
    """z-score standardization: returns (z, mean, std)."""
    mu = np.nanmean(x)
    sd = np.nanstd(x, ddof=1)
    z = (x - mu) / (sd if sd > 0 else 1.0)
    return z, mu, sd


def destandardize(mu_std: float, base_mu: float, base_sd: float) -> float:
    """Convert standardized mean back to original scale."""
    return mu_std * base_sd + base_mu


@dataclass
class CPResults:
    tau_index_map: Dict[str, int]
    tau_date_map: Dict[str, str]
    mu1_mean_std: float
    mu2_mean_std: float
    sigma_mean_std: float
    prob_mu2_gt_mu1: float
    delta_mu_std: float


# --------- Model ---------
def fit_single_cp_model(
    returns_std: np.ndarray,
    draws: int = 2000,
    tune: int = 1000,
    target_accept: float = 0.9,
    random_seed: int = 42,
    cores: int = 1
):
    """
    PyMC3 single change-point model:
      tau ~ DiscreteUniform(0, N-1)
      mu1, mu2 ~ Normal(0, 1)
      sigma ~ HalfNormal(1)
      y_t ~ Normal( mu1 if t<=tau else mu2, sigma )
    """
    n = len(returns_std)
    idx = np.arange(n)

    with pm.Model() as model:
        tau = pm.DiscreteUniform("tau", lower=0, upper=n-1)
        mu1 = pm.Normal("mu1", mu=0.0, sigma=1.0)
        mu2 = pm.Normal("mu2", mu=0.0, sigma=1.0)
        sigma = pm.HalfNormal("sigma", sigma=1.0)

        mu = pm.Deterministic(
            "mu",
            at.switch(at.le(idx, tau), mu1, mu2)
        )

        y = pm.Normal("y", mu=mu, sigma=sigma, observed=returns_std)

        trace = pm.sample(
            draws=draws,
            tune=tune,
            target_accept=target_accept,
            random_seed=random_seed,
            cores=cores,
            return_inferencedata=True
        )

    return model, trace


# --------- Summaries & Export ---------
def summarize_cp_results(
    trace: az.InferenceData,
    dates: pd.Series
) -> Tuple[CPResults, pd.DataFrame]:
    """
    Summarize posterior for tau, mu1, mu2, sigma and map tau to dates.
    Returns a dataclass + a tidy dataframe for saving/plotting.
    """
    posterior = trace.posterior

    # tau posterior (integer); choose the mode as the most likely change point
    tau_samples = posterior["tau"].values.flatten().astype(int)
    # mode:
    tau_mode = int(pd.Series(tau_samples).mode().iloc[0])
    # 95% HDI for tau
    tau_hdi_low, tau_hdi_high = az.hdi(tau_samples, hdi_prob=0.95)

    # Means in standardized space
    mu1_samples = posterior["mu1"].values.flatten()
    mu2_samples = posterior["mu2"].values.flatten()
    sigma_samples = posterior["sigma"].values.flatten()

    prob_mu2_gt_mu1 = float((mu2_samples > mu1_samples).mean())
    delta_mu_samples = mu2_samples - mu1_samples

    # Build a small dataframe
    out = pd.DataFrame({
        "metric": [
            "tau_mode_index", "tau_hdi_low_index", "tau_hdi_high_index",
            "prob_mu2_gt_mu1", "delta_mu_std_mean", "mu1_std_mean", "mu2_std_mean", "sigma_std_mean"
        ],
        "value": [
            tau_mode,
            int(np.floor(tau_hdi_low)),
            int(np.ceil(tau_hdi_high)),
            prob_mu2_gt_mu1,
            float(delta_mu_samples.mean()),
            float(mu1_samples.mean()),
            float(mu2_samples.mean()),
            float(sigma_samples.mean())
        ],
        "date": [
            dates.iloc[tau_mode].strftime("%Y-%m-%d"),
            dates.iloc[int(np.clip(np.floor(tau_hdi_low), 0, len(dates)-1))].strftime("%Y-%m-%d"),
            dates.iloc[int(np.clip(np.ceil(tau_hdi_high), 0, len(dates)-1))].strftime("%Y-%m-%d"),
            "", "", "", "", ""
        ]
    })

    results = CPResults(
        tau_index_map={
            "mode": tau_mode,
            "hdi_low": int(np.floor(tau_hdi_low)),
            "hdi_high": int(np.ceil(tau_hdi_high)),
        },
        tau_date_map={
            "mode": dates.iloc[tau_mode].strftime("%Y-%m-%d"),
            "hdi_low": dates.iloc[int(np.clip(np.floor(tau_hdi_low), 0, len(dates)-1))].strftime("%Y-%m-%d"),
            "hdi_high": dates.iloc[int(np.clip(np.ceil(tau_hdi_high), 0, len(dates)-1))].strftime("%Y-%m-%d"),
        },
        mu1_mean_std=float(mu1_samples.mean()),
        mu2_mean_std=float(mu2_samples.mean()),
        sigma_mean_std=float(sigma_samples.mean()),
        prob_mu2_gt_mu1=prob_mu2_gt_mu1,
        delta_mu_std=float(delta_mu_samples.mean())
    )

    return results, out


def save_cp_outputs(
    summary_df: pd.DataFrame,
    results: CPResults,
    out_dir: str = "../data/processed",
    basename: str = "change_points_single"
) -> Tuple[str, str]:
    """Save CSV + JSON summaries."""
    os.makedirs(out_dir, exist_ok=True)
    csv_path = os.path.join(out_dir, f"{basename}.csv")
    json_path = os.path.join(out_dir, f"{basename}.json")

    summary_df.to_csv(csv_path, index=False)
    with open(json_path, "w") as f:
        json.dump({
            "tau_index": results.tau_index_map,
            "tau_date": results.tau_date_map,
            "mu1_mean_std": results.mu1_mean_std,
            "mu2_mean_std": results.mu2_mean_std,
            "sigma_mean_std": results.sigma_mean_std,
            "prob_mu2_gt_mu1": results.prob_mu2_gt_mu1,
            "delta_mu_std": results.delta_mu_std
        }, f, indent=2)

    return csv_path, json_path


# --------- Convenience Runner ---------
def run_single_cp_pipeline(
    price_csv="../data/raw/brent_oil.csv",
    out_dir="../data/processed",
    draws=2000,
    tune=1000,
    target_accept=0.9,
    cores=1
) -> Dict[str, str]:
    """
    Complete pipeline:
      - load prices
      - compute log returns
      - standardize
      - fit PyMC3 CP model
      - save summaries
    Returns file paths.
    """
    # Load
    df = pd.read_csv(price_csv)
    cols = [c.lower().strip() for c in df.columns]
    df.columns = cols
    assert "date" in cols and "price" in cols, "CSV must contain 'Date' and 'Price' columns."

    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)

    # Prepare returns
    df = compute_log_returns(df)
    returns = df["log_return"].values
    returns_std, base_mu, base_sd = standardize_series(returns)

    # Fit
    model, trace = fit_single_cp_model(
        returns_std,
        draws=draws,
        tune=tune,
        target_accept=target_accept,
        cores=cores
    )

    # Summaries
    results, summary_df = summarize_cp_results(trace, df["date"])

    # Save
    csv_path, json_path = save_cp_outputs(summary_df, results, out_dir)

    # Optional: also save ArviZ netcdf for later
    idata_path = os.path.join(out_dir, "change_points_single_idata.nc")
    az.to_netcdf(trace, idata_path)

    return {
        "summary_csv": csv_path,
        "summary_json": json_path,
        "idata_netcdf": idata_path
    }


if __name__ == "__main__":
    paths = run_single_cp_pipeline()
    print("Saved:", paths)

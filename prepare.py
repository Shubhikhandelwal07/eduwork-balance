"""Rebuild the public rate table from a private CSV."""

from pathlib import Path
import sys
import pandas as pd


def summarise(path):
    data = pd.read_csv(
        path,
        usecols=[
            "gig_type",
            "experience_level",
            "market_rate_per_hour",
            "demand_score",
            "competition_level",
        ],
    )
    rates = data["market_rate_per_hour"]
    if data.isna().any().any() or not rates.between(1, 100000).all():
        raise ValueError("Check missing categories and hourly rates.")
    groups = data.groupby(["gig_type", "experience_level"]).market_rate_per_hour
    summary = groups.agg(
        rows="size",
        median="median",
        low=lambda x: x.quantile(0.25),
        high=lambda x: x.quantile(0.75),
    ).reset_index()
    stats = (
        data.groupby(["gig_type", "experience_level"])
        .agg(demand=("demand_score", "mean"), competition=("competition_level", "mean"))
        .round(4)
        .reset_index()
    )
    return summary.merge(stats, on=["gig_type", "experience_level"])


if __name__ == "__main__":
    summarise(sys.argv[1]).to_csv(Path(__file__).with_name("rates.csv"), index=False)

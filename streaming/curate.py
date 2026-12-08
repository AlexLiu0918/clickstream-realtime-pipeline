from __future__ import annotations

import pandas as pd


def curate_metrics(cleaned: pd.DataFrame) -> dict[str, pd.DataFrame]:
    df = cleaned.copy()
    df["window_start"] = pd.to_datetime(df["event_time"], utc=True).dt.floor("min")

    funnel = (
        df.groupby(["window_start", "event_type"], as_index=False)
        .agg(events=("event_id", "nunique"), revenue=("amount", "sum"))
    )
    device_country = (
        df.groupby(["window_start", "device", "country"], as_index=False)
        .agg(events=("event_id", "nunique"), revenue=("amount", "sum"))
    )
    return {"funnel": funnel, "device_country": device_country}

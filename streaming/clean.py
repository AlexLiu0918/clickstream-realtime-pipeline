from __future__ import annotations

import pandas as pd

VALID_EVENTS = {"page_view", "click", "add_to_cart", "purchase"}


def clean_events(raw: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    df = raw.copy()
    df["event_type"] = df["event_type"].astype(str).str.strip().str.lower()
    df["country"] = df["country"].astype(str).str.upper().str.strip()
    df["device"] = df["device"].astype(str).str.lower().str.strip()
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0.0)
    df["event_time"] = pd.to_datetime(df["event_time"], errors="coerce", utc=True)

    bad = (
        df["event_id"].isna()
        | df["session_id"].isna()
        | df["event_time"].isna()
        | ~df["event_type"].isin(VALID_EVENTS)
        | ((df["event_type"] == "purchase") & (df["amount"] <= 0))
    )
    dlq = df.loc[bad].copy()
    dlq["dlq_reason"] = "invalid_schema_or_amount"
    cleaned = df.loc[~bad].drop_duplicates(subset=["event_id"], keep="last")
    return cleaned, dlq

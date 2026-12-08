from __future__ import annotations

from pathlib import Path

import pandas as pd

from streaming.clean import clean_events
from streaming.curate import curate_metrics

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "sample" / "clickstream.csv"
SILVER = ROOT / "data" / "silver" / "events_cleaned.parquet"
DLQ = ROOT / "data" / "dlq" / "events_dlq.parquet"
GOLD = ROOT / "data" / "gold"


def main() -> None:
    raw = pd.read_csv(RAW)
    cleaned, dlq = clean_events(raw)
    gold = curate_metrics(cleaned)

    SILVER.parent.mkdir(parents=True, exist_ok=True)
    DLQ.parent.mkdir(parents=True, exist_ok=True)
    GOLD.mkdir(parents=True, exist_ok=True)

    cleaned.to_parquet(SILVER, index=False)
    dlq.to_parquet(DLQ, index=False)
    for name, table in gold.items():
        table.to_parquet(GOLD / f"{name}.parquet", index=False)

    print(
        f"Cleaned {len(cleaned)} events, DLQ {len(dlq)}, "
        f"gold tables {', '.join(gold)}."
    )


if __name__ == "__main__":
    main()

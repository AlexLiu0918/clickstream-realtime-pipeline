import pandas as pd

from streaming.clean import clean_events
from streaming.curate import curate_metrics


def test_clean_routes_invalid_to_dlq_and_dedupes():
    raw = pd.read_csv("data/sample/clickstream.csv")
    cleaned, dlq = clean_events(raw)
    assert cleaned["event_id"].is_unique
    assert set(cleaned["event_type"]) <= {"page_view", "click", "add_to_cart", "purchase"}
    assert len(dlq) >= 2


def test_curate_builds_funnel_and_device_country():
    raw = pd.read_csv("data/sample/clickstream.csv")
    cleaned, _ = clean_events(raw)
    gold = curate_metrics(cleaned)
    assert not gold["funnel"].empty
    assert {"device", "country"} <= set(gold["device_country"].columns)

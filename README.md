# Clickstream Realtime Pipeline

A Kafka-style + Spark Structured Streaming demo that processes live e-commerce events through **raw → cleaned → curated**, writes curated metrics to Parquet (Delta-style gold) and shows funnel / device stats.

## Architecture

```text
Producer ──► clickstream.raw ──► clean ──► clickstream.cleaned ──► curate ──► gold Parquet
                     │                              │
                     └──► clickstream.dlq           └──► silver events
```

| Stage | Sink | What happens |
|---|---|---|
| Raw | `events_raw` | page_view / click / add_to_cart / purchase |
| Clean | silver + DLQ | schema validation, null checks, normalisation |
| Curate | gold metrics | 1-minute windows, funnel, device × country |

## Quick start

```bash
pip install -r requirements.txt
python -m streaming.run
pytest
```

Outputs land in `data/silver/`, `data/gold/`, and `data/dlq/`.

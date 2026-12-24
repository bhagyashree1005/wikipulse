# WikiPulse
### Real-Time Lakehouse for Wikipedia Edits

A production-style streaming data platform that ingests live Wikipedia edits, processes them with Spark Structured Streaming, and stores them in a Delta Lake medallion architecture.

## Architecture
Wikipedia EventStream -> Kafka -> Spark Structured Streaming -> Bronze (Delta) -> Silver (cleaned, deduped) -> Gold (aggregations) -> Dashboard

## Tech Stack
Python, Apache Kafka, PySpark, Delta Lake, Docker, SQL

## Key Engineering Problems Solved
- Late and out-of-order events using watermarks
- Exactly-once processing with Kafka offsets and Delta Lake transactions
- Deduplication on event ID in Silver layer
- Schema evolution handling for Wikipedia events
- Data quality checks: nulls, invalid timestamps, bot vs human edits

## Layers
- **Bronze:** Raw events, append-only, partitioned by date
- **Silver:** Cleaned, typed, deduplicated events
- **Gold:** Edits per minute, top editors, top pages, bot activity, language trends

## Status
🚧 In Progress - Building ingestion and Bronze layer

## Author
Bhagyashree Gore | Data Engineer

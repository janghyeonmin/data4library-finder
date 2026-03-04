---
name: call-kafka-syntax
description: Manages the high-volume dispatch of linguistic analysis requests to the Kafka-based syntax engine, ensuring pipeline stability through controlled throughput.
---

# Distributed Analysis Dispatcher

This skill orchestrates the asynchronous transfer of scripture data from the local repository to the distributed processing pipeline via the API gateway.

## When to use this skill
- **Batch Analysis Dispatch**: When initiating syntactic analysis for a large set of scripture records listed in a master metadata ledger.
- **Pipeline Throughput Management**: To maintain an optimal request rhythm, preventing resource contention in the Kafka ingestion layer.

## How to use it
The dispatcher maps ledger entries to API payloads and manages the request lifecycle with programmatic throttling.

### Execution Procedure
1. **Endpoint Audit**: Validate gateway responsiveness and ledger integrity.
2. **Throttled Transmission**: Sequentially dispatch records with established wait intervals.
3. **Transaction Logging**: Record all ingestion events for failure recovery and telemetry.

### Technical Asset
- **Main Script**: `scripts/api_caller.py` (Handles REST payloads and async lifecycle).

### Integrity Checklist
- [ ] Does the gateway return a 200 OK status for each record?
- [ ] Is the throttling interval preventing rate-limiting errors?
- [ ] Are all events recorded in the execution logs?

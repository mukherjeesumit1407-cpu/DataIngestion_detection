# AI Data Platform Monitoring

Multi-agent system that monitors ingestion pipelines.

Detects
- Missing partitions
- Data freshness issues
- Volume anomalies
- Pipeline failures

Features
- LangGraph DAG agents
- LLM root cause analysis
- Self healing pipelines
- Observability dashboards

Architecture

EventBridge → SQS → Agents → RCA → Remediation

Run locally

docker compose up --build

# Architecture
SQS Job
   ↓
Orchestrator
   ↓
LangGraph DAG
   ↓
Partition Agent
Freshness Agent
Volume Agent
   ↓
RCA Agent
   ↓
LLM Reasoning
   ↓
Remediation Agent

# What the Orchestrator Adds
1. Job validation
Prevents bad events from breaking workflows.
2. Metadata enrichment
Adds:
priority
timestamps
retry count
3. Observability
Tracks:
jobs processed
execution latency
failures
Using metrics compatible with Prometheus and dashboards in Grafana.
4. Failure handling
Automatic retries before escalation.
5. Incident alerts
Notifies Slack when failures occur.
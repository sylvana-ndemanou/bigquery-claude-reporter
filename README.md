# bigquery-claude-reporter

A CLI tool that queries Chicago taxi trip data from BigQuery, then passes the aggregated statistics to Claude to generate a concise business report — all displayed in the terminal.

## What it does

1. Runs a SQL query against the public `bigquery-public-data.chicago_taxi_trips.taxi_trips` dataset (scoped to 2023).
2. Computes: total trip count, average fare, average trip duration, and the top 5 pickup areas by volume.
3. Sends those numbers to `claude-sonnet-4-6` with a business analyst prompt.
4. Prints a formatted stats table and the generated report to stdout using Rich.

## Why I built it

To explore the combination of BigQuery's public datasets and the Anthropic API as a lightweight data-to-narrative pipeline — no dashboards, no notebooks, just a single command that goes from raw data to readable analysis.

## Tech stack

| Component | Library |
|---|---|
| BigQuery client | `google-cloud-bigquery` |
| LLM | `anthropic` (Claude Sonnet 4.6) |
| Terminal UI | `rich` |
| Config | `python-dotenv` |

## Prerequisites

- Python 3.10+
- A GCP project with BigQuery API enabled and Application Default Credentials configured (`gcloud auth application-default login`)
- An Anthropic API key

## Local setup

```bash
git clone https://github.com/your-username/bigquery-claude-reporter.git
cd bigquery-claude-reporter

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

Create a `.env` file at the project root:

```
ANTHROPIC_API_KEY=sk-ant-...
```

Run:

```bash
python main.py
```

## Sample output

```
╭────────────────────────────────────────╮
│   Chicago Taxi Trips — 2023            │
├─────────────────────┬──────────────────┤
│ Metric              │ Value            │
├─────────────────────┼──────────────────┤
│ Total Trips         │ 4,823,017        │
│ Average Fare        │ $14.32           │
│ Avg Duration        │ 18.7 min         │
╰─────────────────────┴──────────────────╯

 Top Pickup Areas
 Area   Trips
 ─────────────────
 8      612,445
 32     489,201
 76     401,833
 28     388,102
 24     271,990

╭─────────────────── Claude Business Report ───────────────────╮
│                                                               │
│  The Chicago taxi market logged nearly 4.8 million trips in  │
│  2023, with an average fare of $14.32 and a typical ride     │
│  lasting under 20 minutes. Demand is heavily concentrated in │
│  a small number of community areas — the top five account    │
│  for roughly 35% of all volume...                            │
│                                                               │
╰───────────────────────────────────────────────────────────────╯
```

## Project structure

```
.
├── main.py              # Entry point: orchestrates query → report → display
├── requirements.txt
└── src/
    ├── bq_client.py     # BigQuery query and result parsing
    ├── claude_client.py # Anthropic API call and prompt
    └── report.py        # Rich terminal rendering
```

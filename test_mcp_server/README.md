# Annual Balance Sheets MCP Server

A Python MCP server that reads `annual-balance-sheets-2007-2025-provisional.csv`
from this directory and exposes tools for finding and summarizing its data.

## Setup

Install [uv](https://docs.astral.sh/uv/), then run from this directory:

```powershell
uv sync
```

In VS Code, open this repository as the workspace and start the
`annual-balance-sheets` server from `.vscode/mcp.json`. The configuration runs
`uv run server.py` in this directory.

## Available tools

- `csv_metadata`: list the CSV's columns, periods, sectors, and row count.
- `query_csv`: filter rows by period, sector, descriptor, or free-text search.
- `unique_values`: list distinct values from a column.
- `aggregate_values`: sum the `Values` column, optionally grouped by a column.

The server reads the CSV when a tool is called, so replacing the CSV does not
require changing Python code.

import csv
from pathlib import Path
from typing import Optional

from mcp.server.fastmcp import FastMCP


CSV_PATH = Path(__file__).with_name(
    "annual-balance-sheets-2007-2025-provisional.csv"
)
mcp = FastMCP("annual-balance-sheets")


def load_rows() -> list[dict[str, str]]:
    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as csv_file:
        return list(csv.DictReader(csv_file))


def filter_sector(
    rows: list[dict[str, str]], sector: str
) -> list[dict[str, str]]:
    sector_key = sector.strip().casefold()
    exact = [
        row
        for row in rows
        if row["Inst_sector"].strip().casefold() == sector_key
    ]
    if exact:
        return exact
    return [
        row
        for row in rows
        if sector_key in row["Inst_sector"].casefold()
    ]


@mcp.tool()
def csv_metadata() -> dict:
    """Describe the adjacent CSV file and its available columns."""
    rows = load_rows()
    columns = list(rows[0]) if rows else []
    return {
        "file": CSV_PATH.name,
        "row_count": len(rows),
        "columns": columns,
        "periods": sorted({row["Period"] for row in rows}) if rows else [],
        "sectors": sorted({row["Inst_sector"] for row in rows}) if rows else [],
    }


@mcp.tool()
def query_csv(
    period: Optional[str] = None,
    sector: Optional[str] = None,
    descriptor: Optional[str] = None,
    search: Optional[str] = None,
    limit: int = 100,
    offset: int = 0,
) -> dict:
    """Query CSV rows using exact period/sector/descriptor filters or free text."""
    if limit < 1:
        raise ValueError("limit must be at least 1")
    if limit > 500:
        raise ValueError("limit cannot exceed 500")
    if offset < 0:
        raise ValueError("offset cannot be negative")

    rows = load_rows()
    if period:
        rows = [row for row in rows if row["Period"] == period]
    if sector:
        rows = filter_sector(rows, sector)
    if descriptor:
        descriptor_key = descriptor.casefold()
        rows = [
            row
            for row in rows
            if descriptor_key in row["Descriptor"].casefold()
        ]
    if search:
        search_key = search.casefold()
        rows = [
            row
            for row in rows
            if any(search_key in value.casefold() for value in row.values())
        ]

    return {
        "total_matches": len(rows),
        "offset": offset,
        "limit": limit,
        "rows": rows[offset : offset + limit],
    }


@mcp.tool()
def unique_values(column: str, limit: int = 100) -> dict:
    """List distinct values from a CSV column."""
    rows = load_rows()
    if not rows:
        return {"column": column, "values": [], "total": 0}
    if column not in rows[0]:
        raise ValueError(
            f"Unknown column '{column}'. Available columns: {', '.join(rows[0])}"
        )
    if limit < 1:
        raise ValueError("limit must be at least 1")

    values = sorted({row[column] for row in rows})
    return {
        "column": column,
        "total": len(values),
        "values": values[:limit],
    }


@mcp.tool()
def aggregate_values(
    group_by: str,
    period: Optional[str] = None,
    sector: Optional[str] = None,
    descriptor: Optional[str] = None,
) -> dict:
    """Sum the Values column, grouped by a CSV column."""
    rows = load_rows()
    if not rows:
        return {"group_by": group_by, "groups": []}
    if group_by not in rows[0]:
        raise ValueError(
            f"Unknown column '{group_by}'. Available columns: {', '.join(rows[0])}"
        )

    if period:
        rows = [row for row in rows if row["Period"] == period]
    if sector:
        rows = filter_sector(rows, sector)
    if descriptor:
        descriptor_key = descriptor.casefold()
        rows = [
            row
            for row in rows
            if descriptor_key in row["Descriptor"].casefold()
        ]

    totals: dict[str, float] = {}
    for row in rows:
        try:
            value = float(row["Values"])
        except (TypeError, ValueError):
            continue
        key = row[group_by]
        totals[key] = totals.get(key, 0) + value

    groups = [
        {"name": key, "value": value}
        for key, value in sorted(totals.items())
    ]
    return {"group_by": group_by, "groups": groups}


@mcp.resource("csv://metadata")
def csv_metadata_resource() -> str:
    """Return metadata about the adjacent annual balance sheets CSV."""
    return repr(csv_metadata())


if __name__ == "__main__":
    mcp.run(transport="stdio")

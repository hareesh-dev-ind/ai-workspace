import argparse
from pathlib import Path
import re
import sys

import pandas as pd


WORKSPACE_DIR = Path(__file__).resolve().parent
DEFAULT_CSV = (
    WORKSPACE_DIR
    / "downloads"
    / "trending_IN_1d_20261230-2033.csv"
)
MINIMUM_PER_CATEGORY = 5

CATEGORY_RULES = [
    (
        "Sports",
        re.compile(
            r"\b(vs|cricket|wtc|trophy|scorecard|football|chess|"
            r"sydney thunder|perth scorchers|man city|brighton|neymar|"
            r"djokovic|yuvraj singh)\b|"
            r"\u0915\u094d\u0930\u093f\u0915\u0947\u091f|"
            r"\u0930\u093f\u0902\u0915\u0942\s+\u0938\u093f\u0902\u0939|"
            r"\u0935\u093f\u091c\u092f\s+\u0939\u091c\u093e\u0930\u0947|"
            r"\u09af\u09c1\u09ac\u09b0\u09be\u099c\s+\u09b8\u09bf\u0982",
            re.IGNORECASE,
        ),
    ),
    (
        "Government, education & public services",
        re.compile(
            r"\b(jee|ntpc|rrb|pariksha|ppc|professor|school|holiday|"
            r"yojana|pension|kisan|cm kamal|government|railway|police|"
            r"court|internship|exam|result|registration|scheme|allowance)\b|"
            r"\u092f\u094b\u091c\u0928\u093e|"
            r"\u0905\u091f\u0932\s+\u092a\u0947\u0902\u0936\u0928|"
            r"\u092a\u0947\u0902\u0936\u0928|"
            r"\u092e\u0939\u093e\u0917\u093e\u0908\s+\u092d\u0924\u094d\u0924\u093e",
            re.IGNORECASE,
        ),
    ),
    (
        "Markets, business & jobs",
        re.compile(
            r"\b(share|stock|price|market|bank|investment|salary|buyout|"
            r"finance|loan|debt|trillion|business|company)\b|"
            r"\u0938\u094d\u091f\u0949\u0915|"
            r"\u0915\u0930\u094d\u091c|"
            r"\u0917\u0941\u0902\u0924\u0935\u0923\u0942\u0915|"
            r"\u092f\u0947\u0938\s+\u092c\u0948\u0902\u0915",
            re.IGNORECASE,
        ),
    ),
    (
        "Technology",
        re.compile(
            r"\b(coloros|iphone|samsung|meta glasses|extension|android|"
            r"software|starlink|microsoft)\b|"
            r"\u0906\u0908\u092b\u093c\u094b\u0928|"
            r"\u0938\u0948\u092e\u0938\u0902\u0917\s+\u0917\u0948\u0932\u0947\u0915\u094d\u0938\u0940|"
            r"\u0938\u094d\u091f\u093e\u0930\u0932\u093f\u0902\u0915",
            re.IGNORECASE,
        ),
    ),
    (
        "Entertainment & media",
        re.compile(
            r"\b(movie|film|cinema|singer|music|actor|actress|celebrity|"
            r"werwulf|kaaka|arijit singh|selvaraghavan|premalu|ivana|"
            r"jumanji|gta vi|shahrukh|dulquer salmaan|dhurandhar|"
            r"nakhrewaalii|starlink)\b|"
            r"\u0915\u094c\u0928\s+\u092c\u0928\u0947\u0917\u093e\s+\u0915\u0930\u094b\u0921\u093c\u092a\u0924\u093f",
            re.IGNORECASE,
        ),
    ),
    (
        "Weather & environment",
        re.compile(
            r"\b(weather|temperature|rain|hail|storm|forecast|climate|"
            r"monsoon|snow|meteor shower)\b|"
            r"\u0913\u0932\u093e\u0935\u0943\u0937\u094d\u091f\u093f|"
            r"\u0aae\u0abe\u0ab5\u0aa0\u0ac1\u0a82",
            re.IGNORECASE,
        ),
    ),
]


def infer_category(text: str) -> str:
    for category, pattern in CATEGORY_RULES:
        if pattern.search(text):
            return category
    return "Other / unclassified"


def parse_volume_floor(volume: pd.Series) -> pd.Series:
    parts = volume.astype(str).str.extract(
        r"^\s*(\d+(?:\.\d+)?)\s*([KkMm]?)\s*\+?\s*$"
    )
    base = pd.to_numeric(parts[0], errors="coerce")
    multiplier = parts[1].str.upper().map({"": 1, "K": 1_000, "M": 1_000_000})
    return base * multiplier


def parse_started(started: pd.Series) -> pd.Series:
    normalized = (
        started.astype(str)
        .str.replace("\u202f", " ", regex=False)
        .str.replace(r" UTC[+-]\d{1,2}:\d{2}$", "", regex=True)
    )
    return pd.to_datetime(
        normalized,
        format="%B %d, %Y at %I:%M:%S %p",
        errors="coerce",
    )


def load_and_group(csv_path: Path) -> tuple[pd.DataFrame, bool]:
    if not csv_path.is_file():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    data = pd.read_csv(csv_path)
    required = {"Trends", "Search volume"}
    missing = required.difference(data.columns)
    if missing:
        raise ValueError(f"CSV is missing required columns: {', '.join(sorted(missing))}")

    category_column = next(
        (column for column in data.columns if column.strip().casefold() == "category"),
        None,
    )
    has_category_column = category_column is not None

    if has_category_column:
        data["Category"] = (
            data[category_column].fillna("Uncategorized").astype(str).str.strip()
        )
        data.loc[data["Category"].eq(""), "Category"] = "Uncategorized"
    else:
        detail = data.get("Trend breakdown", pd.Series("", index=data.index)).fillna("")
        combined = data["Trends"].fillna("").astype(str) + " " + detail.astype(str)
        data["Category"] = combined.map(infer_category)

    if "Ended" in data.columns:
        data = data[data["Ended"].isna()].copy()

    if data.empty:
        raise ValueError("The CSV contains no active trends to report.")

    data["Volume floor"] = parse_volume_floor(data["Search volume"])
    data["Started at"] = parse_started(
        data.get("Started", pd.Series("", index=data.index))
    )
    return data, has_category_column


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="Group active Google Trends by category and show the top five."
    )
    parser.add_argument(
        "csv",
        nargs="?",
        type=Path,
        default=DEFAULT_CSV,
        help=f"CSV path (default: {DEFAULT_CSV})",
    )
    args = parser.parse_args()

    data, has_category_column = load_and_group(args.csv)
    print(f"CSV: {args.csv}")
    print(f"Active trends: {len(data)}")
    print("Showing active trends only (Ended is blank).")
    print("Ranked by reported volume tier; latest start breaks ties.")
    if not has_category_column:
        print(
            "Note: no Category column exists; categories are inferred from "
            "trend names and related searches."
        )

    data = data.sort_values(
        ["Volume floor", "Started at"],
        ascending=[False, False],
        na_position="last",
    )

    shown_categories = 0
    skipped_categories = []
    for category, group in data.groupby("Category", sort=True):
        if len(group) < MINIMUM_PER_CATEGORY:
            skipped_categories.append(f"{category} ({len(group)})")
            continue

        shown_categories += 1
        print(f"\n{category} - top {MINIMUM_PER_CATEGORY} of {len(group)} active")
        for rank, (_, row) in enumerate(group.head(MINIMUM_PER_CATEGORY).iterrows(), 1):
            print(f"{rank}. {row['Trends']} - {row['Search volume']}")

    if skipped_categories:
        print(
            "\nNot enough active entries for five-item lists: "
            + ", ".join(skipped_categories)
        )
    if shown_categories == 0:
        raise ValueError("No category has at least five active entries.")


if __name__ == "__main__":
    main()

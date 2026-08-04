# filter_json_to_excel_merged.py
"""
Reads a JSON file that follows the structure returned by the Kemendikbud API and
exports selected fields to an Excel workbook.

The workbook will contain four columns:
    • No                    – row number starting at 1 and sequential per subject
    • Mata Pelajaran        – normalized and merged subject field
    • Sumber Knowledge Base – value from the record's ``title`` key
    • Jumlah Buku           – integer count of books for the subject (same value repeated on the subject's rows)

Dependencies:  pandas  &  openpyxl  (install with `pip install pandas openpyxl`)
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Alignment


def load_records(path: Path) -> list[dict]:
    """Load the input JSON and return the list held in the ``results`` key."""
    with path.open("r", encoding="utf-8") as fp:
        payload = json.load(fp)
    if not isinstance(payload, dict) or "results" not in payload:
        raise ValueError("The JSON root object must have a 'results' key.")
    return payload["results"]


def normalize_subject(subject: str) -> str:
    """Normalize subject names for grouping and capitalize each word."""
    normalized = re.sub(r"[^a-z0-9]+", " ", subject.lower()).strip()
    return normalized.title()


def build_dataframe(records: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(records)
    df["subject"].fillna("", inplace=True)
    df["title"].fillna("", inplace=True)
    df["Mata Pelajaran"] = df["subject"].apply(normalize_subject)
    df.sort_values(by="Mata Pelajaran", inplace=True)
    df = df.reset_index(drop=True)
    df["Sumber Knowledge Base"] = df["title"]
    df.drop(columns=["title"], inplace=True)
    return df[["Mata Pelajaran", "Sumber Knowledge Base"]]


def write_excel_with_merge(df: pd.DataFrame, out_path: Path) -> None:
    df = df.copy()
    df.insert(0, "No", 0)

    grouped = df.groupby("Mata Pelajaran")
    no_counter = 1
    rows = []
    for subject, group in grouped:
        group_size = len(group)
        # Append each title row and include the group's total count as 'Jumlah Buku'
        rows.extend([[no_counter, subject, title, group_size]
                    for title in group["Sumber Knowledge Base"]])
        no_counter += 1

    final_df = pd.DataFrame(
        rows, columns=["No", "Mata Pelajaran", "Sumber Knowledge Base", "Jumlah Buku"])
    final_df.to_excel(out_path, index=False)

    wb = load_workbook(out_path)
    ws = wb.active

    current_subject = None
    start_row = 2

    for idx, row in enumerate(final_df.itertuples(index=False), start=2):
        subject = row[1]
        if subject != current_subject:
            if current_subject is not None:
                if start_row < idx - 1:
                    ws.merge_cells(start_row=start_row,
                                   start_column=2, end_row=idx - 1, end_column=2)
                    ws.merge_cells(start_row=start_row,
                                   start_column=1, end_row=idx - 1, end_column=1)
                    ws.merge_cells(start_row=start_row,
                                   start_column=4, end_row=idx - 1, end_column=4)
                    for r in range(start_row, idx):
                        ws[f"A{r}"].alignment = Alignment(
                            vertical="center", horizontal="center")
                        ws[f"B{r}"].alignment = Alignment(vertical="center")
                        ws[f"D{r}"].alignment = Alignment(
                            vertical="center", horizontal="center")
            current_subject = subject
            start_row = idx

    if start_row < len(final_df) + 1:
        ws.merge_cells(start_row=start_row, start_column=2,
                       end_row=len(final_df) + 1, end_column=2)
        ws.merge_cells(start_row=start_row, start_column=1,
                       end_row=len(final_df) + 1, end_column=1)
        ws.merge_cells(start_row=start_row, start_column=4,
                       end_row=len(final_df) + 1, end_column=4)
        for r in range(start_row, len(final_df) + 2):
            ws[f"A{r}"].alignment = Alignment(
                vertical="center", horizontal="center")
            ws[f"B{r}"].alignment = Alignment(vertical="center")
            ws[f"D{r}"].alignment = Alignment(
                vertical="center", horizontal="center")

    wb.save(out_path)


def _parse_cli() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Export Kemendikbud JSON to Excel with subject merge formatting",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("--input", type=Path, required=True,
                   help="Path to input JSON file")
    p.add_argument(
        "--output",
        type=Path,
        default=Path("merged_subject_books.xlsx"),
        help="Where to write the Excel workbook",
    )
    return p.parse_args()


def main() -> None:
    args = _parse_cli()
    records = load_records(args.input)
    df = build_dataframe(records)

    if df.empty:
        raise SystemExit("No records to write.")

    write_excel_with_merge(df, args.output)
    print(f"✓ Excel saved to: {args.output.resolve()}")


if __name__ == "__main__":
    main()

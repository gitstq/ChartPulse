#!/usr/bin/env python3
"""
Data parser for ChartPulse - Support CSV, JSON, TSV, stdin
ChartPulse 数据解析器 - 支持CSV、JSON、TSV、stdin管道
"""

import csv
import json
import sys
import os
from io import StringIO


def parse_csv(text, delimiter=","):
    """Parse CSV/TSV text into list of dicts."""
    reader = csv.DictReader(StringIO(text), delimiter=delimiter)
    return list(reader)


def parse_json(text):
    """Parse JSON text into list of dicts or dict."""
    data = json.loads(text)
    if isinstance(data, list):
        return data
    elif isinstance(data, dict):
        # Check if it's a common JSON structure
        for key in ("data", "results", "items", "records", "rows"):
            if key in data and isinstance(data[key], list):
                return data[key]
        # Single object -> wrap in list
        return [data]
    return []


def parse_tsv(text):
    """Parse TSV text into list of dicts."""
    return parse_csv(text, delimiter="\t")


def auto_detect_format(text):
    """Auto-detect data format from content."""
    text = text.strip()
    if text.startswith(("[", "{")):
        return "json"
    lines = text.split("\n")
    if len(lines) >= 2:
        if "\t" in lines[0] and "," not in lines[0]:
            return "tsv"
        return "csv"
    return "csv"


def parse_data(text, fmt=None):
    """Parse data text with auto-detection or specified format."""
    if fmt is None:
        fmt = auto_detect_format(text)
    fmt = fmt.lower().strip()
    if fmt == "csv":
        return parse_csv(text)
    elif fmt == "json":
        return parse_json(text)
    elif fmt == "tsv":
        return parse_tsv(text)
    else:
        raise ValueError(f"Unsupported format: {fmt}. Supported: csv, json, tsv")


def read_file(filepath):
    """Read file content."""
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def read_stdin():
    """Read from stdin pipe."""
    if sys.stdin.isatty():
        return None
    return sys.stdin.read()


def extract_columns(data):
    """Extract column names from parsed data."""
    if not data:
        return []
    return list(data[0].keys())


def get_numeric_columns(data):
    """Find columns that contain numeric values."""
    if not data:
        return []
    numeric_cols = []
    for col in extract_columns(data):
        numeric_count = 0
        total = 0
        for row in data:
            val = row.get(col, "")
            if val == "" or val is None:
                continue
            total += 1
            try:
                float(val)
                numeric_count += 1
            except (ValueError, TypeError):
                pass
        if total > 0 and numeric_count / total >= 0.7:
            numeric_cols.append(col)
    return numeric_cols


def get_label_columns(data):
    """Find columns suitable for labels (non-numeric)."""
    if not data:
        return []
    all_cols = extract_columns(data)
    numeric_cols = set(get_numeric_columns(data))
    return [c for c in all_cols if c not in numeric_cols]


def to_numeric(value):
    """Convert value to float, return 0 if not possible."""
    try:
        return float(value)
    except (ValueError, TypeError):
        return 0.0


def prepare_chart_data(data, labels_col=None, values_col=None, x_col=None, y_col=None):
    """Prepare data for charting.

    Returns (labels, values) tuple.
    """
    if not data:
        return [], []

    num_cols = get_numeric_columns(data)
    label_cols = get_label_columns(data)

    # Handle scatter chart (x, y)
    if x_col and y_col:
        points = []
        for row in data:
            x = to_numeric(row.get(x_col, 0))
            y = to_numeric(row.get(y_col, 0))
            points.append((x, y))
        return points, []

    # Handle pie/bar/line with explicit columns
    if labels_col and values_col:
        labels = [str(row.get(labels_col, "")) for row in data]
        values = [to_numeric(row.get(values_col, 0)) for row in data]
        return labels, values

    # Auto-detect: use first label col and first numeric col
    if not labels_col and label_cols:
        labels_col = label_cols[0]
    if not values_col and num_cols:
        values_col = num_cols[0]

    if labels_col and values_col:
        labels = [str(row.get(labels_col, "")) for row in data]
        values = [to_numeric(row.get(values_col, 0)) for row in data]
        return labels, values

    # Fallback: use row index as label
    if values_col:
        labels = [str(i + 1) for i in range(len(data))]
        values = [to_numeric(row.get(values_col, 0)) for row in data]
        return labels, values

    # Last resort: use first column as labels, second as values
    cols = extract_columns(data)
    if len(cols) >= 2:
        labels = [str(row.get(cols[0], "")) for row in data]
        values = [to_numeric(row.get(cols[1], 0)) for row in data]
        return labels, values

    return [], []

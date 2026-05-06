#!/usr/bin/env python3
"""
Smart data analysis and chart recommendation engine
智能数据分析与图表推荐引擎
"""

from .parser import get_numeric_columns, get_label_columns, extract_columns


def recommend_chart(data):
    """Recommend the best chart type based on data characteristics.

    Returns (chart_type, confidence, reason) tuple.
    """
    if not data:
        return "bar", 0, "No data available"

    num_cols = get_numeric_columns(data)
    label_cols = get_label_columns(data)
    n = len(data)

    # Single numeric column -> sparkline
    if len(num_cols) == 1 and len(label_cols) == 0:
        return "spark", 0.9, "Single numeric column detected, sparkline recommended"

    # Multiple numeric columns -> could be heatmap or scatter
    if len(num_cols) >= 3:
        return "heatmap", 0.8, "Multiple numeric columns detected, heatmap recommended"

    if len(num_cols) == 2:
        return "scatter", 0.85, "Two numeric columns detected, scatter plot recommended"

    # Label + value -> depends on count
    if len(label_cols) >= 1 and len(num_cols) >= 1:
        if n <= 8:
            return "pie", 0.85, f"Small dataset ({n} rows) with labels, pie chart recommended"
        elif n <= 20:
            return "bar", 0.9, f"Medium dataset ({n} rows) with labels, bar chart recommended"
        else:
            return "line", 0.8, f"Large dataset ({n} rows), line chart recommended"

    # Only numeric columns, many rows -> line/area
    if len(num_cols) >= 1 and n > 10:
        return "area", 0.75, "Time-series like data detected, area chart recommended"

    # Default
    return "bar", 0.6, "Default recommendation: bar chart"


def analyze_data(data):
    """Analyze data and return statistics.

    Returns dict with analysis results.
    """
    if not data:
        return {"error": "No data to analyze"}

    num_cols = get_numeric_columns(data)
    label_cols = get_label_columns(data)
    all_cols = extract_columns(data)

    stats = {
        "total_rows": len(data),
        "total_columns": len(all_cols),
        "numeric_columns": num_cols,
        "label_columns": label_cols,
        "column_stats": {},
    }

    for col in num_cols:
        values = []
        for row in data:
            try:
                values.append(float(row.get(col, 0)))
            except (ValueError, TypeError):
                pass

        if values:
            stats["column_stats"][col] = {
                "min": min(values),
                "max": max(values),
                "avg": sum(values) / len(values),
                "sum": sum(values),
                "count": len(values),
                "missing": len(data) - len(values),
            }

    # Chart recommendation
    chart_type, confidence, reason = recommend_chart(data)
    stats["recommendation"] = {
        "chart_type": chart_type,
        "confidence": confidence,
        "reason": reason,
    }

    return stats


def format_analysis(stats):
    """Format analysis results as readable text."""
    lines = []
    lines.append("📊 Data Analysis Report")
    lines.append(f"   Rows: {stats['total_rows']}  |  Columns: {stats['total_columns']}")
    lines.append(f"   Numeric: {', '.join(stats['numeric_columns']) or 'None'}")
    lines.append(f"   Labels:  {', '.join(stats['label_columns']) or 'None'}")
    lines.append("")

    if stats.get("column_stats"):
        lines.append("📈 Column Statistics:")
        for col, s in stats["column_stats"].items():
            lines.append(f"   {col}:")
            lines.append(f"     Min: {s['min']:.2f}  Max: {s['max']:.2f}  Avg: {s['avg']:.2f}")
            lines.append(f"     Sum: {s['sum']:.2f}  Count: {s['count']}  Missing: {s['missing']}")
        lines.append("")

    if stats.get("recommendation"):
        rec = stats["recommendation"]
        lines.append(f"💡 Recommended Chart: {rec['chart_type']} (confidence: {rec['confidence']:.0%})")
        lines.append(f"   Reason: {rec['reason']}")

    return "\n".join(lines)

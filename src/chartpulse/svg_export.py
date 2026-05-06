#!/usr/bin/env python3
"""
SVG export for ChartPulse
ChartPulse SVG导出模块
"""

import math
from .themes import get_theme


def export_svg_bar(labels, values, theme_name="default", width=800, height=400, title=""):
    """Export bar chart as SVG."""
    theme = get_theme(theme_name)
    n = len(labels)
    if n == 0:
        return "<svg></svg>"

    max_val = max(values) if values else 1
    if max_val == 0:
        max_val = 1

    margin = {"top": 50, "right": 30, "bottom": 80, "left": 60}
    chart_w = width - margin["left"] - margin["right"]
    chart_h = height - margin["top"] - margin["bottom"]

    bar_width = chart_w / n * 0.7
    bar_gap = chart_w / n * 0.3

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        f'<rect width="100%" height="100%" fill="#1e1e2e"/>',
        f'<text x="{width/2}" y="30" text-anchor="middle" fill="white" font-size="18" font-weight="bold">{title}</text>',
    ]

    # Y-axis
    for i in range(5):
        y_val = max_val * i / 4
        y_pos = margin["top"] + chart_h - (chart_h * i / 4)
        svg_parts.append(f'<line x1="{margin["left"]}" y1="{y_pos}" x2="{width-margin["right"]}" y2="{y_pos}" stroke="#444" stroke-dasharray="4"/>')
        svg_parts.append(f'<text x="{margin["left"]-10}" y="{y_pos+4}" text-anchor="end" fill="#888" font-size="12">{y_val:.1f}</text>')

    # Bars
    for i, (label, value) in enumerate(zip(labels, values)):
        x = margin["left"] + i * (bar_width + bar_gap) + bar_gap / 2
        bar_h = (value / max_val) * chart_h
        y = margin["top"] + chart_h - bar_h
        color = theme["colors"][i % len(theme["colors"])]
        svg_parts.append(f'<rect x="{x}" y="{y}" width="{bar_width}" height="{bar_h}" fill="{color}" rx="3"/>')
        svg_parts.append(f'<text x="{x + bar_width/2}" y="{margin["top"] + chart_h + 20}" text-anchor="middle" fill="#ccc" font-size="11" transform="rotate(-30, {x + bar_width/2}, {margin["top"] + chart_h + 20})">{label}</text>')

    svg_parts.append('</svg>')
    return "\n".join(svg_parts)


def export_svg_line(labels, values, theme_name="default", width=800, height=400, title=""):
    """Export line chart as SVG."""
    theme = get_theme(theme_name)
    n = len(values)
    if n == 0:
        return "<svg></svg>"

    max_val = max(values) if values else 1
    min_val = min(values) if values else 0
    val_range = max_val - min_val
    if val_range == 0:
        val_range = 1

    margin = {"top": 50, "right": 30, "bottom": 80, "left": 60}
    chart_w = width - margin["left"] - margin["right"]
    chart_h = height - margin["top"] - margin["bottom"]

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        f'<rect width="100%" height="100%" fill="#1e1e2e"/>',
        f'<text x="{width/2}" y="30" text-anchor="middle" fill="white" font-size="18" font-weight="bold">{title}</text>',
    ]

    # Grid
    for i in range(5):
        y_val = min_val + val_range * i / 4
        y_pos = margin["top"] + chart_h - (chart_h * i / 4)
        svg_parts.append(f'<line x1="{margin["left"]}" y1="{y_pos}" x2="{width-margin["right"]}" y2="{y_pos}" stroke="#444" stroke-dasharray="4"/>')
        svg_parts.append(f'<text x="{margin["left"]-10}" y="{y_pos+4}" text-anchor="end" fill="#888" font-size="12">{y_val:.1f}</text>')

    # Line
    points = []
    for i, value in enumerate(values):
        x = margin["left"] + (i / max(n - 1, 1)) * chart_w
        y = margin["top"] + chart_h - ((value - min_val) / val_range) * chart_h
        points.append((x, y))

    # Area fill
    area_points = [(margin["left"], margin["top"] + chart_h)]
    area_points.extend(points)
    area_points.append((margin["left"] + chart_w, margin["top"] + chart_h))
    area_str = " ".join(f"{x},{y}" for x, y in area_points)
    color = theme["colors"][0]
    svg_parts.append(f'<polygon points="{area_str}" fill="{color}" opacity="0.2"/>')

    # Line
    line_str = " ".join(f"{x},{y}" for x, y in points)
    svg_parts.append(f'<polyline points="{line_str}" fill="none" stroke="{color}" stroke-width="2"/>')

    # Dots and labels
    step = max(1, n // 10)
    for i, (x, y) in enumerate(points):
        if i % step == 0 or i == n - 1:
            svg_parts.append(f'<circle cx="{x}" cy="{y}" r="3" fill="{color}"/>')
            svg_parts.append(f'<text x="{x}" y="{margin["top"] + chart_h + 20}" text-anchor="middle" fill="#ccc" font-size="11" transform="rotate(-30, {x}, {margin["top"] + chart_h + 20})">{labels[i]}</text>')

    svg_parts.append('</svg>')
    return "\n".join(svg_parts)


def export_svg_pie(labels, values, theme_name="default", width=500, height=400, title=""):
    """Export pie chart as SVG."""
    theme = get_theme(theme_name)
    total = sum(values)
    if total == 0:
        return "<svg></svg>"

    cx, cy = width // 2, height // 2 + 20
    radius = min(width, height) // 2 - 60

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        f'<rect width="100%" height="100%" fill="#1e1e2e"/>',
        f'<text x="{width/2}" y="30" text-anchor="middle" fill="white" font-size="18" font-weight="bold">{title}</text>',
    ]

    start_angle = -90
    for i, (label, value) in enumerate(zip(labels, values)):
        pct = value / total
        end_angle = start_angle + pct * 360

        start_rad = math.radians(start_angle)
        end_rad = math.radians(end_angle)

        x1 = cx + radius * math.cos(start_rad)
        y1 = cy + radius * math.sin(start_rad)
        x2 = cx + radius * math.cos(end_rad)
        y2 = cy + radius * math.sin(end_rad)

        large_arc = 1 if pct > 0.5 else 0
        color = theme["colors"][i % len(theme["colors"])]

        path = f"M {cx},{cy} L {x1},{y1} A {radius},{radius} 0 {large_arc},1 {x2},{y2} Z"
        svg_parts.append(f'<path d="{path}" fill="{color}" stroke="#1e1e2e" stroke-width="2"/>')

        # Label
        mid_angle = math.radians((start_angle + end_angle) / 2)
        label_r = radius * 0.65
        lx = cx + label_r * math.cos(mid_angle)
        ly = cy + label_r * math.sin(mid_angle)
        svg_parts.append(f'<text x="{lx}" y="{ly}" text-anchor="middle" fill="white" font-size="11" font-weight="bold">{pct*100:.1f}%</text>')

        start_angle = end_angle

    # Legend
    legend_y = height - 30
    legend_x = 20
    for i, label in enumerate(labels):
        color = theme["colors"][i % len(theme["colors"])]
        svg_parts.append(f'<rect x="{legend_x}" y="{legend_y}" width="12" height="12" fill="{color}" rx="2"/>')
        svg_parts.append(f'<text x="{legend_x + 16}" y="{legend_y + 10}" fill="#ccc" font-size="11">{label}</text>')
        legend_x += len(str(label)) * 7 + 30

    svg_parts.append('</svg>')
    return "\n".join(svg_parts)


def export_svg(chart_type, labels, values, theme_name="default", width=800, height=400, title=""):
    """Export chart as SVG based on type."""
    exporters = {
        "bar": export_svg_bar,
        "line": export_svg_line,
        "pie": export_svg_pie,
    }
    exporter = exporters.get(chart_type)
    if exporter:
        return exporter(labels, values, theme_name=theme_name, width=width, height=height, title=title)
    return f"<!-- SVG export not supported for chart type: {chart_type} -->"

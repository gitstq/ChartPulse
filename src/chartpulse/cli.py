#!/usr/bin/env python3
"""
ChartPulse CLI - Command Line Interface
ChartPulse 命令行接口

Usage:
    chartpulse <chart_type> [file] [options]
    cat data.csv | chartpulse <chart_type> [options]
"""

import argparse
import sys
import os

from . import __version__
from .parser import parse_data, read_file, read_stdin, prepare_chart_data
from .renderer import ChartRenderer
from .svg_export import export_svg
from .analyzer import analyze_data, format_analysis, recommend_chart
from .themes import list_themes


def create_parser():
    """Create CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="chartpulse",
        description="📊 ChartPulse - Lightweight Terminal Data Intelligent Visualization Engine CLI",
        epilog="Examples:\n"
               "  chartpulse bar data.csv\n"
               "  chartpulse line data.json --column temperature\n"
               "  chartpulse pie data.csv --labels name --values score\n"
               "  cat data.csv | chartpulse spark\n"
               "  chartpulse scatter data.csv --x col1 --y col2\n"
               "  chartpulse analyze data.csv\n"
               "  chartpulse bar data.csv --export output.svg\n"
               "  chartpulse themes",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument("-v", "--version", action="version", version=f"ChartPulse v{__version__}")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Chart commands
    chart_types = ["bar", "hbar", "line", "area", "pie", "scatter", "heatmap", "spark"]
    for ct in chart_types:
        sub = subparsers.add_parser(ct, help=f"Render {ct} chart")
        sub.add_argument("file", nargs="?", help="Data file (CSV, JSON, TSV). Omit to read from stdin.")
        sub.add_argument("-c", "--column", help="Column name for values (auto-detect if omitted)")
        sub.add_argument("-l", "--labels", help="Column name for labels")
        sub.add_argument("--values", help="Column name for values (alias for --column)")
        sub.add_argument("-x", "--x", help="X column for scatter plot")
        sub.add_argument("-y", "--y", help="Y column for scatter plot")
        sub.add_argument("-t", "--title", default="", help="Chart title")
        sub.add_argument("-T", "--theme", default="default", help=f"Theme name (default: default)")
        sub.add_argument("-W", "--width", type=int, default=80, help="Chart width in characters (default: 80)")
        sub.add_argument("-H", "--height", type=int, default=20, help="Chart height in characters (default: 20)")
        sub.add_argument("-f", "--format", choices=["csv", "json", "tsv"], help="Data format (auto-detect if omitted)")
        sub.add_argument("--export", help="Export to SVG file")
        sub.add_argument("--no-color", action="store_true", help="Disable colors")

    # Analyze command
    analyze_parser = subparsers.add_parser("analyze", help="Analyze data and recommend chart type")
    analyze_parser.add_argument("file", nargs="?", help="Data file to analyze")
    analyze_parser.add_argument("-f", "--format", choices=["csv", "json", "tsv"], help="Data format")

    # Themes command
    subparsers.add_parser("themes", help="List available themes")

    # Info command
    subparsers.add_parser("info", help="Show system information")

    return parser


def main():
    """Main CLI entry point."""
    parser = create_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 0

    # Handle no-color
    if hasattr(args, "no_color") and args.no_color:
        os.environ["NO_COLOR"] = "1"

    # Themes command
    if args.command == "themes":
        print("🎨 Available Themes:")
        print("─" * 40)
        from .themes import THEMES
        for name, theme in THEMES.items():
            colors = " ".join(theme["colors"][:5])
            print(f"  {name:<14} {theme['name']}")
        print(f"\n  Total: {len(THEMES)} themes")
        print(f"\n  Usage: chartpulse bar data.csv --theme {list(THEMES.keys())[0]}")
        return 0

    # Info command
    if args.command == "info":
        import platform
        print("📊 ChartPulse System Info")
        print("─" * 40)
        print(f"  Version:    v{__version__}")
        print(f"  Python:     {platform.python_version()}")
        print(f"  Platform:   {platform.system()} {platform.release()}")
        print(f"  Terminal:   {os.environ.get('TERM', 'unknown')}")
        print(f"  Color:      {'Yes' if not os.environ.get('NO_COLOR') else 'No'}")
        print(f"  Themes:     {len(list_themes())}")
        print(f"  Charts:     bar, hbar, line, area, pie, scatter, heatmap, spark")
        return 0

    # Analyze command
    if args.command == "analyze":
        text = _read_input(args)
        if text is None:
            print("❌ No input data. Provide a file or pipe data via stdin.")
            return 1
        try:
            data = parse_data(text, getattr(args, "format", None))
            stats = analyze_data(data)
            print(format_analysis(stats))
            return 0
        except Exception as e:
            print(f"❌ Error analyzing data: {e}")
            return 1

    # Chart rendering commands
    chart_type = args.command
    text = _read_input(args)
    if text is None:
        print(f"❌ No input data. Provide a file or pipe data via stdin.")
        print(f"   Usage: chartpulse {chart_type} data.csv")
        return 1

    try:
        data = parse_data(text, getattr(args, "format", None))
        if not data:
            print("❌ No data found in input.")
            return 1

        # Prepare chart data
        labels_col = args.labels if hasattr(args, "labels") else None
        values_col = args.column or (args.values if hasattr(args, "values") else None)
        x_col = args.x if hasattr(args, "x") else None
        y_col = args.y if hasattr(args, "y") else None

        labels, values = prepare_chart_data(
            data,
            labels_col=labels_col,
            values_col=values_col,
            x_col=x_col,
            y_col=y_col,
        )

        # Handle SVG export
        if hasattr(args, "export") and args.export:
            title = args.title if hasattr(args, "title") else ""
            theme = args.theme if hasattr(args, "theme") else "default"
            svg = export_svg(chart_type, labels, values, theme_name=theme, title=title)
            with open(args.export, "w", encoding="utf-8") as f:
                f.write(svg)
            print(f"✅ Chart exported to {args.export}")
            return 0

        # Render terminal chart
        title = args.title if hasattr(args, "title") else ""
        theme = args.theme if hasattr(args, "theme") else "default"
        width = args.width if hasattr(args, "width") else 80
        height = args.height if hasattr(args, "height") else 20

        renderer = ChartRenderer(
            theme_name=theme,
            width=width,
            height=height,
            title=title,
        )
        output = renderer.render(chart_type, labels, values)
        print(output)
        return 0

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        if os.environ.get("CHARTPULSE_DEBUG"):
            traceback.print_exc()
        return 1


def _read_input(args):
    """Read input from file or stdin."""
    if hasattr(args, "file") and args.file:
        try:
            return read_file(args.file)
        except FileNotFoundError:
            print(f"❌ File not found: {args.file}")
            return None
        except Exception as e:
            print(f"❌ Error reading file: {e}")
            return None
    else:
        return read_stdin()

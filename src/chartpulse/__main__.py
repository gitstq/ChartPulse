#!/usr/bin/env python3
"""
ChartPulse - Lightweight Terminal Data Intelligent Visualization Engine CLI
轻量级终端数据智能可视化引擎CLI

Usage:
    chartpulse bar data.csv
    chartpulse line data.json --column temperature
    chartpulse pie data.csv --labels name --values score
    cat data.csv | chartpulse bar
    chartpulse spark data.csv --column value
    chartpulse heatmap data.csv
    chartpulse scatter data.csv --x col1 --y col2
    chartpulse area data.csv
    chartpulse hbar data.csv
"""

import sys
import os

# Add src to path for development
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from chartpulse.cli import main

if __name__ == '__main__':
    sys.exit(main())

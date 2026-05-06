#!/usr/bin/env python3
"""
Tests for ChartPulse
"""

import sys
import os
import unittest

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from chartpulse.parser import parse_data, auto_detect_format, get_numeric_columns, prepare_chart_data
from chartpulse.themes import get_theme, list_themes, THEMES
from chartpulse.cjk import get_display_width, pad_right, pad_left, center_text, truncate_text
from chartpulse.renderer import ChartRenderer
from chartpulse.analyzer import recommend_chart, analyze_data


class TestParser(unittest.TestCase):
    """Test data parser."""

    def test_parse_csv(self):
        csv_text = "name,score\nAlice,90\nBob,85\n"
        data = parse_data(csv_text, "csv")
        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]["name"], "Alice")
        self.assertEqual(data[0]["score"], "90")

    def test_parse_json(self):
        json_text = '[{"name":"Alice","score":90},{"name":"Bob","score":85}]'
        data = parse_data(json_text, "json")
        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]["name"], "Alice")

    def test_parse_json_object(self):
        json_text = '{"data":[{"x":1,"y":2},{"x":3,"y":4}]}'
        data = parse_data(json_text, "json")
        self.assertEqual(len(data), 2)

    def test_auto_detect_csv(self):
        self.assertEqual(auto_detect_format("a,b\n1,2"), "csv")

    def test_auto_detect_json(self):
        self.assertEqual(auto_detect_format('[{"a":1}]'), "json")

    def test_auto_detect_tsv(self):
        self.assertEqual(auto_detect_format("a\tb\n1\t2"), "tsv")

    def test_get_numeric_columns(self):
        data = [{"name": "Alice", "score": "90", "age": "25"}]
        num_cols = get_numeric_columns(data)
        self.assertIn("score", num_cols)
        self.assertIn("age", num_cols)
        self.assertNotIn("name", num_cols)

    def test_prepare_chart_data(self):
        data = [{"name": "A", "value": "10"}, {"name": "B", "value": "20"}]
        labels, values = prepare_chart_data(data, labels_col="name", values_col="value")
        self.assertEqual(labels, ["A", "B"])
        self.assertEqual(values, [10.0, 20.0])


class TestThemes(unittest.TestCase):
    """Test theme system."""

    def test_get_theme(self):
        theme = get_theme("default")
        self.assertIsNotNone(theme)
        self.assertEqual(theme["name"], "Default")

    def test_get_unknown_theme(self):
        theme = get_theme("nonexistent")
        self.assertEqual(theme["name"], "Default")

    def test_list_themes(self):
        themes = list_themes()
        self.assertGreaterEqual(len(themes), 10)
        self.assertIn("default", themes)
        self.assertIn("catppuccin", themes)

    def test_all_themes_have_colors(self):
        for name, theme in THEMES.items():
            self.assertGreaterEqual(len(theme["colors"]), 10, f"Theme {name} needs 10 colors")
            self.assertIn("bar_chars", theme)
            self.assertIn("line_chars", theme)


class TestCJK(unittest.TestCase):
    """Test CJK character utilities."""

    def test_ascii_width(self):
        self.assertEqual(get_display_width("hello"), 5)

    def test_cjk_width(self):
        self.assertEqual(get_display_width("你好"), 4)

    def test_mixed_width(self):
        self.assertEqual(get_display_width("hi你好"), 6)

    def test_pad_right(self):
        result = pad_right("hi", 6)
        self.assertEqual(get_display_width(result), 6)

    def test_pad_right_cjk(self):
        result = pad_right("你好", 6)
        self.assertEqual(get_display_width(result), 6)

    def test_center_text(self):
        result = center_text("hi", 10)
        self.assertEqual(get_display_width(result), 10)

    def test_truncate_text(self):
        result = truncate_text("hello world", 8)
        self.assertLessEqual(get_display_width(result), 8)

    def test_truncate_text_cjk(self):
        result = truncate_text("你好世界", 4)
        self.assertLessEqual(get_display_width(result), 4)


class TestRenderer(unittest.TestCase):
    """Test chart renderer."""

    def setUp(self):
        self.renderer = ChartRenderer(theme_name="default", width=60, height=15, title="Test")

    def test_render_bar(self):
        labels = ["A", "B", "C"]
        values = [10, 20, 15]
        output = self.renderer.render_bar(labels, values)
        self.assertIn("A", output)
        self.assertIn("B", output)
        self.assertIn("C", output)

    def test_render_line(self):
        labels = ["Jan", "Feb", "Mar", "Apr", "May"]
        values = [10, 25, 18, 30, 22]
        output = self.renderer.render_line(labels, values)
        self.assertIsNotNone(output)
        self.assertGreater(len(output), 0)

    def test_render_pie(self):
        labels = ["A", "B", "C"]
        values = [30, 50, 20]
        output = self.renderer.render_pie(labels, values)
        self.assertIn("A", output)
        self.assertIn("B", output)

    def test_render_spark(self):
        values = [1, 5, 3, 8, 4, 9, 2, 7]
        output = self.renderer.render_spark([], values)
        self.assertIsNotNone(output)
        self.assertGreater(len(output), 0)

    def test_render_empty(self):
        output = self.renderer.render_bar([], [])
        self.assertIn("No data", output)

    def test_render_scatter(self):
        points = [(1, 2), (3, 5), (5, 3), (7, 8), (9, 6)]
        output = self.renderer.render_scatter(points, [])
        self.assertIsNotNone(output)

    def test_render_heatmap(self):
        labels = ["A", "B", "C", "D", "E"]
        values = [10, 30, 50, 70, 90]
        output = self.renderer.render_heatmap(labels, values)
        self.assertIsNotNone(output)

    def test_render_area(self):
        labels = ["Jan", "Feb", "Mar", "Apr"]
        values = [10, 20, 15, 25]
        output = self.renderer.render_area(labels, values)
        self.assertIsNotNone(output)

    def test_render_hbar(self):
        labels = ["A", "B", "C", "D"]
        values = [15, 30, 22, 40]
        output = self.renderer.render_hbar(labels, values)
        self.assertIsNotNone(output)


class TestAnalyzer(unittest.TestCase):
    """Test data analyzer."""

    def test_recommend_chart(self):
        data = [{"name": "A", "value": "10"}, {"name": "B", "value": "20"}]
        chart_type, confidence, reason = recommend_chart(data)
        self.assertIn(chart_type, ["bar", "pie", "line", "spark", "scatter", "heatmap", "area", "hbar"])

    def test_analyze_data(self):
        data = [
            {"name": "A", "score": "90", "age": "25"},
            {"name": "B", "score": "85", "age": "30"},
        ]
        stats = analyze_data(data)
        self.assertEqual(stats["total_rows"], 2)
        self.assertIn("score", stats["numeric_columns"])
        self.assertIn("recommendation", stats)


if __name__ == "__main__":
    unittest.main()

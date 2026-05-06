#!/usr/bin/env python3
"""
Chart rendering engine for ChartPulse
ChartPulse 图表渲染引擎 - 支持8种图表类型的终端渲染

Chart types: bar, line, pie, area, scatter, heatmap, spark, hbar
"""

import math
import os
from .themes import get_theme, get_ansi_color, ANSI_COLORS
from .cjk import pad_right, pad_left, center_text, truncate_text, get_display_width


class ChartRenderer:
    """Terminal chart renderer with theme support."""

    def __init__(self, theme_name="default", width=80, height=20, title=""):
        self.theme = get_theme(theme_name)
        self.width = width
        self.height = height
        self.title = title
        self.use_color = self._detect_color_support()

    def _detect_color_support(self):
        """Detect if terminal supports colors."""
        if os.environ.get("NO_COLOR"):
            return False
        term = os.environ.get("TERM", "")
        if "dumb" in term.lower():
            return False
        if not sys.stdout.isatty() and not os.environ.get("FORCE_COLOR"):
            return False
        return True

    def _colorize(self, text, color_idx):
        """Apply theme color to text."""
        if not self.use_color:
            return text
        hex_color = self.theme["colors"][color_idx % len(self.theme["colors"])]
        return f"{get_ansi_color(hex_color)}{text}{ANSI_COLORS['reset']}"

    def _bold(self, text):
        """Apply bold style."""
        if not self.use_color:
            return text
        return f"{ANSI_COLORS['bold']}{text}{ANSI_COLORS['reset']}"

    def _dim(self, text):
        """Apply dim style."""
        if not self.use_color:
            return text
        return f"{ANSI_COLORS['dim']}{text}{ANSI_COLORS['reset']}"

    def _render_title(self):
        """Render chart title."""
        if not self.title:
            return ""
        border_color = ANSI_COLORS.get(self.theme["border_color"], "")
        if self.use_color:
            title_line = f"{border_color}┌{'─' * (self.width - 2)}┐{ANSI_COLORS['reset']}\n"
            title_text = center_text(self.title, self.width - 4)
            title_line += f"{border_color}│{ANSI_COLORS['reset']} {self._bold(title_text)} {border_color}│{ANSI_COLORS['reset']}\n"
            title_line += f"{border_color}├{'─' * (self.width - 2)}┤{ANSI_COLORS['reset']}"
        else:
            title_line = f"+{'-' * (self.width - 2)}+\n"
            title_text = center_text(self.title, self.width - 4)
            title_line += f"| {self._bold(title_text)} |\n"
            title_line += f"+{'-' * (self.width - 2)}+"
        return title_line

    def _render_footer(self):
        """Render chart footer border."""
        border_color = ANSI_COLORS.get(self.theme["border_color"], "")
        if self.use_color:
            return f"{border_color}└{'─' * (self.width - 2)}┘{ANSI_COLORS['reset']}"
        return f"+{'-' * (self.width - 2)}+"

    def render_bar(self, labels, values):
        """Render horizontal bar chart."""
        if not labels or not values:
            return self._render_error("No data to display")

        n = min(len(labels), values.__len__() if hasattr(values, '__len__') else len(values))
        labels = labels[:n]
        values = values[:n]

        max_val = max(values) if values else 1
        if max_val == 0:
            max_val = 1

        max_label_len = max(get_display_width(str(l)) for l in labels) if labels else 0
        bar_area_width = self.width - max_label_len - 12  # label + value + padding
        if bar_area_width < 10:
            bar_area_width = 10

        lines = []
        if self.title:
            lines.append(self._render_title())

        for i, (label, value) in enumerate(zip(labels, values)):
            bar_len = int((value / max_val) * bar_area_width)
            bar_len = max(bar_len, 0)
            bar_char = self.theme["bar_chars"][0]
            bar = bar_char * bar_len
            colored_bar = self._colorize(bar, i)

            label_str = pad_right(str(label), max_label_len)
            value_str = f"{value:,.1f}"
            line = f"  {label_str} │{colored_bar}{ANSI_COLORS['reset'] if self.use_color else ''} {value_str}"
            lines.append(line)

        if self.title:
            lines.append(self._render_footer())

        return "\n".join(lines)

    def render_hbar(self, labels, values):
        """Render vertical bar chart (columns)."""
        if not labels or not values:
            return self._render_error("No data to display")

        n = min(len(labels), len(values))
        labels = labels[:n]
        values = values[:n]

        max_val = max(values) if values else 1
        if max_val == 0:
            max_val = 1

        chart_height = self.height - 4  # title + x-axis + padding
        if chart_height < 5:
            chart_height = 5

        col_width = max(3, (self.width - 10) // n)
        if col_width * n > self.width - 10:
            col_width = max(2, (self.width - 10) // n)

        lines = []
        if self.title:
            lines.append(self._render_title())

        # Y-axis labels
        for row in range(chart_height, 0, -1):
            threshold = (row / chart_height) * max_val
            y_label = f"{threshold:>8.1f}"
            row_str = f"  {y_label} │"
            for i, value in enumerate(values):
                filled = int((value / max_val) * chart_height)
                if row <= filled:
                    bar_char = self.theme["bar_chars"][0]
                    colored = self._colorize(bar_char, i)
                    block = center_text(colored * 1, col_width)
                    row_str += block
                else:
                    row_str += " " * col_width
            lines.append(row_str)

        # X-axis
        x_axis = f"  {'':>8s} └{'─' * (col_width * n)}"
        lines.append(x_axis)

        # Labels
        label_row = f"  {'':>8s}  "
        for i, label in enumerate(labels):
            short_label = truncate_text(str(label), col_width)
            label_row += center_text(short_label, col_width)
        lines.append(label_row)

        if self.title:
            lines.append(self._render_footer())

        return "\n".join(lines)

    def render_line(self, labels, values):
        """Render line chart."""
        if not labels or not values:
            return self._render_error("No data to display")

        n = min(len(labels), len(values))
        labels = labels[:n]
        values = values[:n]

        max_val = max(values) if values else 1
        min_val = min(values) if values else 0
        val_range = max_val - min_val
        if val_range == 0:
            val_range = 1

        chart_height = self.height - 4
        if chart_height < 5:
            chart_height = 5

        chart_width = self.width - 12

        lines = []
        if self.title:
            lines.append(self._render_title())

        # Calculate points
        points = []
        for i, value in enumerate(values):
            x = int((i / max(n - 1, 1)) * (chart_width - 1))
            y = chart_height - int(((value - min_val) / val_range) * (chart_height - 1))
            y = max(0, min(y, chart_height - 1))
            points.append((x, y))

        # Build grid
        grid = [[self.theme["bg_char"] for _ in range(chart_width)] for _ in range(chart_height)]

        # Place points and connect with lines
        for i, (x, y) in enumerate(points):
            if 0 <= y < chart_height and 0 <= x < chart_width:
                grid[y][x] = self._colorize("●", 0)

            # Connect to next point
            if i < len(points) - 1:
                nx, ny = points[i + 1]
                if x == nx:
                    for yy in range(min(y, ny), max(y, ny) + 1):
                        if 0 <= yy < chart_height and 0 <= x < chart_width:
                            grid[yy][x] = self._colorize("│", 0)
                else:
                    for xx in range(x, nx + 1):
                        progress = (xx - x) / max(nx - x, 1)
                        interp_y = y + (ny - y) * progress
                        iy = int(round(interp_y))
                        if 0 <= iy < chart_height and 0 <= xx < chart_width:
                            if grid[iy][xx] == self.theme["bg_char"]:
                                grid[iy][xx] = self._colorize("─", 0)

        # Render grid
        for row_idx, row in enumerate(grid):
            threshold = max_val - (row_idx / chart_height) * val_range
            y_label = f"{threshold:>8.1f}"
            row_str = f"  {y_label} │{''.join(row)}{ANSI_COLORS['reset'] if self.use_color else ''}"
            lines.append(row_str)

        # X-axis labels
        x_axis = f"  {'':>8s} └{'─' * chart_width}"
        lines.append(x_axis)

        # Show selected labels
        label_row = f"  {'':>8s}  "
        step = max(1, n // 8)
        for i in range(0, n, step):
            pos = int((i / max(n - 1, 1)) * (chart_width - 1))
            label = truncate_text(str(labels[i]), 8)
            spaces = pos - len(label_row) + 10
            if spaces > 0:
                label_row += " " * spaces + label
        lines.append(label_row)

        if self.title:
            lines.append(self._render_footer())

        return "\n".join(lines)

    def render_area(self, labels, values):
        """Render area chart (filled line chart)."""
        if not labels or not values:
            return self._render_error("No data to display")

        n = min(len(labels), len(values))
        labels = labels[:n]
        values = values[:n]

        max_val = max(values) if values else 1
        min_val = min(values) if values else 0
        val_range = max_val - min_val
        if val_range == 0:
            val_range = 1

        chart_height = self.height - 4
        if chart_height < 5:
            chart_height = 5

        chart_width = self.width - 12

        lines = []
        if self.title:
            lines.append(self._render_title())

        # Calculate points
        points = []
        for i, value in enumerate(values):
            x = int((i / max(n - 1, 1)) * (chart_width - 1))
            y = chart_height - int(((value - min_val) / val_range) * (chart_height - 1))
            y = max(0, min(y, chart_height - 1))
            points.append((x, y))

        # Build grid with fill
        grid = []
        for row_idx in range(chart_height):
            row = []
            for col_idx in range(chart_width):
                row.append(self.theme["bg_char"])
            grid.append(row)

        # Fill area under line
        for i, (x, y) in enumerate(points):
            if 0 <= x < chart_width:
                for fill_y in range(y, chart_height):
                    if 0 <= fill_y < chart_height:
                        if grid[fill_y][x] == self.theme["bg_char"]:
                            grid[fill_y][x] = self._colorize(self.theme["bar_chars"][3], 0)

        # Draw line on top
        for i, (x, y) in enumerate(points):
            if 0 <= y < chart_height and 0 <= x < chart_width:
                grid[y][x] = self._colorize(self.theme["bar_chars"][0], 0)

            if i < len(points) - 1:
                nx, ny = points[i + 1]
                if x != nx:
                    for xx in range(x, nx + 1):
                        progress = (xx - x) / max(nx - x, 1)
                        interp_y = y + (ny - y) * progress
                        iy = int(round(interp_y))
                        if 0 <= iy < chart_height and 0 <= xx < chart_width:
                            grid[iy][xx] = self._colorize(self.theme["bar_chars"][0], 0)

        # Render grid
        for row_idx, row in enumerate(grid):
            threshold = max_val - (row_idx / chart_height) * val_range
            y_label = f"{threshold:>8.1f}"
            row_str = f"  {y_label} │{''.join(row)}{ANSI_COLORS['reset'] if self.use_color else ''}"
            lines.append(row_str)

        x_axis = f"  {'':>8s} └{'─' * chart_width}"
        lines.append(x_axis)

        label_row = f"  {'':>8s}  "
        step = max(1, n // 8)
        for i in range(0, n, step):
            pos = int((i / max(n - 1, 1)) * (chart_width - 1))
            label = truncate_text(str(labels[i]), 8)
            spaces = pos - len(label_row) + 10
            if spaces > 0:
                label_row += " " * spaces + label
        lines.append(label_row)

        if self.title:
            lines.append(self._render_footer())

        return "\n".join(lines)

    def render_pie(self, labels, values):
        """Render pie chart using text-based representation."""
        if not labels or not values:
            return self._render_error("No data to display")

        n = min(len(labels), len(values))
        labels = labels[:n]
        values = values[:n]

        total = sum(values)
        if total == 0:
            return self._render_error("All values are zero")

        lines = []
        if self.title:
            lines.append(self._render_title())

        # Calculate percentages
        percentages = [(v / total * 100) for v in values]

        # Render text-based pie chart
        radius = min(self.height // 2 - 2, self.width // 4 - 2)
        radius = max(radius, 5)

        # Generate pie grid
        pie_lines = []
        for y in range(-radius, radius + 1):
            row = ""
            for x in range(-radius * 2, radius * 2 + 1):
                # Normalize x for aspect ratio
                nx = x / 2
                dist = math.sqrt(nx * nx + y * y)
                if dist <= radius:
                    # Determine which slice
                    angle = math.degrees(math.atan2(y, nx))
                    if angle < 0:
                        angle += 360

                    # Find slice
                    cumulative = 0
                    slice_idx = 0
                    for i, pct in enumerate(percentages):
                        cumulative += pct / 100 * 360
                        if angle <= cumulative:
                            slice_idx = i
                            break

                    char = self.theme["bar_chars"][0]
                    colored = self._colorize(char, slice_idx)
                    row += colored
                else:
                    row += " "
            pie_lines.append(row)

        # Add pie chart
        for line in pie_lines:
            lines.append(f"  {line}{ANSI_COLORS['reset'] if self.use_color else ''}")

        # Add legend
        lines.append("")
        for i, (label, pct) in enumerate(zip(labels, percentages)):
            char = self.theme["bar_chars"][0]
            colored_block = self._colorize(char * 3, i)
            label_str = truncate_text(str(label), 30)
            lines.append(f"  {colored_block} {pad_right(label_str, 32)} {pct:>5.1f}%")

        if self.title:
            lines.append(self._render_footer())

        return "\n".join(lines)

    def render_scatter(self, points, _unused=None):
        """Render scatter plot. points is list of (x, y) tuples."""
        if not points:
            return self._render_error("No data to display")

        xs = [p[0] for p in points]
        ys = [p[1] for p in points]

        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)

        x_range = max_x - min_x if max_x != min_x else 1
        y_range = max_y - min_y if max_y != min_y else 1

        chart_height = self.height - 4
        chart_width = self.width - 12

        if chart_height < 5:
            chart_height = 5

        lines = []
        if self.title:
            lines.append(self._render_title())

        # Build grid
        grid = [[self.theme["bg_char"] for _ in range(chart_width)] for _ in range(chart_height)]

        # Place points
        for px, py in points:
            gx = int(((px - min_x) / x_range) * (chart_width - 1))
            gy = chart_height - 1 - int(((py - min_y) / y_range) * (chart_height - 1))
            gx = max(0, min(gx, chart_width - 1))
            gy = max(0, min(gy, chart_height - 1))
            grid[gy][gx] = self._colorize("●", 0)

        # Render
        for row_idx, row in enumerate(grid):
            threshold = max_y - (row_idx / chart_height) * y_range
            y_label = f"{threshold:>8.1f}"
            row_str = f"  {y_label} │{''.join(row)}{ANSI_COLORS['reset'] if self.use_color else ''}"
            lines.append(row_str)

        x_axis = f"  {'':>8s} └{'─' * chart_width}"
        lines.append(x_axis)

        # X labels
        x_label_row = f"  {min_x:>8.1f}  {'':>0s}"
        max_x_label = f"  {max_x:>8.1f}"
        lines.append(f"{x_label_row}{' ' * (chart_width - len(f'{max_x:.1f}'))}{max_x:.1f}")

        if self.title:
            lines.append(self._render_footer())

        return "\n".join(lines)

    def render_heatmap(self, labels, values):
        """Render heatmap from data."""
        if not labels or not values:
            return self._render_error("No data to display")

        n = min(len(labels), len(values))
        labels = labels[:n]
        values = values[:n]

        max_val = max(values) if values else 1
        min_val = min(values) if values else 0
        val_range = max_val - min_val
        if val_range == 0:
            val_range = 1

        lines = []
        if self.title:
            lines.append(self._render_title())

        # Simple 1D heatmap
        bar_width = self.width - 20
        for i, (label, value) in enumerate(zip(labels, values)):
            intensity = (value - min_val) / val_range
            block_width = max(1, int(intensity * bar_width))

            # Choose shade character based on intensity
            shades = ["░", "▒", "▓", "█"]
            shade_idx = min(int(intensity * 4), 3)
            shade = shades[shade_idx]

            colored_bar = self._colorize(shade * block_width, i)
            remaining = " " * (bar_width - block_width)

            label_str = pad_right(truncate_text(str(label), 12), 12)
            value_str = f"{value:>8.1f}"
            line = f"  {label_str} │{colored_bar}{remaining}│ {value_str}"
            lines.append(line)

        # Color scale legend
        lines.append("")
        scale_label = "  Intensity: "
        scale_width = self.width - 20
        for i in range(scale_width):
            intensity = i / scale_width
            shade_idx = min(int(intensity * 4), 3)
            shade = ["░", "▒", "▓", "█"][shade_idx]
            color_idx = int(intensity * 9)
            lines[0:0] = []  # no-op
            # We'll build the scale separately
        scale = ""
        for i in range(scale_width):
            intensity = i / scale_width
            shade_idx = min(int(intensity * 4), 3)
            shade = ["░", "▒", "▓", "█"][shade_idx]
            color_idx = min(int(intensity * len(self.theme["colors"])), len(self.theme["colors"]) - 1)
            scale += self._colorize(shade, color_idx)
        lines.append(f"  {scale_label}{scale}{ANSI_COLORS['reset'] if self.use_color else ''}")
        lines.append(f"  {'':>12s}  {min_val:.1f}{' ' * (scale_width - 20)}{max_val:.1f}")

        if self.title:
            lines.append(self._render_footer())

        return "\n".join(lines)

    def render_spark(self, labels, values):
        """Render sparkline (mini chart)."""
        if not values:
            return self._render_error("No data to display")

        n = len(values)
        max_val = max(values) if values else 1
        min_val = min(values) if values else 0
        val_range = max_val - min_val
        if val_range == 0:
            val_range = 1

        # Sparkline characters (8 levels)
        spark_chars = "▁▂▃▄▅▆▇█"

        sparkline = ""
        for value in values:
            normalized = (value - min_val) / val_range
            idx = min(int(normalized * len(spark_chars)), len(spark_chars) - 1)
            sparkline += self._colorize(spark_chars[idx], 0)

        # Stats
        avg = sum(values) / len(values)
        stats = f" min={min_val:.1f} max={max_val:.1f} avg={avg:.1f} n={n}"

        result = f"  {sparkline}{ANSI_COLORS['reset'] if self.use_color else ''}{self._dim(stats)}"
        return result

    def _render_error(self, msg):
        """Render error message."""
        if self.title:
            return f"{self._render_title()}\n  ⚠️  {msg}\n{self._render_footer()}"
        return f"  ⚠️  {msg}"

    def render(self, chart_type, labels, values, **kwargs):
        """Main render method - dispatch to specific chart renderer."""
        renderers = {
            "bar": self.render_bar,
            "hbar": self.render_hbar,
            "line": self.render_line,
            "area": self.render_area,
            "pie": self.render_pie,
            "scatter": self.render_scatter,
            "heatmap": self.render_heatmap,
            "spark": self.render_spark,
        }

        renderer = renderers.get(chart_type.lower())
        if renderer is None:
            available = ", ".join(sorted(renderers.keys()))
            return f"  ❌ Unknown chart type: '{chart_type}'. Available: {available}"

        if chart_type == "scatter":
            return renderer(labels, values)
        return renderer(labels, values)


def render_chart(chart_type, labels, values, theme="default", width=80, height=20, title=""):
    """Convenience function to render a chart."""
    renderer = ChartRenderer(theme_name=theme, width=width, height=height, title=title)
    return renderer.render(chart_type, labels, values)

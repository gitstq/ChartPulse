#!/usr/bin/env python3
"""
Theme system for ChartPulse - 10 built-in beautiful themes
ChartPulse 主题系统 - 10套内置精美主题
"""

THEMES = {
    "default": {
        "name": "Default",
        "colors": ["#4CAF50", "#2196F3", "#FF9800", "#E91E63", "#9C27B0",
                    "#00BCD4", "#FF5722", "#607D8B", "#795548", "#CDDC39"],
        "bar_chars": "█▓▒░",
        "line_chars": "─┼╰╯╭╮│",
        "title_style": "bold",
        "border_color": "white",
        "bg_char": "·",
    },
    "catppuccin": {
        "name": "Catppuccin Mocha",
        "colors": ["#cba6f7", "#89b4fa", "#a6e3a1", "#f9e2af", "#f38ba8",
                    "#94e2d5", "#fab387", "#b4befe", "#f5c2e7", "#74c7ec"],
        "bar_chars": "█▓▒░",
        "line_chars": "─┼╰╯╭╮│",
        "title_style": "bold",
        "border_color": "magenta",
        "bg_char": "·",
    },
    "nord": {
        "name": "Nord",
        "colors": ["#88C0D0", "#81A1C1", "#A3BE8C", "#EBCB8B", "#B48EAD",
                    "#8FBCBB", "#D08770", "#5E81AC", "#BF616A", "#ECEFF4"],
        "bar_chars": "█▓▒░",
        "line_chars": "─┼╰╯╭╮│",
        "title_style": "bold",
        "border_color": "blue",
        "bg_char": "·",
    },
    "tokyonight": {
        "name": "Tokyo Night",
        "colors": ["#7aa2f7", "#bb9af7", "#9ece6a", "#e0af68", "#f7768e",
                    "#7dcfff", "#ff9e64", "#73daca", "#c0caf5", "#a9b1d6"],
        "bar_chars": "█▓▒░",
        "line_chars": "─┼╰╯╭╮│",
        "title_style": "bold",
        "border_color": "blue",
        "bg_char": "·",
    },
    "dracula": {
        "name": "Dracula",
        "colors": ["#ff79c6", "#bd93f9", "#50fa7b", "#f1fa8c", "#ff5555",
                    "#8be9fd", "#ffb86c", "#6272a4", "#44475a", "#f8f8f2"],
        "bar_chars": "█▓▒░",
        "line_chars": "─┼╰╯╭╮│",
        "title_style": "bold",
        "border_color": "magenta",
        "bg_char": "·",
    },
    "gruvbox": {
        "name": "Gruvbox Dark",
        "colors": ["#fe8019", "#fabd2f", "#b8bb26", "#8ec07c", "#83a598",
                    "#d3869b", "#fb4934", "#ebdbb2", "#d65d0e", "#689d6a"],
        "bar_chars": "█▓▒░",
        "line_chars": "─┼╰╯╭╮│",
        "title_style": "bold",
        "border_color": "yellow",
        "bg_char": "·",
    },
    "rosepine": {
        "name": "Rose Pine",
        "colors": ["#c4a7e7", "#ebbcba", "#f6c177", "#9ccfd8", "#31748f",
                    "#eb6f92", "#b4befe", "#908caa", "#e0def4", "#524f67"],
        "bar_chars": "█▓▒░",
        "line_chars": "─┼╰╯╭╮│",
        "title_style": "bold",
        "border_color": "magenta",
        "bg_char": "·",
    },
    "solarized": {
        "name": "Solarized Dark",
        "colors": ["#268bd2", "#d33682", "#859900", "#b58900", "#cb4b16",
                    "#6c71c4", "#2aa198", "#dc322f", "#eee8d5", "#93a1a1"],
        "bar_chars": "█▓▒░",
        "line_chars": "─┼╰╯╭╮│",
        "title_style": "bold",
        "border_color": "cyan",
        "bg_char": "·",
    },
    "onehalf": {
        "name": "One Half Dark",
        "colors": ["#e06c75", "#98c379", "#e5c07b", "#61afef", "#c678dd",
                    "#56b6c2", "#d19a66", "#be5046", "#abb2bf", "#7f848e"],
        "bar_chars": "█▓▒░",
        "line_chars": "─┼╰╯╭╮│",
        "title_style": "bold",
        "border_color": "red",
        "bg_char": "·",
    },
    "matrix": {
        "name": "Matrix",
        "colors": ["#00ff41", "#00cc33", "#009926", "#006619", "#00ff41",
                    "#33ff66", "#00cc33", "#009926", "#00ff41", "#33ff66"],
        "bar_chars": "█▓▒░",
        "line_chars": "─┼╰╯╭╮│",
        "title_style": "bold",
        "border_color": "green",
        "bg_char": "·",
    },
}

# ANSI color codes for terminal rendering
ANSI_COLORS = {
    "black": "\033[30m",
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "white": "\033[37m",
    "bright_black": "\033[90m",
    "bright_red": "\033[91m",
    "bright_green": "\033[92m",
    "bright_yellow": "\033[93m",
    "bright_blue": "\033[94m",
    "bright_magenta": "\033[95m",
    "bright_cyan": "\033[96m",
    "bright_white": "\033[97m",
    "reset": "\033[0m",
    "bold": "\033[1m",
    "dim": "\033[2m",
    "underline": "\033[4m",
}

# Map hex colors to closest ANSI colors
HEX_TO_ANSI = {
    "#cba6f7": "bright_magenta", "#89b4fa": "bright_blue", "#a6e3a1": "bright_green",
    "#f9e2af": "bright_yellow", "#f38ba8": "bright_red", "#94e2d5": "bright_cyan",
    "#fab387": "bright_yellow", "#b4befe": "bright_blue", "#f5c2e7": "bright_magenta",
    "#74c7ec": "bright_cyan",
    "#88C0D0": "bright_cyan", "#81A1C1": "bright_blue", "#A3BE8C": "bright_green",
    "#EBCB8B": "bright_yellow", "#B48EAD": "bright_magenta", "#8FBCBB": "bright_cyan",
    "#D08770": "bright_red", "#5E81AC": "blue", "#BF616A": "red", "#ECEFF4": "white",
    "#7aa2f7": "bright_blue", "#bb9af7": "bright_magenta", "#9ece6a": "bright_green",
    "#e0af68": "bright_yellow", "#f7768e": "bright_red", "#7dcfff": "bright_cyan",
    "#ff9e64": "bright_yellow", "#73daca": "bright_cyan", "#c0caf5": "white",
    "#a9b1d6": "bright_black",
    "#ff79c6": "bright_magenta", "#bd93f9": "bright_magenta", "#50fa7b": "bright_green",
    "#f1fa8c": "bright_yellow", "#ff5555": "bright_red", "#8be9fd": "bright_cyan",
    "#ffb86c": "bright_yellow", "#6272a4": "bright_black", "#44475a": "bright_black",
    "#f8f8f2": "white",
    "#fe8019": "bright_yellow", "#fabd2f": "bright_yellow", "#b8bb26": "bright_green",
    "#8ec07c": "bright_green", "#83a598": "bright_cyan", "#d3869b": "bright_magenta",
    "#fb4934": "bright_red", "#ebdbb2": "white", "#d65d0e": "bright_red", "#689d6a": "green",
    "#c4a7e7": "bright_magenta", "#ebbcba": "bright_red", "#f6c177": "bright_yellow",
    "#9ccfd8": "bright_cyan", "#31748f": "blue", "#eb6f92": "bright_red",
    "#b4befe": "bright_blue", "#908caa": "bright_black", "#e0def4": "white",
    "#524f67": "bright_black",
    "#268bd2": "blue", "#d33682": "bright_magenta", "#859900": "bright_green",
    "#b58900": "bright_yellow", "#cb4b16": "bright_red", "#6c71c4": "bright_magenta",
    "#2aa198": "bright_cyan", "#dc322f": "red", "#eee8d5": "white", "#93a1a1": "bright_black",
    "#e06c75": "bright_red", "#98c379": "bright_green", "#e5c07b": "bright_yellow",
    "#61afef": "bright_blue", "#c678dd": "bright_magenta", "#56b6c2": "bright_cyan",
    "#d19a66": "bright_yellow", "#be5046": "red", "#abb2bf": "white", "#7f848e": "bright_black",
    "#00ff41": "bright_green", "#00cc33": "bright_green", "#009926": "green",
    "#006619": "green", "#33ff66": "bright_green",
    "#4CAF50": "bright_green", "#2196F3": "bright_blue", "#FF9800": "bright_yellow",
    "#E91E63": "bright_magenta", "#9C27B0": "bright_magenta", "#00BCD4": "bright_cyan",
    "#FF5722": "bright_red", "#607D8B": "bright_black", "#795548": "bright_black",
    "#CDDC39": "bright_green",
}


def get_ansi_color(hex_color):
    """Convert hex color to closest ANSI color code."""
    return ANSI_COLORS.get(HEX_TO_ANSI.get(hex_color, "white"), ANSI_COLORS["white"])


def get_theme(name="default"):
    """Get theme by name, return default if not found."""
    return THEMES.get(name.lower(), THEMES["default"])


def list_themes():
    """List all available themes."""
    return list(THEMES.keys())

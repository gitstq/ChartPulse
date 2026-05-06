#!/usr/bin/env python3
"""
CJK (Chinese/Japanese/Korean) character width utilities
CJK字符宽度处理工具 - 确保中文等宽字符在终端中正确对齐
"""

import sys


def get_char_width(char):
    """Get display width of a character (CJK chars = 2, others = 1)."""
    cp = ord(char)
    # CJK Unified Ideographs
    if (0x4E00 <= cp <= 0x9FFF or
        0x3400 <= cp <= 0x4DBF or
        0x20000 <= cp <= 0x2A6DF or
        0x2A700 <= cp <= 0x2B73F or
        0x2B740 <= cp <= 0x2B81F or
        0x2B820 <= cp <= 0x2CEAF or
        0xF900 <= cp <= 0xFAFF or
        0x2F800 <= cp <= 0x2FA1F):
        return 2
    # CJK Compatibility Ideographs
    if 0xF900 <= cp <= 0xFAFF:
        return 2
    # Hiragana and Katakana
    if (0x3040 <= cp <= 0x309F or
        0x30A0 <= cp <= 0x30FF or
        0x31F0 <= cp <= 0x31FF):
        return 2
    # Hangul Syllables
    if (0xAC00 <= cp <= 0xD7AF or
        0x1100 <= cp <= 0x11FF or
        0x3130 <= cp <= 0x318F):
        return 2
    # Fullwidth Forms
    if 0xFF01 <= cp <= 0xFF60 or 0xFFE0 <= cp <= 0xFFE6:
        return 2
    # CJK Symbols and Punctuation
    if 0x3000 <= cp <= 0x303F:
        return 2
    # Enclosed CJK Letters and Months
    if 0x3200 <= cp <= 0x32FF:
        return 2
    # CJK Strokes
    if 0x31C0 <= cp <= 0x31EF:
        return 2
    return 1


def get_display_width(text):
    """Get total display width of a string."""
    return sum(get_char_width(c) for c in text)


def pad_left(text, width):
    """Pad text on the left to reach target display width."""
    current = get_display_width(text)
    if current >= width:
        return text
    return " " * (width - current) + text


def pad_right(text, width):
    """Pad text on the right to reach target display width."""
    current = get_display_width(text)
    if current >= width:
        return text
    return text + " " * (width - current)


def center_text(text, width):
    """Center text within target display width."""
    current = get_display_width(text)
    if current >= width:
        return text
    padding = width - current
    left = padding // 2
    right = padding - left
    return " " * left + text + " " * right


def truncate_text(text, max_width):
    """Truncate text to fit within max display width, adding ellipsis if needed."""
    current = get_display_width(text)
    if current <= max_width:
        return text
    result = ""
    result_width = 0
    for char in text:
        char_w = get_char_width(char)
        if result_width + char_w > max_width - 1:
            break
        result += char
        result_width += char_w
    return result + "…"


def strip_ansi(text):
    """Remove ANSI escape codes from text."""
    import re
    return re.sub(r'\033\[[0-9;]*m', '', text)

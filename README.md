# 📊 ChartPulse

**Lightweight Terminal Data Intelligent Visualization Engine CLI**
**轻量级终端数据智能可视化引擎CLI**

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

---

<a href="https://github.com/gitstq/ChartPulse"><img src="https://img.shields.io/badge/version-v1.0.0-blue.svg" alt="Version"></a>
<a href="https://github.com/gitstq/ChartPulse/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License"></a>
<a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.8+-yellow.svg" alt="Python"></a>
<a href="https://github.com/gitstq/ChartPulse"><img src="https://img.shields.io/badge/dependencies-zero-red.svg" alt="Zero Dependencies"></a>
<a href="https://github.com/gitstq/ChartPulse"><img src="https://img.shields.io/badge/charts-8_types-purple.svg" alt="8 Chart Types"></a>
<a href="https://github.com/gitstq/ChartPulse"><img src="https://img.shields.io/badge/themes-10_sets-orange.svg" alt="10 Themes"></a>

---

## English

### 🎉 About

**ChartPulse** is a lightweight, zero-dependency CLI tool that brings beautiful data visualization directly to your terminal. Inspired by the growing need for quick data insights without leaving the command line, ChartPulse supports **8 chart types**, **10 beautiful themes**, **SVG export**, and **perfect CJK character alignment** — all built with pure Python standard library.

Whether you're analyzing CSV data, monitoring metrics, or creating quick reports, ChartPulse delivers publication-quality charts in seconds.

### ✨ Core Features

- 📊 **8 Chart Types** — Bar, Horizontal Bar, Line, Area, Pie, Scatter, Heatmap, Sparkline
- 🎨 **10 Beautiful Themes** — Catppuccin, Nord, Tokyo Night, Dracula, Gruvbox, Rose Pine, Solarized, One Half, Matrix, Default
- 📁 **Multi-Format Data** — CSV, JSON, TSV with auto-detection
- 🔌 **Pipeline Friendly** — `cat data.csv | chartpulse bar`
- 📤 **SVG Export** — Generate scalable vector graphics for reports
- 🌏 **CJK Perfect** — Chinese, Japanese, Korean character alignment
- 🧠 **Smart Analysis** — Auto-recommend best chart type for your data
- 🎯 **Zero Dependencies** — Pure Python 3.8+, no pip install needed
- ⚡ **Instant Rendering** — Millisecond-level chart generation
- 📐 **Customizable** — Width, height, title, theme, columns

### 🚀 Quick Start

**No installation required** — just run with Python 3.8+:

```bash
# Clone the repository
git clone https://github.com/gitstq/ChartPulse.git
cd ChartPulse

# Run directly
python -m chartpulse bar data/sample.csv --title "Language Score"

# Or install as a package
pip install .
chartpulse bar data/sample.csv
```

### 📖 Usage Guide

#### Basic Usage

```bash
# Bar chart from CSV
chartpulse bar data.csv

# Line chart from JSON
chartpulse line data.json --column temperature

# Pie chart with custom labels and values
chartpulse pie data.csv --labels name --values score

# Sparkline from stdin
cat metrics.csv | chartpulse spark

# Scatter plot
chartpulse scatter data.csv --x height --y weight
```

#### Advanced Options

```bash
# Custom theme and dimensions
chartpulse bar data.csv --theme dracula --width 100 --height 25

# Export to SVG
chartpulse line data.csv --export chart.svg --title "Sales Trend"

# Analyze data and get recommendations
chartpulse analyze data.csv

# List available themes
chartpulse themes

# System information
chartpulse info
```

#### All Chart Types

| Type | Command | Description |
|------|---------|-------------|
| 📊 Bar | `chartpulse bar` | Horizontal bar chart |
| 📊 HBar | `chartpulse hbar` | Vertical column chart |
| 📈 Line | `chartpulse line` | Line chart with points |
| 📈 Area | `chartpulse area` | Filled area chart |
| 🥧 Pie | `chartpulse pie` | Pie chart with percentages |
| 🔵 Scatter | `chartpulse scatter` | Scatter plot (x, y) |
| 🌡️ Heatmap | `chartpulse heatmap` | Heatmap with intensity scale |
| ⚡ Spark | `chartpulse spark` | Inline sparkline |

### 💡 Design Philosophy

ChartPulse was designed with these principles:

1. **Zero Friction** — No dependencies, no build steps, just Python
2. **Pipeline First** — Works seamlessly with Unix pipes and CI/CD
3. **Beautiful by Default** — 10 curated themes look great in any terminal
4. **CJK Native** — Perfect alignment for Chinese, Japanese, Korean text
5. **Extensible** — Clean architecture for adding new chart types and themes

### 📦 Installation

```bash
# From source (recommended)
git clone https://github.com/gitstq/ChartPulse.git
cd ChartPulse
pip install .

# Or run directly without installation
cd ChartPulse
PYTHONPATH=src python -m chartpulse <command>
```

### 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### 📄 License

[MIT License](LICENSE) © 2026 Lobster Dev

---

## 简体中文

### 🎉 项目介绍

**ChartPulse** 是一款轻量级、零依赖的终端数据可视化CLI工具。灵感来源于开发者在命令行中快速洞察数据的需求，ChartPulse 支持 **8种图表类型**、**10套精美主题**、**SVG导出** 和 **完美的CJK中文字符对齐** —— 全部使用纯Python标准库构建。

无论你是在分析CSV数据、监控指标，还是创建快速报告，ChartPulse 都能在几秒内生成出版级质量的图表。

### ✨ 核心特性

- 📊 **8种图表类型** — 柱状图、竖向柱图、折线图、面积图、饼图、散点图、热力图、迷你图
- 🎨 **10套精美主题** — Catppuccin、Nord、Tokyo Night、Dracula、Gruvbox、Rose Pine、Solarized、One Half、Matrix、默认
- 📁 **多格式数据支持** — CSV、JSON、TSV自动检测
- 🔌 **管道友好** — `cat data.csv | chartpulse bar`
- 📤 **SVG导出** — 生成可缩放矢量图用于报告
- 🌏 **CJK完美支持** — 中文、日文、韩文字符精确对齐
- 🧠 **智能分析** — 自动推荐最适合数据的图表类型
- 🎯 **零依赖** — 纯Python 3.8+，无需安装任何第三方包
- ⚡ **即时渲染** — 毫秒级图表生成
- 📐 **高度可定制** — 宽度、高度、标题、主题、列选择

### 🚀 快速开始

**无需安装** — 直接用 Python 3.8+ 运行：

```bash
# 克隆仓库
git clone https://github.com/gitstq/ChartPulse.git
cd ChartPulse

# 直接运行
python -m chartpulse bar data/sample.csv --title "编程语言评分"

# 或安装为包
pip install .
chartpulse bar data/sample.csv
```

### 📖 详细使用指南

#### 基础用法

```bash
# CSV柱状图
chartpulse bar data.csv

# JSON折线图
chartpulse line data.json --column temperature

# 饼图（自定义标签和值列）
chartpulse pie data.csv --labels name --values score

# 管道输入迷你图
cat metrics.csv | chartpulse spark

# 散点图
chartpulse scatter data.csv --x height --y weight
```

#### 高级选项

```bash
# 自定义主题和尺寸
chartpulse bar data.csv --theme dracula --width 100 --height 25

# 导出为SVG
chartpulse line data.csv --export chart.svg --title "销售趋势"

# 智能分析数据
chartpulse analyze data.csv

# 查看可用主题
chartpulse themes

# 系统信息
chartpulse info
```

#### 全部图表类型

| 类型 | 命令 | 说明 |
|------|------|------|
| 📊 柱状图 | `chartpulse bar` | 水平柱状图 |
| 📊 竖向柱图 | `chartpulse hbar` | 垂直柱状图 |
| 📈 折线图 | `chartpulse line` | 带数据点的折线图 |
| 📈 面积图 | `chartpulse area` | 填充面积图 |
| 🥧 饼图 | `chartpulse pie` | 带百分比的饼图 |
| 🔵 散点图 | `chartpulse scatter` | 散点图（x, y） |
| 🌡️ 热力图 | `chartpulse heatmap` | 带强度刻度的热力图 |
| ⚡ 迷你图 | `chartpulse spark` | 行内迷你趋势图 |

### 💡 设计思路与迭代规划

**设计理念：**
1. **零摩擦** — 无依赖、无构建步骤，只需Python
2. **管道优先** — 与Unix管道和CI/CD无缝协作
3. **默认美观** — 10套精选主题在任何终端中都很好看
4. **CJK原生** — 中日韩文字完美对齐
5. **可扩展** — 清晰的架构，便于添加新图表类型和主题

**后续规划：**
- 🎯 TUI交互模式（键盘导航、实时预览）
- 📊 更多图表类型（雷达图、仪表盘、树状图）
- 📤 更多导出格式（PNG、PDF）
- 🔌 插件系统（自定义渲染器）
- 📡 实时数据流支持

### 📦 安装部署

```bash
# 从源码安装（推荐）
git clone https://github.com/gitstq/ChartPulse.git
cd ChartPulse
pip install .

# 或直接运行无需安装
cd ChartPulse
PYTHONPATH=src python -m chartpulse <命令>
```

**环境要求：**
- Python 3.8 或更高版本
- 支持的操作系统：Linux、macOS、Windows
- 终端：支持ANSI颜色的终端（颜色可禁用）

### 🤝 贡献指南

欢迎贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解贡献规范。

### 📄 开源协议

[MIT License](LICENSE) © 2026 Lobster Dev

---

## 繁體中文

### 🎉 專案介紹

**ChartPulse** 是一款輕量級、零依賴的終端數據視覺化CLI工具。靈感來源於開發者在命令列中快速洞察數據的需求，ChartPulse 支援 **8種圖表類型**、**10套精美主題**、**SVG匯出** 和 **完美的CJK中文字元對齊** —— 全部使用純Python標準函式庫構建。

無論你是在分析CSV數據、監控指標，還是建立快速報告，ChartPulse 都能在幾秒內生成出版級品質的圖表。

### ✨ 核心特性

- 📊 **8種圖表類型** — 長條圖、直向柱圖、折線圖、面積圖、圓餅圖、散佈圖、熱力圖、迷你圖
- 🎨 **10套精美主題** — Catppuccin、Nord、Tokyo Night、Dracula、Gruvbox、Rose Pine、Solarized、One Half、Matrix、預設
- 📁 **多格式資料支援** — CSV、JSON、TSV自動偵測
- 🔌 **管道友善** — `cat data.csv | chartpulse bar`
- 📤 **SVG匯出** — 產生可縮放向量圖用於報告
- 🌏 **CJK完美支援** — 中文、日文、韓文字元精確對齊
- 🧠 **智慧分析** — 自動推薦最適合資料的圖表類型
- 🎯 **零依賴** — 純Python 3.8+，無需安裝任何第三方套件
- ⚡ **即時渲染** — 毫秒級圖表生成
- 📐 **高度可自訂** — 寬度、高度、標題、主題、欄位選擇

### 🚀 快速開始

**無需安裝** — 直接用 Python 3.8+ 執行：

```bash
# 克隆倉庫
git clone https://github.com/gitstq/ChartPulse.git
cd ChartPulse

# 直接執行
python -m chartpulse bar data/sample.csv --title "程式語言評分"

# 或安裝為套件
pip install .
chartpulse bar data/sample.csv
```

### 📖 詳細使用指南

#### 基礎用法

```bash
# CSV長條圖
chartpulse bar data.csv

# JSON折線圖
chartpulse line data.json --column temperature

# 圓餅圖（自訂標籤和值欄位）
chartpulse pie data.csv --labels name --values score

# 管道輸入迷你圖
cat metrics.csv | chartpulse spark

# 散佈圖
chartpulse scatter data.csv --x height --y weight
```

#### 進階選項

```bash
# 自訂主題和尺寸
chartpulse bar data.csv --theme dracula --width 100 --height 25

# 匯出為SVG
chartpulse line data.csv --export chart.svg --title "銷售趨勢"

# 智慧分析資料
chartpulse analyze data.csv

# 查看可用主題
chartpulse themes

# 系統資訊
chartpulse info
```

#### 全部圖表類型

| 類型 | 指令 | 說明 |
|------|------|------|
| 📊 長條圖 | `chartpulse bar` | 水平長條圖 |
| 📊 直向柱圖 | `chartpulse hbar` | 垂直柱狀圖 |
| 📈 折線圖 | `chartpulse line` | 帶資料點的折線圖 |
| 📈 面積圖 | `chartpulse area` | 填充面積圖 |
| 🥧 圓餅圖 | `chartpulse pie` | 帶百分比的圓餅圖 |
| 🔵 散佈圖 | `chartpulse scatter` | 散佈圖（x, y） |
| 🌡️ 熱力圖 | `chartpulse heatmap` | 帶強度刻度的熱力圖 |
| ⚡ 迷你圖 | `chartpulse spark` | 行內迷你趨勢圖 |

### 💡 設計理念與迭代規劃

**設計理念：**
1. **零摩擦** — 無依賴、無建置步驟，只需Python
2. **管道優先** — 與Unix管道和CI/CD無縫協作
3. **預設美觀** — 10套精選主題在任何終端中都很好看
4. **CJK原生** — 中日韓文字完美對齊
5. **可擴展** — 清晰的架構，便於新增圖表類型和主題

**後續規劃：**
- 🎯 TUI互動模式（鍵盤導航、即時預覽）
- 📊 更多圖表類型（雷達圖、儀表板、樹狀圖）
- 📤 更多匯出格式（PNG、PDF）
- 🔌 外掛系統（自訂渲染器）
- 📡 即時資料流支援

### 📦 安裝部署

```bash
# 從原始碼安裝（推薦）
git clone https://github.com/gitstq/ChartPulse.git
cd ChartPulse
pip install .

# 或直接執行無需安裝
cd ChartPulse
PYTHONPATH=src python -m chartpulse <指令>
```

**環境需求：**
- Python 3.8 或更高版本
- 支援的作業系統：Linux、macOS、Windows
- 終端：支援ANSI顏色的終端（顏色可停用）

### 🤝 貢獻指南

歡迎貢獻！請查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解貢獻規範。

### 📄 開源協議

[MIT License](LICENSE) © 2026 Lobster Dev

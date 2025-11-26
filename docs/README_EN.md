<div align="center">

# 📊 Chart Tool

**Elegant CLI tool for generating professional comparison charts**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![uv](https://img.shields.io/badge/uv-latest-green.svg)](https://github.com/astral-sh/uv)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](https://github.com/IDK-Silver/chart-tool/pulls)

<p align="center">
  <i>Transform CSV data into professional comparison charts with a single command</i>
</p>

[中文版](../README.md) | [English Readme](README_EN.md)

</div>

## 📑 Table of Contents

- [✨ Features](#-features)
- [🤔 Why Chart Tool?](#-why-chart-tool)
- [🚀 Installation](#-installation)
- [🎯 Quick Start](#-quick-start)
- [🖼️ Gallery](#️-gallery)
- [📖 Usage](#-usage)
- [💡 Examples](#-examples)
- [📋 CSV Format](#-csv-format)
- [📁 Project Structure](#-project-structure)
- [⭐ Star History](#-star-history)

## ✨ Features

- 🚀 **Easy to Use** - Generate professional charts with a single command
- 📈 **Multi-metric Support** - Compare multiple metrics at a glance
- 🎨 **Smart Color Palette** - Automatic beautiful color generation
- 🔍 **Highlight Support** - Easily emphasize key data points
- 📏 **Axis Break** - Handle data with large value gaps
- 🎯 **Flexible Sorting** - Support ascending, descending, or custom order
- 📊 **High-quality Output** - Export high-resolution images
- 🛠 **Highly Customizable** - Rich parameters for various needs

## 🤔 Why Chart Tool?

| Problem | Chart Tool Solution |
|---------|-------------------|
| 📉 Excel charts not professional enough? | Generate publication-quality vector graphics |
| 🔄 Manual adjustments time-consuming? | Command-line automation, scriptable |
| 🎨 Color selection difficult? | Built-in smart color system |
| 📊 Multiple data comparisons confusing? | Clear grouped comparison visualization |
| 💻 Need programmatic generation? | Perfect CI/CD integration support |

## 🚀 Installation

```bash
uv sync
```

## 🎯 Quick Start

```bash
uv run chart-tool \
    -i data/pems_bay.csv \
    -o docs/images/quickstart.png \
    -m MAE \
    --highlight "STA-xLSTM" \
    --color "#E07B54" \
    --title "PEMS-BAY — MAE Comparison" \
    --break-axis
```

<div align="center">
  <img src="images/quickstart.png" alt="Quick Start Example" width="600"/>
</div>

## 🖼️ Gallery

<div align="center">

<table>
  <tr>
    <td align="center">
      <img src="images/quickstart.png" alt="Single Metric" width="350"/>
      <br>
      <sub><b>Single Metric Comparison</b></sub>
    </td>
    <td align="center">
      <img src="images/multi-highlight.png" alt="Multi Highlight" width="350"/>
      <br>
      <sub><b>Multiple Highlights + Smart Colors</b></sub>
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center">
      <img src="images/multi-metric.png" alt="Multi Metrics" width="700"/>
      <br>
      <sub><b>Multi-metric Comparison</b></sub>
    </td>
  </tr>
</table>

</div>

## 📖 Usage

```bash
uv run chart-tool [OPTIONS]
```

### Required Options

| Option | Short | Description |
|--------|-------|-------------|
| `--input` | `-i` | Path to CSV file |
| `--output` | `-o` | Path to output image |
| `--metric` | `-m` | Metric column(s) to plot |

### Optional Options

| Option | Short | Default | Description |
|--------|-------|---------|-------------|
| `--label-column` | `-l` | first column | Column name for X-axis labels |
| `--highlight` | - | - | Item(s) to highlight |
| `--color` | - | - | Color(s) for highlighted items |
| `--title` | `-t` | - | Chart title |
| `--subtitle` | `-s` | - | Chart subtitle |
| `--width` | - | 14.0 | Figure width in inches |
| `--height` | - | 7.0 | Figure height in inches |
| `--y-min` | - | auto | Y-axis minimum value |
| `--y-max` | - | auto | Y-axis maximum value |
| `--break-axis` | - | False | Show break axis marker |
| `--sort` | - | desc | Sort order: asc, desc, none |
| `--dpi` | - | 200 | Output resolution |
| `--base-color` | - | #B8B8B8 | Color for non-highlighted items |

## 💡 Examples

### Single Metric Chart

```bash
uv run chart-tool \
    -i data/pems_bay.csv \
    -o mae_chart.png \
    -m MAE \
    --highlight "STA-xLSTM" \
    --color "#E07B54" \
    --title "PEMS-BAY — MAE (lower is better)" \
    --break-axis
```

### Combined Chart (Multiple Metrics)

```bash
uv run chart-tool \
    -i data/pems_bay.csv \
    -o combined_chart.png \
    -m MAE -m RMSE -m MAPE \
    --highlight "STA-xLSTM" \
    --color "#E07B54" \
    --title "PEMS-BAY Dataset Performance Comparison" \
    --subtitle "Lower is better" \
    --break-axis \
    --width 7 \
    --height 6
```

### Specify Label Column

If your CSV's first column isn't the label column:

```bash
uv run chart-tool \
    -i data.csv \
    -o chart.png \
    -m Score \
    --label-column "Method"
```

### Multiple Highlighted Items

```bash
uv run chart-tool \
    -i data.csv \
    -o chart.png \
    -m MAE \
    --highlight "Model-A" --highlight "Model-B" \
    --color "#E07B54" --color "#3498DB"
```

### Auto Color Generation

If you specify items to highlight without enough colors, the tool will auto-generate:

```bash
# Only one color specified for 3 items - others get random colors
uv run chart-tool \
    -i data.csv \
    -o chart.png \
    -m MAE \
    --highlight "Model-A" --highlight "Model-B" --highlight "Model-C" \
    --color "#E07B54"

# No color specified - single item gets default orange (#E07B54)
uv run chart-tool \
    -i data.csv \
    -o chart.png \
    -m MAE \
    --highlight "Model-A"
```

## 📋 CSV Format

The CSV should have a wide format. By default, the first column is used as labels:

```csv
Model,MAE,RMSE,MAPE
DCRNN,1.38,2.95,2.90
STGCN,1.36,2.96,2.90
STA-xLSTM,1.24,2.50,2.56
```

Or specify a different label column with `--label-column`:

```csv
MAE,RMSE,MAPE,Method
1.38,2.95,2.90,DCRNN
1.36,2.96,2.90,STGCN
1.24,2.50,2.56,STA-xLSTM
```

```bash
uv run chart-tool -i data.csv -o chart.png -m MAE --label-column "Method"
```

## 📁 Project Structure

```
src/
  chart_tool/
    __init__.py      # Package initialization
    __main__.py      # Module entry point
    cli.py           # Typer CLI
    plot.py          # Plotting functions
    utils.py         # Utility functions
data/                # Sample data
  pems_bay.csv
  metr_la.csv
```

## 🤝 Contributing

Issues and Pull Requests are welcome!

## 📜 License

MIT License

## ⭐ Star History

<div align="center">

[![Star History Chart](https://api.star-history.com/svg?repos=IDK-Silver/chart-tool&type=Date)](https://star-history.com/#IDK-Silver/chart-tool&Date)

</div>

---

<div align="center">
  Made with ❤️ by developers for developers
  <br>
  If you find this useful, please give us a ⭐ Star!
</div>

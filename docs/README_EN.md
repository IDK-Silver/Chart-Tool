[中文版](../README.md)

# Chart Tool

A command-line tool for generating comparison bar charts from CSV data.

## Build

```bash
uv sync
```

## Quick Start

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

![Quick Start Example](images/quickstart.png)

## Usage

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

## Examples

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

## CSV Format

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

## Module Structure

```
src/
  chart_tool/
    __init__.py
    __main__.py
    cli.py
    plot.py
    utils.py
data/
  pems_bay.csv
  metr_la.csv
```

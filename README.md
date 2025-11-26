# Chart Tool
[ [English Readme] ](docs/README_EN.md)


CLI 圖表工具，用 CSV 生成比較長條圖。

## 建置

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

![Quick Start Example](docs/images/quickstart.png)

## 使用方式

```bash
uv run chart-tool [OPTIONS]
```

### 必填選項

| 參數 | 簡寫 | 說明 |
|------|------|------|
| `--input` | `-i` | CSV 路徑 |
| `--output` | `-o` | 輸出圖片路徑 |
| `--metric` | `-m` | 要繪製的指標欄位（可多次指定） |

### 選填選項

| 參數 | 簡寫 | 預設 | 說明 |
|------|------|------|------|
| `--label-column` | `-l` | 第一欄 | X 軸標籤欄位名稱 |
| `--highlight` | - | - | 要突出顯示的項目，可多次指定 |
| `--color` | - | - | 突出項目的顏色，可多次指定 |
| `--title` | `-t` | - | 圖表標題 |
| `--subtitle` | `-s` | - | 圖表副標題 |
| `--width` | - | 14.0 | 圖寬（英吋） |
| `--height` | - | 7.0 | 圖高（英吋） |
| `--y-min` | - | auto | Y 軸最小值 |
| `--y-max` | - | auto | Y 軸最大值 |
| `--break-axis` | - | False | 是否顯示中斷軸標記 |
| `--sort` | - | desc | 排序方式：asc/desc/none |
| `--dpi` | - | 200 | 輸出解析度 |
| `--base-color` | - | #B8B8B8 | 未突出的顏色 |

## 範例

### 單一指標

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

### 多指標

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

### 指定標籤欄位

若 CSV 第一欄不是標籤欄位：

```bash
uv run chart-tool \
    -i data.csv \
    -o chart.png \
    -m Score \
    --label-column "Method"
```

### 多個突出項目

```bash
uv run chart-tool \
    -i data.csv \
    -o chart.png \
    -m MAE \
    --highlight "Model-A" --highlight "Model-B" \
    --color "#E07B54" --color "#3498DB"
```

### 自動補色

未提供足夠顏色時會自動補色：

```bash
# 只有一個顏色、三個突出項目，其餘自動產生
uv run chart-tool \
    -i data.csv \
    -o chart.png \
    -m MAE \
    --highlight "Model-A" --highlight "Model-B" --highlight "Model-C" \
    --color "#E07B54"

# 沒有指定顏色，單一突出項目會用預設橘色
uv run chart-tool \
    -i data.csv \
    -o chart.png \
    -m MAE \
    --highlight "Model-A"
```

## CSV 格式

預設第一欄為標籤：

```csv
Model,MAE,RMSE,MAPE
DCRNN,1.38,2.95,2.90
STGCN,1.36,2.96,2.90
STA-xLSTM,1.24,2.50,2.56
```

或指定其他欄位為標籤：

```csv
MAE,RMSE,MAPE,Method
1.38,2.95,2.90,DCRNN
1.36,2.96,2.90,STGCN
1.24,2.50,2.56,STA-xLSTM
```

```bash
uv run chart-tool -i data.csv -o chart.png -m MAE --label-column "Method"
```

## 專案結構

```
src/
  chart_tool/
    __init__.py      # 套件初始化
    __main__.py      # 模組入口
    cli.py           # Typer CLI
    plot.py          # 繪圖函式
    utils.py         # 工具函式
data/                # 範例資料
  pems_bay.csv
  metr_la.csv
```

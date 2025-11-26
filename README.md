<div align="center">

# 📊 Chart Tool

**優雅的命令列圖表生成工具，專為數據比較而生**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![uv](https://img.shields.io/badge/uv-latest-green.svg)](https://github.com/astral-sh/uv)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](https://github.com/IDK-Silver/chart-tool/pulls)

<p align="center">
  <i>一行指令，將 CSV 數據轉換成專業的比較長條圖</i>
</p>

[English Readme](docs/README_EN.md) | [中文文檔](README.md)

</div>

## 📑 目錄

- [✨ 特性](#-特性)
- [🤔 為什麼選擇 Chart Tool？](#-為什麼選擇-chart-tool)
- [🚀 安裝](#-安裝)
- [🎯 Quick Start](#-quick-start)
- [🖼️ 範例展示](#️-範例展示)
- [📖 使用方式](#-使用方式)
- [💡 範例](#-範例)
- [📋 CSV 格式](#-csv-格式)
- [📁 專案結構](#-專案結構)
- [⭐ Star History](#-star-history)

## ✨ 特性

- 🚀 **簡單易用** - 一行指令即可生成專業圖表
- 📈 **多指標支持** - 同時比較多個指標，一目了然
- 🎨 **智能配色** - 自動生成美觀的顏色搭配
- 🔍 **重點突出** - 輕鬆標示關鍵數據點
- 📏 **軸線中斷** - 自動處理數值差距大的數據
- 🎯 **靈活排序** - 支援升序、降序或自定義排序
- 📊 **高品質輸出** - 支援高解析度圖片輸出
- 🛠 **高度可定制** - 豐富的參數滿足各種需求

## 🤔 為什麼選擇 Chart Tool？

| 問題 | Chart Tool 解決方案 |
|------|---------------------|
| 📉 Excel 圖表不夠專業？ | 生成出版級品質的向量圖形 |
| 🔄 手動調整耗時費力？ | 命令列自動化，可整合腳本 |
| 🎨 配色選擇困難？ | 內建智能配色系統 |
| 📊 多組數據比較混亂？ | 清晰的分組對比視覺化 |
| 💻 需要程式化生成？ | 完美支援 CI/CD 整合 |

## 🚀 安裝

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
  <img src="docs/images/quickstart.png" alt="Quick Start Example" width="600"/>
</div>

## 🖼️ 範例展示

<div align="center">

<table>
  <tr>
    <td align="center">
      <img src="docs/images/quickstart.png" alt="單一指標" width="350"/>
      <br>
      <sub><b>單一指標比較</b></sub>
    </td>
    <td align="center">
      <img src="docs/images/multi-highlight.png" alt="多重點" width="350"/>
      <br>
      <sub><b>多重點突出顯示 + 智能自動配色</b></sub>
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center">
      <img src="docs/images/multi-metric.png" alt="多指標" width="700"/>
      <br>
      <sub><b>多指標同時比較</b></sub>
    </td>
  </tr>
</table>

</div>

## 📖 使用方式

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

## 💡 範例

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

## 📋 CSV 格式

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

## 📁 專案結構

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

## 🤝 貢獻

歡迎提交 Issue 和 Pull Request！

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
  如果覺得有用，請給我們一個 ⭐ Star！
</div>

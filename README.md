# DataViz Desktop Analyzer

一個功能完整的桌面資料分析工具，支援開啟 Excel/CSV 檔案，自動推斷欄位型別，產生多種圖表，並可匯出結果。

## 功能特色

- ✅ **檔案載入**：支援 CSV 和 Excel (.xlsx) 檔案
- ✅ **自動型別推斷**：自動識別數值、分類、日期時間等欄位型別
- ✅ **資料預覽**：可調整預覽行數，顯示詳細的資料元數據
- ✅ **多種圖表**：支援折線圖、長條圖、散點圖、直方圖
- ✅ **智能欄位過濾**：根據圖表類型自動過濾可用欄位
- ✅ **圖表匯出**：匯出高解析度 PNG 圖片
- ✅ **錯誤處理**：完善的錯誤提示，不會導致程式崩潰

## 技術架構

- **GUI 框架**：PyQt6 (Qt)
- **資料處理**：pandas
- **圖表繪製**：matplotlib
- **Excel 支援**：openpyxl
- **打包工具**：PyInstaller

## 安裝與使用

### 方式一：使用虛擬環境（推薦）

#### Windows 使用者

1. **設置虛擬環境**：
   ```bash
   setup_venv.bat
   ```
   這會自動建立虛擬環境並安裝所有依賴套件。

2. **啟動應用程式**：
   ```bash
   run.bat
   ```

#### Linux/Mac 使用者

1. **設置虛擬環境**：
   ```bash
   chmod +x setup_venv.sh run.sh
   ./setup_venv.sh
   ```

2. **啟動應用程式**：
   ```bash
   ./run.sh
   ```

### 方式二：手動設置

1. **建立虛擬環境**：
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **安裝依賴**：
   ```bash
   pip install -r requirements.txt
   ```

3. **執行應用程式**：
   ```bash
   python app.py
   ```

### 打包成 Windows exe

在虛擬環境中執行：

```bash
# 啟動虛擬環境
venv\Scripts\activate  # Windows
# 或
source venv/bin/activate  # Linux/Mac

# 打包
pyinstaller --noconfirm --onefile --windowed app.py
```

產物會在 `dist/app.exe`

## 專案結構

```
data_gui/
├── app.py                 # 主應用程式
├── data_loader.py         # 資料載入模組
├── type_inference.py      # 欄位型別推斷
├── data_inspector.py      # 資料檢查和元數據
├── visualization.py       # 圖表產生
├── export.py              # 匯出功能
├── gui_components.py      # GUI 元件
├── requirements.txt       # 依賴套件
├── generate_sample_data.py # 範例數據產生腳本
├── setup_venv.bat         # Windows 環境設置腳本
├── setup_venv.sh          # Linux/Mac 環境設置腳本
├── run.bat                # Windows 啟動腳本
├── run.sh                 # Linux/Mac 啟動腳本
├── .gitignore            # Git 忽略檔案
├── sample_data/          # 範例數據目錄（執行腳本後產生）
└── README.md             # 說明文件
```

## 使用說明

### 快速開始

1. **產生範例數據**（可選）：
   ```bash
   python generate_sample_data.py
   ```
   這會產生 5 個範例數據檔案在 `sample_data/` 目錄中。

2. **開啟檔案**：點擊「開啟 CSV/XLSX」按鈕選擇資料檔案
   - 建議先試試 `sample_data/sales_data.csv` 或 `sample_data/student_grades.xlsx`

3. **選擇 Sheet**：如果是 Excel 檔案，可在頂部選擇不同的 Sheet

4. **查看資料**：左側面板顯示資料預覽和元數據資訊

5. **選擇圖表類型**：在右側選擇要繪製的圖表類型

6. **選擇欄位**：根據圖表類型選擇 X 軸和 Y 軸欄位（系統會自動過濾可用欄位）

7. **繪製圖表**：點擊「繪製圖表」按鈕

8. **匯出圖片**：點擊「匯出 PNG」按鈕儲存圖表

### 範例數據說明

專案包含 `generate_sample_data.py` 腳本，可以產生以下測試數據：

- **sales_data.csv** - 銷售數據（365 筆）
  - 包含日期、產品類別、銷售額、數量、地區等
  - 適合測試：Line, Bar, Scatter, Histogram

- **experiment_data.csv** - 實驗數據（100 筆）
  - 包含溫度、壓力、反應時間、產量等
  - 適合測試：Scatter, Histogram

- **student_grades.xlsx** - 學生成績（3 個 Sheet）
  - Sheet1: 學生成績（50 筆）
  - Sheet2: 出勤記錄（50 筆）
  - Sheet3: 統計摘要（5 筆）
  - 適合測試：多種圖表類型

- **simple_data.csv** - 簡單數值數據（50 筆）
  - 包含 X, Y1, Y2, Y3 數值欄位
  - 適合測試：Line, Scatter

- **manufacturing_data.xlsx** - 製造數據（200 筆）
  - 包含日期、生產線、產量、良品率等
  - 適合測試：Line, Bar, Scatter, Histogram

## 圖表類型說明

| 圖表類型 | X 軸要求 | Y 軸要求 |
|---------|---------|---------|
| Line    | 任何欄位 | 數值欄位 |
| Bar     | 分類欄位 | 數值欄位 |
| Scatter | 數值欄位 | 數值欄位 |
| Histogram | 數值欄位 | 不需要 |

## 故障排除

### PyQt6 安裝問題

如果遇到導入錯誤：

1. **重新安裝**：`pip install --force-reinstall pyqt6`
2. **檢查安裝**：`pip list | findstr pyqt6` (Windows) 或 `pip list | grep pyqt6` (Linux/Mac)
3. **確保在虛擬環境中**：執行 `setup_venv.bat` 或 `setup_venv.sh` 重新設置環境

### 其他常見問題

- **DLL 載入錯誤**：確保已安裝 Visual C++ Redistributable
- **編碼問題**：程式會自動處理多種編碼，如仍有問題請檢查檔案編碼
- **Excel 讀取失敗**：確保已安裝 `openpyxl` 套件

## 注意事項

- 程式會自動處理編碼問題（支援 UTF-8、UTF-8-BOM、GBK、Big5）
- CSV 檔案會自動偵測分隔符號（`,`、`;`、`\t`）
- 不規則的資料行會被自動跳過
- 所有錯誤都會顯示友善的提示訊息，不會顯示技術性的 traceback

## 開發說明

本專案採用模組化設計，每個模組都可以獨立測試：

- `data_loader`：處理檔案載入，支援多種編碼和格式
- `type_inference`：推斷欄位型別，支援數值、分類、日期時間等
- `data_inspector`：提供資料元數據和統計資訊
- `visualization`：圖表繪製邏輯，包含參數驗證
- `export`：匯出功能，目前支援 PNG，未來可擴展 PDF
- `gui_components`：可重用的 GUI 元件

## 授權

本專案為示範用途，可自由使用和修改。


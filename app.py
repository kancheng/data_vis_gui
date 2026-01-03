"""
DataViz Desktop Analyzer - 主應用程式
資料分析桌面應用程式
"""
import sys
from typing import Optional

import pandas as pd
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QFileDialog, QMessageBox,
    QVBoxLayout, QHBoxLayout, QLabel, QSpinBox, QComboBox, QPushButton
)
from PyQt6.QtCore import Qt

import matplotlib
matplotlib.use("QtAgg")

from data_loader import DataLoader
from type_inference import TypeInference, ColumnType
from data_inspector import DataInspector
from visualization import Visualization
from export import Export
from gui_components import MplCanvas, DataPreviewTable, ChartControls


class MainWindow(QMainWindow):
    """主視窗"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DataViz Desktop Analyzer")
        self.resize(1400, 800)
        
        # 資料狀態
        self.df: Optional[pd.DataFrame] = None
        self.current_path: Optional[str] = None
        self.column_types: dict[str, ColumnType] = {}
        
        # 建立 UI
        self._setup_ui()
        
        # 初始狀態
        self._update_ui_state()
    
    def _setup_ui(self):
        """建立使用者介面"""
        root = QWidget()
        self.setCentralWidget(root)
        main_layout = QVBoxLayout(root)
        
        # --- 頂部控制列 ---
        top_layout = self._create_top_controls()
        main_layout.addLayout(top_layout)
        
        # --- 中間區域：資料預覽 + 圖表 ---
        mid_layout = QHBoxLayout()
        
        # 左側：資料預覽
        left_panel = self._create_data_preview_panel()
        mid_layout.addWidget(left_panel, 2)
        
        # 右側：圖表區域
        right_panel = self._create_chart_panel()
        mid_layout.addWidget(right_panel, 3)
        
        main_layout.addLayout(mid_layout)
    
    def _create_top_controls(self) -> QHBoxLayout:
        """建立頂部控制列"""
        layout = QHBoxLayout()
        
        # 開啟檔案按鈕
        self.btn_open = QPushButton("開啟 CSV/XLSX")
        self.btn_open.clicked.connect(self._open_file)
        layout.addWidget(self.btn_open)
        
        # Sheet 選擇（Excel 專用）
        self.sheet_label = QLabel("Sheet:")
        self.sheet_combo = QComboBox()
        self.sheet_combo.currentIndexChanged.connect(self._load_selected_sheet)
        self.sheet_label.setVisible(False)
        self.sheet_combo.setVisible(False)
        layout.addWidget(self.sheet_label)
        layout.addWidget(self.sheet_combo)
        
        layout.addStretch(1)
        
        # 預覽行數控制
        self.preview_rows_label = QLabel("預覽行數:")
        self.preview_rows = QSpinBox()
        self.preview_rows.setRange(10, 2000)
        self.preview_rows.setValue(200)
        self.preview_rows.valueChanged.connect(self._refresh_preview)
        layout.addWidget(self.preview_rows_label)
        layout.addWidget(self.preview_rows)
        
        return layout
    
    def _create_data_preview_panel(self) -> QWidget:
        """建立資料預覽面板"""
        panel = QWidget()
        layout = QVBoxLayout(panel)
        
        # 資訊標籤
        self.info_label = QLabel("尚未載入資料。")
        self.info_label.setWordWrap(True)
        self.info_label.setStyleSheet("background-color: #f0f0f0; padding: 10px; border-radius: 5px;")
        layout.addWidget(self.info_label)
        
        # 資料預覽表格
        self.table = DataPreviewTable()
        layout.addWidget(self.table)
        
        return panel
    
    def _create_chart_panel(self) -> QWidget:
        """建立圖表面板"""
        panel = QWidget()
        layout = QVBoxLayout(panel)
        
        # 圖表控制元件
        self.chart_controls = ChartControls()
        self.chart_controls.btn_plot.clicked.connect(self._plot_chart)
        self.chart_controls.btn_export.clicked.connect(self._export_png)
        self.chart_controls.chart_type.currentIndexChanged.connect(self._on_chart_type_changed)
        self.chart_controls.x_combo.currentIndexChanged.connect(self._validate_plot_button)
        self.chart_controls.y_combo.currentIndexChanged.connect(self._validate_plot_button)
        
        # 控制列布局
        controls_layout = QHBoxLayout()
        controls_layout.addWidget(QLabel("圖表類型:"))
        controls_layout.addWidget(self.chart_controls.chart_type)
        controls_layout.addWidget(QLabel("X 軸:"))
        controls_layout.addWidget(self.chart_controls.x_combo)
        controls_layout.addWidget(QLabel("Y 軸:"))
        controls_layout.addWidget(self.chart_controls.y_combo)
        controls_layout.addWidget(self.chart_controls.btn_plot)
        controls_layout.addWidget(self.chart_controls.btn_export)
        controls_layout.addStretch(1)
        
        layout.addLayout(controls_layout)
        
        # 圖表畫布
        self.canvas = MplCanvas()
        layout.addWidget(self.canvas, 1)
        
        return panel
    
    def _open_file(self):
        """開啟檔案對話框"""
        path, _ = QFileDialog.getOpenFileName(
            self,
            "開啟資料檔案",
            "",
            "資料檔案 (*.csv *.xlsx);;CSV (*.csv);;Excel (*.xlsx)"
        )
        
        if not path:
            return
        
        self.current_path = path
        self._load_file(path)
    
    def _load_file(self, file_path: str, sheet_name: Optional[str] = None):
        """載入檔案"""
        try:
            df, sheet_names = DataLoader.load_file(file_path, sheet_name)
            
            if df is None or df.empty:
                QMessageBox.warning(self, "警告", "檔案載入成功，但資料為空。")
                return
            
            self.df = df
            
            # 推斷欄位型別
            self.column_types = TypeInference.infer_all_columns(df)
            
            # 處理 Excel Sheet 選擇
            if sheet_names is not None:
                self.sheet_label.setVisible(True)
                self.sheet_combo.setVisible(True)
                self.sheet_combo.blockSignals(True)
                self.sheet_combo.clear()
                self.sheet_combo.addItems(sheet_names)
                self.sheet_combo.blockSignals(False)
            else:
                self.sheet_label.setVisible(False)
                self.sheet_combo.setVisible(False)
            
            # 更新 UI
            self._after_load()
            
        except Exception as e:
            QMessageBox.critical(
                self,
                "載入失敗",
                f"無法載入檔案:\n{str(e)}\n\n請確認檔案格式正確。"
            )
    
    def _load_selected_sheet(self):
        """載入選中的 Excel Sheet"""
        if not self.current_path or not self.current_path.lower().endswith(".xlsx"):
            return
        
        sheet = self.sheet_combo.currentText()
        if not sheet:
            return
        
        self._load_file(self.current_path, sheet)
    
    def _after_load(self):
        """資料載入後的處理"""
        if self.df is None or self.df.empty:
            return
        
        # 更新欄位選項
        self._update_column_options()
        
        # 更新資訊顯示
        self._refresh_info()
        
        # 更新預覽
        self._refresh_preview()
        
        # 啟用匯出按鈕
        self.chart_controls.set_export_enabled(True)
        
        # 驗證繪製按鈕
        self._validate_plot_button()
    
    def _update_column_options(self):
        """更新欄位選項（根據圖表類型過濾）"""
        if self.df is None:
            return
        
        chart_type = self.chart_controls.chart_type.currentText()
        all_columns = list(self.df.columns.astype(str))
        
        if chart_type == "Histogram":
            # Histogram 只需要數值欄位作為 X
            numeric_cols = TypeInference.get_numeric_columns(self.column_types)
            self.chart_controls.update_column_options(numeric_cols, [])
            self.chart_controls.y_combo.setVisible(False)
        elif chart_type == "Line":
            # Line: X 可以是任何欄位，Y 必須是數值
            numeric_cols = TypeInference.get_numeric_columns(self.column_types)
            self.chart_controls.update_column_options(all_columns, numeric_cols)
            self.chart_controls.y_combo.setVisible(True)
        elif chart_type == "Bar":
            # Bar: X 應該是分類，Y 必須是數值
            categorical_cols = TypeInference.get_categorical_columns(self.column_types)
            numeric_cols = TypeInference.get_numeric_columns(self.column_types)
            # 如果沒有分類欄位，允許使用所有欄位
            x_options = categorical_cols if categorical_cols else all_columns
            self.chart_controls.update_column_options(x_options, numeric_cols)
            self.chart_controls.y_combo.setVisible(True)
        elif chart_type == "Scatter":
            # Scatter: X 和 Y 都必須是數值
            numeric_cols = TypeInference.get_numeric_columns(self.column_types)
            self.chart_controls.update_column_options(numeric_cols, numeric_cols)
            self.chart_controls.y_combo.setVisible(True)
    
    def _on_chart_type_changed(self):
        """圖表類型改變時的處理"""
        self._update_column_options()
        self._validate_plot_button()
    
    def _validate_plot_button(self):
        """驗證並更新繪製按鈕狀態"""
        if self.df is None or self.df.empty:
            self.chart_controls.set_plot_enabled(False)
            return
        
        x_col, y_col = self.chart_controls.get_selected_columns()
        chart_type = self.chart_controls.chart_type.currentText()
        
        is_valid, _ = Visualization.validate_chart_params(
            self.df, chart_type, x_col, y_col
        )
        
        self.chart_controls.set_plot_enabled(is_valid)
    
    def _refresh_info(self):
        """更新資訊標籤"""
        if self.df is None:
            return
        
        metadata = DataInspector.get_metadata(self.df, self.column_types)
        info_text = DataInspector.format_metadata_text(metadata)
        self.info_label.setText(info_text)
    
    def _refresh_preview(self):
        """更新資料預覽"""
        if self.df is None:
            return
        
        n_rows = self.preview_rows.value()
        preview_df = DataInspector.get_preview_data(self.df, n_rows)
        self.table.update_data(preview_df)
    
    def _plot_chart(self):
        """繪製圖表"""
        if self.df is None or self.df.empty:
            QMessageBox.warning(self, "警告", "請先載入資料。")
            return
        
        chart_type = self.chart_controls.chart_type.currentText()
        x_col, y_col = self.chart_controls.get_selected_columns()
        
        # 驗證參數
        is_valid, error_msg = Visualization.validate_chart_params(
            self.df, chart_type, x_col, y_col
        )
        
        if not is_valid:
            QMessageBox.warning(self, "參數錯誤", error_msg or "無法繪製圖表。")
            return
        
        try:
            Visualization.plot_chart(
                self.canvas.fig,
                self.canvas.ax,
                self.df,
                chart_type,
                x_col,
                y_col
            )
            self.canvas.draw()
        except Exception as e:
            QMessageBox.critical(
                self,
                "繪圖失敗",
                f"無法繪製圖表:\n{str(e)}"
            )
    
    def _export_png(self):
        """匯出 PNG"""
        path, _ = QFileDialog.getSaveFileName(
            self,
            "儲存圖表",
            "chart.png",
            "PNG (*.png)"
        )
        
        if not path:
            return
        
        try:
            Export.export_chart_png(self.canvas.fig, path)
            QMessageBox.information(self, "成功", f"圖表已匯出至:\n{path}")
        except Exception as e:
            QMessageBox.critical(
                self,
                "匯出失敗",
                f"無法匯出圖表:\n{str(e)}"
            )
    
    def _update_ui_state(self):
        """更新 UI 狀態（初始狀態）"""
        self.chart_controls.set_plot_enabled(False)
        self.chart_controls.set_export_enabled(False)


def main():
    """主函數"""
    app = QApplication(sys.argv)
    
    # 設定應用程式樣式
    app.setStyle("Fusion")
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()


"""
GUI 元件模組
定義可重用的 GUI 元件
"""
import pandas as pd
from typing import Optional, Tuple
from PyQt6.QtWidgets import (
    QTableWidget, QTableWidgetItem, QLabel, QComboBox, QPushButton,
    QSpinBox, QHBoxLayout, QVBoxLayout
)
from PyQt6.QtCore import Qt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class MplCanvas(FigureCanvas):
    """Matplotlib 畫布元件"""
    
    def __init__(self, parent=None):
        self.fig = Figure(figsize=(8, 6))
        self.ax = self.fig.add_subplot(111)
        super().__init__(self.fig)
        self.setParent(parent)


class DataPreviewTable(QTableWidget):
    """資料預覽表格"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setEditTriggers(QTableWidget.NoEditTriggers)  # 不可編輯
        self.setSelectionBehavior(QTableWidget.SelectRows)
        self.setAlternatingRowColors(True)
    
    def update_data(self, df: pd.DataFrame):
        """更新表格資料"""
        if df is None or df.empty:
            self.setRowCount(0)
            self.setColumnCount(0)
            return
        
        self.setRowCount(len(df))
        self.setColumnCount(len(df.columns))
        self.setHorizontalHeaderLabels([str(c) for c in df.columns])
        
        for r in range(len(df)):
            for c in range(len(df.columns)):
                val = df.iat[r, c]
                item = QTableWidgetItem("" if pd.isna(val) else str(val))
                item.setFlags(item.flags() ^ Qt.ItemIsEditable)
                self.setItem(r, c, item)
        
        self.resizeColumnsToContents()


class ChartControls:
    """圖表控制元件群組"""
    
    def __init__(self):
        self.chart_type = QComboBox()
        self.chart_type.addItems(["Line", "Bar", "Scatter", "Histogram"])
        
        self.x_combo = QComboBox()
        self.y_combo = QComboBox()
        
        self.btn_plot = QPushButton("繪製圖表")
        self.btn_export = QPushButton("匯出 PNG")
        self.btn_export.setEnabled(False)
    
    def update_column_options(self, x_options: list, y_options: list):
        """更新 X/Y 下拉選單選項"""
        self.x_combo.blockSignals(True)
        self.y_combo.blockSignals(True)
        
        self.x_combo.clear()
        self.y_combo.clear()
        
        self.x_combo.addItems(x_options)
        self.y_combo.addItems(y_options)
        
        self.x_combo.blockSignals(False)
        self.y_combo.blockSignals(False)
    
    def get_selected_columns(self) -> Tuple[str, Optional[str]]:
        """取得選中的欄位"""
        x_col = self.x_combo.currentText() if self.x_combo.count() > 0 else ""
        y_col = self.y_combo.currentText() if self.y_combo.count() > 0 else None
        
        chart_type = self.chart_type.currentText()
        if chart_type == "Histogram":
            y_col = None
        
        return x_col, y_col
    
    def set_plot_enabled(self, enabled: bool):
        """設定繪製按鈕是否啟用"""
        self.btn_plot.setEnabled(enabled)
    
    def set_export_enabled(self, enabled: bool):
        """設定匯出按鈕是否啟用"""
        self.btn_export.setEnabled(enabled)


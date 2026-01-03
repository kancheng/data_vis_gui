"""
匯出模組
處理圖表和資料的匯出
"""
from matplotlib.figure import Figure
import pandas as pd
from typing import Optional


class Export:
    """匯出功能"""
    
    @staticmethod
    def export_chart_png(fig: Figure, file_path: str, dpi: int = 200) -> None:
        """
        匯出圖表為 PNG
        
        Args:
            fig: matplotlib Figure 物件
            file_path: 儲存路徑
            dpi: 解析度（預設 200）
        """
        try:
            fig.savefig(file_path, dpi=dpi, bbox_inches='tight', facecolor='white')
        except Exception as e:
            raise Exception(f"匯出 PNG 失敗: {str(e)}")
    
    @staticmethod
    def export_chart_pdf(fig: Figure, file_path: str) -> None:
        """
        匯出圖表為 PDF（Phase 2 功能）
        
        Args:
            fig: matplotlib Figure 物件
            file_path: 儲存路徑
        """
        try:
            fig.savefig(file_path, format='pdf', bbox_inches='tight', facecolor='white')
        except Exception as e:
            raise Exception(f"匯出 PDF 失敗: {str(e)}")
    
    @staticmethod
    def export_summary_csv(df: pd.DataFrame, file_path: str) -> None:
        """
        匯出資料摘要為 CSV（Phase 2 功能）
        
        Args:
            df: 要匯出的 DataFrame
            file_path: 儲存路徑
        """
        try:
            df.to_csv(file_path, index=False, encoding='utf-8-sig')
        except Exception as e:
            raise Exception(f"匯出 CSV 失敗: {str(e)}")


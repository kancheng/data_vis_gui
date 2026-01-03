"""
資料檢查模組
提供資料元數據和統計資訊
"""
import pandas as pd
from typing import Dict, Any
from type_inference import TypeInference, ColumnType


class DataInspector:
    """資料檢查器"""
    
    @staticmethod
    def get_metadata(df: pd.DataFrame, column_types: Dict[str, ColumnType]) -> Dict[str, Any]:
        """
        取得資料元數據
        返回包含行數、列數、缺失值、型別等資訊的字典
        """
        if df is None or df.empty:
            return {
                'row_count': 0,
                'column_count': 0,
                'missing_total': 0,
                'columns': {}
            }
        
        n_rows, n_cols = df.shape
        na_total = int(df.isna().sum().sum())
        
        # 每欄位的詳細資訊
        columns_info = {}
        for col in df.columns:
            col_type = column_types.get(col, ColumnType.UNKNOWN)
            na_count = int(df[col].isna().sum())
            unique_count = df[col].nunique()
            dtype = str(df[col].dtype)
            
            columns_info[col] = {
                'type': col_type.value,
                'missing_count': na_count,
                'unique_count': unique_count,
                'dtype': dtype
            }
        
        return {
            'row_count': n_rows,
            'column_count': n_cols,
            'missing_total': na_total,
            'columns': columns_info
        }
    
    @staticmethod
    def format_metadata_text(metadata: Dict[str, Any]) -> str:
        """
        將元數據格式化為可顯示的文字
        """
        lines = [
            f"行數: {metadata['row_count']} | 列數: {metadata['column_count']} | 缺失值總數: {metadata['missing_total']}",
            ""
        ]
        
        # 顯示前 10 個欄位的詳細資訊
        columns_info = metadata['columns']
        shown_cols = list(columns_info.keys())[:10]
        
        for col in shown_cols:
            info = columns_info[col]
            lines.append(
                f"{col}: {info['type']} | 缺失: {info['missing_count']} | "
                f"唯一值: {info['unique_count']} | dtype: {info['dtype']}"
            )
        
        if len(columns_info) > 10:
            lines.append(f"... 還有 {len(columns_info) - 10} 個欄位")
        
        return "\n".join(lines)
    
    @staticmethod
    def get_preview_data(df: pd.DataFrame, n_rows: int = 200) -> pd.DataFrame:
        """
        取得預覽資料（前 N 行）
        """
        if df is None or df.empty:
            return pd.DataFrame()
        return df.head(n_rows)


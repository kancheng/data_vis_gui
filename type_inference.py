"""
欄位型別推斷模組
自動推斷每個欄位的資料型別
"""
import pandas as pd
from typing import Dict, List
from enum import Enum


class ColumnType(Enum):
    """欄位型別枚舉"""
    NUMERIC = "numeric"
    CATEGORICAL = "categorical"
    DATETIME = "datetime"
    MIXED = "mixed"
    UNKNOWN = "unknown"


class TypeInference:
    """欄位型別推斷器"""
    
    # 數值轉換成功率閾值
    NUMERIC_THRESHOLD = 0.8
    # 分類變數唯一值數量閾值（超過此數量視為非分類）
    CATEGORICAL_MAX_UNIQUE = 1000
    
    @staticmethod
    def infer_column_type(series: pd.Series) -> ColumnType:
        """
        推斷單一欄位的型別
        策略：
        1. 嘗試轉 numeric（成功率 > 80%）
        2. 嘗試 datetime
        3. fallback 為 categorical
        """
        if series.empty:
            return ColumnType.UNKNOWN
        
        # 移除 NaN
        non_null = series.dropna()
        if len(non_null) == 0:
            return ColumnType.UNKNOWN
        
        total_count = len(non_null)
        
        # 1. 嘗試轉 numeric
        numeric_series = pd.to_numeric(non_null, errors='coerce')
        numeric_count = numeric_series.notna().sum()
        numeric_ratio = numeric_count / total_count if total_count > 0 else 0
        
        if numeric_ratio >= TypeInference.NUMERIC_THRESHOLD:
            return ColumnType.NUMERIC
        
        # 2. 嘗試 datetime
        datetime_count = 0
        for val in non_null.head(100):  # 只檢查前 100 個值以提升效能
            try:
                pd.to_datetime(val)
                datetime_count += 1
            except:
                pass
        
        datetime_ratio = datetime_count / min(100, total_count) if total_count > 0 else 0
        if datetime_ratio >= TypeInference.NUMERIC_THRESHOLD:
            return ColumnType.DATETIME
        
        # 3. 檢查是否為分類變數
        unique_count = non_null.nunique()
        if unique_count <= TypeInference.CATEGORICAL_MAX_UNIQUE:
            return ColumnType.CATEGORICAL
        
        # 4. 混合型別
        if numeric_ratio > 0.2:  # 有部分數值
            return ColumnType.MIXED
        
        return ColumnType.CATEGORICAL
    
    @staticmethod
    def infer_all_columns(df: pd.DataFrame) -> Dict[str, ColumnType]:
        """
        推斷所有欄位的型別
        返回 {column_name: ColumnType}
        """
        result = {}
        for col in df.columns:
            result[col] = TypeInference.infer_column_type(df[col])
        return result
    
    @staticmethod
    def get_numeric_columns(column_types: Dict[str, ColumnType]) -> List[str]:
        """取得所有數值欄位名稱"""
        return [col for col, col_type in column_types.items() 
                if col_type == ColumnType.NUMERIC]
    
    @staticmethod
    def get_categorical_columns(column_types: Dict[str, ColumnType]) -> List[str]:
        """取得所有分類欄位名稱"""
        return [col for col, col_type in column_types.items() 
                if col_type == ColumnType.CATEGORICAL]
    
    @staticmethod
    def get_datetime_columns(column_types: Dict[str, ColumnType]) -> List[str]:
        """取得所有日期時間欄位名稱"""
        return [col for col, col_type in column_types.items() 
                if col_type == ColumnType.DATETIME]
    
    @staticmethod
    def is_valid_for_chart(chart_type: str, x_type: ColumnType, y_type: Optional[ColumnType] = None) -> bool:
        """
        檢查欄位型別是否適合指定的圖表類型
        """
        if chart_type == "Histogram":
            return x_type == ColumnType.NUMERIC
        elif chart_type == "Line":
            return y_type == ColumnType.NUMERIC if y_type else False
        elif chart_type == "Bar":
            return (x_type in [ColumnType.CATEGORICAL, ColumnType.DATETIME] and 
                    y_type == ColumnType.NUMERIC if y_type else False)
        elif chart_type == "Scatter":
            return (x_type == ColumnType.NUMERIC and 
                    y_type == ColumnType.NUMERIC if y_type else False)
        return False


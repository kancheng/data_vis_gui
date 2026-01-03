"""
視覺化模組
處理圖表的產生和繪製
"""
import pandas as pd
import numpy as np
from matplotlib.figure import Figure
from matplotlib.axes import Axes
from typing import Optional, Tuple
from type_inference import ColumnType


class Visualization:
    """圖表產生器"""
    
    @staticmethod
    def plot_chart(
        fig: Figure,
        ax: Axes,
        df: pd.DataFrame,
        chart_type: str,
        x_col: str,
        y_col: Optional[str] = None
    ) -> None:
        """
        在指定的 figure 和 axes 上繪製圖表
        
        Args:
            fig: matplotlib Figure 物件
            ax: matplotlib Axes 物件
            df: 資料 DataFrame
            chart_type: 圖表類型 ("Line", "Bar", "Scatter", "Histogram")
            x_col: X 軸欄位名稱
            y_col: Y 軸欄位名稱（Histogram 時為 None）
        """
        ax.clear()
        
        try:
            if chart_type == "Histogram":
                # 直方圖只需要 X 欄位（必須是數值）
                s = pd.to_numeric(df[x_col], errors='coerce').dropna()
                if len(s) == 0:
                    raise ValueError(f"欄位 '{x_col}' 沒有有效的數值資料")
                
                ax.hist(s.values, bins=30, edgecolor='black', alpha=0.7)
                ax.set_xlabel(x_col)
                ax.set_ylabel("Count")
                ax.set_title(f"Histogram: {x_col}")
                
            else:
                # 其他圖表需要 X 和 Y 欄位
                if y_col is None:
                    raise ValueError("此圖表類型需要 Y 軸欄位")
                
                x = df[x_col]
                y = pd.to_numeric(df[y_col], errors='coerce')
                
                # 對齊有效資料（移除 NaN）
                mask = ~y.isna()
                x2 = x[mask]
                y2 = y[mask]
                
                if len(x2) == 0 or len(y2) == 0:
                    raise ValueError(f"欄位 '{x_col}' 或 '{y_col}' 沒有有效的資料")
                
                if chart_type == "Line":
                    ax.plot(x2.values, y2.values, marker='o', markersize=3, linewidth=1.5)
                    ax.set_xlabel(x_col)
                    ax.set_ylabel(y_col)
                    ax.set_title(f"Line Chart: {x_col} vs {y_col}")
                    ax.grid(True, alpha=0.3)
                    
                elif chart_type == "Bar":
                    # Bar chart 需要處理 X 軸標籤
                    # 如果 X 值太多，只顯示部分
                    if len(x2) > 50:
                        # 取前 50 個
                        x2 = x2.head(50)
                        y2 = y2.head(50)
                    
                    ax.bar(range(len(x2)), y2.values, edgecolor='black', alpha=0.7)
                    ax.set_xlabel(x_col)
                    ax.set_ylabel(y_col)
                    ax.set_title(f"Bar Chart: {x_col} vs {y_col}")
                    
                    # 設定 X 軸標籤（如果標籤不太長）
                    if len(x2) <= 20:
                        ax.set_xticks(range(len(x2)))
                        ax.set_xticklabels([str(v) for v in x2.values], rotation=45, ha='right')
                    else:
                        ax.set_xticks([])
                    
                elif chart_type == "Scatter":
                    ax.scatter(x2.values, y2.values, alpha=0.6, s=20)
                    ax.set_xlabel(x_col)
                    ax.set_ylabel(y_col)
                    ax.set_title(f"Scatter Plot: {x_col} vs {y_col}")
                    ax.grid(True, alpha=0.3)
                
            fig.tight_layout()
            
        except Exception as e:
            raise Exception(f"繪製圖表失敗: {str(e)}")
    
    @staticmethod
    def validate_chart_params(
        df: pd.DataFrame,
        chart_type: str,
        x_col: str,
        y_col: Optional[str] = None
    ) -> Tuple[bool, Optional[str]]:
        """
        驗證圖表參數是否有效
        返回 (is_valid, error_message)
        """
        if df is None or df.empty:
            return False, "資料為空"
        
        if x_col not in df.columns:
            return False, f"欄位 '{x_col}' 不存在"
        
        if chart_type == "Histogram":
            # 檢查是否為數值欄位
            s = pd.to_numeric(df[x_col], errors='coerce')
            if s.notna().sum() == 0:
                return False, f"欄位 '{x_col}' 沒有有效的數值資料"
            return True, None
        
        if y_col is None:
            return False, "此圖表類型需要 Y 軸欄位"
        
        if y_col not in df.columns:
            return False, f"欄位 '{y_col}' 不存在"
        
        # 檢查 Y 欄位是否為數值
        y = pd.to_numeric(df[y_col], errors='coerce')
        if y.notna().sum() == 0:
            return False, f"欄位 '{y_col}' 沒有有效的數值資料"
        
        return True, None


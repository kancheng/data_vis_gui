"""
資料載入模組
處理 CSV 和 Excel 檔案的載入
"""
import os
import pandas as pd
from typing import Optional, List, Tuple


class DataLoader:
    """處理資料檔案載入"""
    
    @staticmethod
    def detect_delimiter(file_path: str) -> str:
        """自動偵測 CSV 分隔符號"""
        with open(file_path, 'r', encoding='utf-8-sig') as f:
            first_line = f.readline()
            if '\t' in first_line:
                return '\t'
            elif ';' in first_line:
                return ';'
            else:
                return ','
    
    @staticmethod
    def load_csv(file_path: str) -> pd.DataFrame:
        """
        載入 CSV 檔案
        支援 UTF-8, UTF-8-BOM
        自動偵測分隔符號
        """
        try:
            delimiter = DataLoader.detect_delimiter(file_path)
            # 嘗試多種編碼
            encodings = ['utf-8-sig', 'utf-8', 'gbk', 'big5']
            df = None
            last_error = None
            
            for encoding in encodings:
                try:
                    df = pd.read_csv(
                        file_path,
                        encoding=encoding,
                        delimiter=delimiter,
                        on_bad_lines='skip',  # 跳過不規則行
                        low_memory=False
                    )
                    break
                except Exception as e:
                    last_error = e
                    continue
            
            if df is None:
                raise Exception(f"無法讀取檔案，嘗試的編碼都失敗。最後錯誤: {last_error}")
            
            return df
        except Exception as e:
            raise Exception(f"載入 CSV 失敗: {str(e)}")
    
    @staticmethod
    def load_excel(file_path: str, sheet_name: Optional[str] = None) -> Tuple[pd.DataFrame, List[str]]:
        """
        載入 Excel 檔案
        返回 (DataFrame, sheet_names)
        """
        try:
            xls = pd.ExcelFile(file_path, engine='openpyxl')
            sheet_names = xls.sheet_names
            
            if sheet_name is None:
                sheet_name = sheet_names[0]
            
            df = pd.read_excel(
                file_path,
                sheet_name=sheet_name,
                engine='openpyxl'
            )
            
            return df, sheet_names
        except Exception as e:
            raise Exception(f"載入 Excel 失敗: {str(e)}")
    
    @staticmethod
    def load_file(file_path: str, sheet_name: Optional[str] = None) -> Tuple[pd.DataFrame, Optional[List[str]]]:
        """
        統一載入介面
        返回 (DataFrame, sheet_names)
        sheet_names 為 None 表示是 CSV
        """
        ext = os.path.splitext(file_path)[1].lower()
        
        if ext == '.csv':
            df = DataLoader.load_csv(file_path)
            return df, None
        elif ext in ['.xlsx', '.xls']:
            df, sheet_names = DataLoader.load_excel(file_path, sheet_name)
            return df, sheet_names
        else:
            raise Exception(f"不支援的檔案格式: {ext}。僅支援 CSV 和 Excel (.xlsx)")


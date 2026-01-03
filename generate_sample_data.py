"""
產生範例數據的腳本
用於測試 DataViz Desktop Analyzer
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# 設定隨機種子以確保可重現性
np.random.seed(42)

# ========== 範例數據 1: 銷售數據 (CSV) ==========
print("產生範例數據 1: 銷售數據 (sales_data.csv)...")

# 生成日期範圍
start_date = datetime(2023, 1, 1)
dates = [start_date + timedelta(days=x) for x in range(365)]

# 生成銷售數據
sales_data = {
    '日期': dates,
    '產品類別': np.random.choice(['電子產品', '服飾', '食品', '書籍', '家具'], size=365),
    '銷售額': np.random.normal(50000, 15000, 365).round(2),
    '數量': np.random.randint(10, 500, 365),
    '地區': np.random.choice(['北部', '中部', '南部', '東部'], size=365),
    '客戶評分': np.random.choice([1, 2, 3, 4, 5], size=365, p=[0.05, 0.1, 0.15, 0.3, 0.4]),
    '成本': np.random.normal(30000, 10000, 365).round(2),
}

df_sales = pd.DataFrame(sales_data)

# 添加一些缺失值（模擬真實數據）
missing_indices = np.random.choice(df_sales.index, size=20, replace=False)
df_sales.loc[missing_indices, '銷售額'] = np.nan
df_sales.loc[missing_indices[:10], '數量'] = np.nan

# 計算利潤
df_sales['利潤'] = (df_sales['銷售額'] - df_sales['成本']).round(2)

# 儲存為 CSV
df_sales.to_csv('sample_data/sales_data.csv', index=False, encoding='utf-8-sig')
print("[OK] 已產生: sample_data/sales_data.csv")

# ========== 範例數據 2: 實驗數據 (CSV) ==========
print("\n產生範例數據 2: 實驗數據 (experiment_data.csv)...")

# 生成實驗數據
experiment_data = {
    '實驗編號': [f'EXP-{i:03d}' for i in range(1, 101)],
    '溫度': np.random.normal(25, 5, 100).round(1),
    '壓力': np.random.normal(101.3, 10, 100).round(2),
    '反應時間': np.random.exponential(30, 100).round(2),
    '產量': np.random.gamma(2, 50, 100).round(2),
    '催化劑類型': np.random.choice(['A型', 'B型', 'C型'], size=100, p=[0.4, 0.4, 0.2]),
    '純度': np.random.beta(8, 2, 100).round(3),
    '批次': np.random.choice(['批次1', '批次2', '批次3', '批次4'], size=100),
}

df_experiment = pd.DataFrame(experiment_data)

# 添加一些缺失值
missing_indices = np.random.choice(df_experiment.index, size=15, replace=False)
df_experiment.loc[missing_indices, '產量'] = np.nan
df_experiment.loc[missing_indices[:8], '純度'] = np.nan

df_experiment.to_csv('sample_data/experiment_data.csv', index=False, encoding='utf-8-sig')
print("[OK] 已產生: sample_data/experiment_data.csv")

# ========== 範例數據 3: 學生成績 (Excel - 多 Sheet) ==========
print("\n產生範例數據 3: 學生成績 (student_grades.xlsx)...")

# Sheet 1: 學生成績
student_names = [f'學生{i:03d}' for i in range(1, 51)]
grades_data = {
    '學號': [f'S{i:04d}' for i in range(1001, 1051)],
    '姓名': student_names,
    '班級': np.random.choice(['A班', 'B班', 'C班'], size=50),
    '數學': np.random.normal(75, 15, 50).round(1),
    '英文': np.random.normal(80, 12, 50).round(1),
    '物理': np.random.normal(70, 18, 50).round(1),
    '化學': np.random.normal(72, 16, 50).round(1),
    '生物': np.random.normal(78, 14, 50).round(1),
}

df_grades = pd.DataFrame(grades_data)
df_grades['總分'] = df_grades[['數學', '英文', '物理', '化學', '生物']].sum(axis=1).round(1)
df_grades['平均'] = (df_grades['總分'] / 5).round(2)

# Sheet 2: 出勤記錄
attendance_data = {
    '學號': [f'S{i:04d}' for i in range(1001, 1051)],
    '姓名': student_names,
    '出席天數': np.random.randint(80, 100, 50),
    '請假天數': np.random.randint(0, 10, 50),
    '遲到次數': np.random.randint(0, 15, 50),
    '缺席天數': np.random.randint(0, 5, 50),
}

df_attendance = pd.DataFrame(attendance_data)
df_attendance['出勤率'] = (df_attendance['出席天數'] / 100 * 100).round(2)

# Sheet 3: 統計摘要
summary_data = {
    '科目': ['數學', '英文', '物理', '化學', '生物'],
    '平均分數': [
        df_grades['數學'].mean(),
        df_grades['英文'].mean(),
        df_grades['物理'].mean(),
        df_grades['化學'].mean(),
        df_grades['生物'].mean(),
    ],
    '最高分': [
        df_grades['數學'].max(),
        df_grades['英文'].max(),
        df_grades['物理'].max(),
        df_grades['化學'].max(),
        df_grades['生物'].max(),
    ],
    '最低分': [
        df_grades['數學'].min(),
        df_grades['英文'].min(),
        df_grades['物理'].min(),
        df_grades['化學'].min(),
        df_grades['生物'].min(),
    ],
    '標準差': [
        df_grades['數學'].std(),
        df_grades['英文'].std(),
        df_grades['物理'].std(),
        df_grades['化學'].std(),
        df_grades['生物'].std(),
    ],
}

df_summary = pd.DataFrame(summary_data)

# 儲存為 Excel（多個 Sheet）
with pd.ExcelWriter('sample_data/student_grades.xlsx', engine='openpyxl') as writer:
    df_grades.to_excel(writer, sheet_name='學生成績', index=False)
    df_attendance.to_excel(writer, sheet_name='出勤記錄', index=False)
    df_summary.to_excel(writer, sheet_name='統計摘要', index=False)

print("[OK] 已產生: sample_data/student_grades.xlsx (包含 3 個 Sheet)")

# ========== 範例數據 4: 簡單數值數據 (CSV) ==========
print("\n產生範例數據 4: 簡單數值數據 (simple_data.csv)...")

simple_data = {
    'X': np.linspace(0, 100, 50),
    'Y1': np.sin(np.linspace(0, 4*np.pi, 50)) * 10 + 50,
    'Y2': np.cos(np.linspace(0, 4*np.pi, 50)) * 10 + 50,
    'Y3': np.linspace(0, 100, 50) + np.random.normal(0, 5, 50),
}

df_simple = pd.DataFrame(simple_data)
df_simple.to_csv('sample_data/simple_data.csv', index=False, encoding='utf-8-sig')
print("[OK] 已產生: sample_data/simple_data.csv")

# ========== 範例數據 5: 製造數據 (Excel) ==========
print("\n產生範例數據 5: 製造數據 (manufacturing_data.xlsx)...")

# 生成時間序列數據
time_points = pd.date_range('2024-01-01', periods=200, freq='D')
manufacturing_data = {
    '日期': time_points,
    '生產線': np.random.choice(['生產線A', '生產線B', '生產線C'], size=200),
    '產量': np.random.normal(1000, 200, 200).round(0),
    '良品率': np.random.beta(9, 1, 200).round(3) * 100,
    '不良品數': np.random.poisson(5, 200),
    '機器運行時間': np.random.normal(20, 2, 200).round(1),
    '能耗': np.random.normal(500, 50, 200).round(2),
}

df_manufacturing = pd.DataFrame(manufacturing_data)
df_manufacturing['良品數'] = (df_manufacturing['產量'] * df_manufacturing['良品率'] / 100).round(0)

# 添加一些缺失值
missing_indices = np.random.choice(df_manufacturing.index, size=25, replace=False)
df_manufacturing.loc[missing_indices, '能耗'] = np.nan

df_manufacturing.to_excel('sample_data/manufacturing_data.xlsx', index=False, engine='openpyxl')
print("[OK] 已產生: sample_data/manufacturing_data.xlsx")

print("\n" + "="*50)
print("所有範例數據已產生完成！")
print("="*50)
print("\n檔案位置: sample_data/ 目錄")
print("\n可用於測試的圖表類型：")
print("  - sales_data.csv: Line, Bar, Scatter, Histogram")
print("  - experiment_data.csv: Scatter, Histogram")
print("  - student_grades.xlsx: 多種圖表（3個Sheet）")
print("  - simple_data.csv: Line, Scatter")
print("  - manufacturing_data.xlsx: Line, Bar, Scatter, Histogram")


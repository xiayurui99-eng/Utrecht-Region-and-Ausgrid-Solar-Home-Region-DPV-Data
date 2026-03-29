import pandas as pd
import numpy as np

# 读取三个parquet文件
print("=" * 80)
print("开始读取文件...")
print("=" * 80)

# 1. 读取天气数据
print("\n【1. 天气数据 - weather (1).parquet】")
print("-" * 80)
weather_df = pd.read_parquet('weather (1).parquet')
print(f"数据形状: {weather_df.shape} (行数: {weather_df.shape[0]}, 列数: {weather_df.shape[1]})")
print(f"\n列名:")
print(weather_df.columns.tolist())
print(f"\n数据类型:")
print(weather_df.dtypes)
print(f"\n前5行数据:")
print(weather_df.head())
print(f"\n基本统计信息:")
print(weather_df.describe())
print(f"\n缺失值统计:")
print(weather_df.isnull().sum())

# 2. 读取光伏功率数据
print("\n\n【2. 光伏功率数据 - generation.parquet】")
print("-" * 80)
generation_df = pd.read_parquet('filtered_175ids_2017.parquet')
print(f"数据形状: {generation_df.shape} (行数: {generation_df.shape[0]}, 列数: {generation_df.shape[1]})")
print(f"\n列名:")
print(generation_df.columns.tolist())
print(f"\n数据类型:")
print(generation_df.dtypes)
print(f"\n前5行数据:")
print(generation_df.head())
print(f"\n基本统计信息:")
print(generation_df.describe())
print(f"\n缺失值统计:")
print(generation_df.isnull().sum())

# 3. 读取元数据
print("\n\n【3. 元数据 - metadata.parquet】")
print("-" * 80)
metadata_df = pd.read_parquet('metadata.parquet')
print(f"数据形状: {metadata_df.shape} (行数: {metadata_df.shape[0]}, 列数: {metadata_df.shape[1]})")
print(f"\n列名:")
print(metadata_df.columns.tolist())
print(f"\n数据类型:")
print(metadata_df.dtypes)
print(f"\n完整数据:")
print(metadata_df)

# 4. 数据关系分析
print("\n\n【4. 数据关系分析】")
print("-" * 80)

# 检查是否有共同的列（如站点ID、时间戳等）
print("天气数据列:", weather_df.columns.tolist())
print("光伏数据列:", generation_df.columns.tolist())
print("元数据列:", metadata_df.columns.tolist())

# 如果有时间列，显示时间范围
for name, df in [("天气数据", weather_df), ("光伏数据", generation_df)]:
    time_cols = [col for col in df.columns if 'time' in col.lower() or 'date' in col.lower()]
    if time_cols:
        print(f"\n{name}的时间列: {time_cols}")
        for col in time_cols:
            if pd.api.types.is_datetime64_any_dtype(df[col]):
                print(f"  {col}: {df[col].min()} 到 {df[col].max()}")

# 如果有站点ID列，显示站点信息
for name, df in [("天气数据", weather_df), ("光伏数据", generation_df)]:
    id_cols = [col for col in df.columns if 'id' in col.lower() or 'site' in col.lower() or 'station' in col.lower()]
    if id_cols:
        print(f"\n{name}的站点列: {id_cols}")
        for col in id_cols:
            unique_count = df[col].nunique()
            print(f"  {col}: {unique_count} 个唯一值")
            if unique_count < 20:
                print(f"    值: {sorted(df[col].unique().tolist())}")

print("\n" + "=" * 80)
print("数据探索完成！")
print("=" * 80)
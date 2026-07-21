import pandas as pd

df2 = pd.read_excel('SP4N LAPOR! co data 11062026.xlsx', header=5)
print("\n=== SP4N LAPOR! Columns ===")
print(df2.columns.tolist())
print(df2.head(3).to_string())

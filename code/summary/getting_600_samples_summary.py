import pandas as pd

df = pd.read_csv("data_summary.csv")

print("Số dòng gốc:", len(df))

df_small = df.sample(n=600, random_state=42)

print("Số dòng sau khi giảm:", len(df_small))

df_small.to_csv("data_summary_600.csv", index=False)

print("Đã lưu file data_summary_600.csv")

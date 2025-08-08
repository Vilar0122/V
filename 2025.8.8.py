import pandas as pd

# 读取两个表格（假设都是 Excel 文件）
df1 = pd.read_excel("查开船.lsx")  # 你做的部分
df2 = pd.read_excel("查开船（1）.xlsx")  # 别人做的部分

# 直接上下合并（concat）
merged_df = pd.concat([df1, df2], ignore_index=True)

# 去重（基于所有列，或指定关键列）
merged_df = merged_df.drop_duplicates()  # 所有列完全相同才去重
# merged_df = merged_df.drop_duplicates(subset=["ID"])  # 按ID列去重

# 保存合并后的文件
merged_df.to_excel("merged_result.xlsx", index=False)
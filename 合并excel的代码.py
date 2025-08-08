import pandas as pd
df1 = pd.read_excel(r"C:\Users\V\Desktop\查开船.xlsx")
df2=pd.read_excel(r"C:\Users\V\Desktop\查开船 (1).xlsx")
merged_df = df1.copy()
merged_df["实际开航日期(ATD)"]=df1["实际开航日期(ATD)"].combine_first(df2["实际开航日期(ATD)"])
merged_df.to_excel(r"C:\Users\V\Desktop\合并结果.xlsx")
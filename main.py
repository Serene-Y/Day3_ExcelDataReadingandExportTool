import pandas as pd

df=pd.read_excel('D:\\BASIS-PyPr1-12\\Day3_Excel Data Reading and Export Tool\\text_folder\\student_scores.xlsx')
data=df.loc[[0,2]].values
print("读取指定行的数据：\n{0}".format(data))


def cal_new_column(df):
    df_c=df.iloc[:,1:4]
    row_mean = df_c.mean(axis=1).round(2)
    df["平均数"] = row_mean
    return df
df=cal_new_column(df)
print(df)

df.to_excel('text_folder\\student_scores_result.xlsx')
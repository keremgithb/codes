import pandas as pd
veri={
    'Yas': [2, 5, 10, 1, 8],
    'Kilometre': [20000, 75000, 150000, 12000, 110000]
}
df=pd.DataFrame(veri)

df_minmax=(df-df.min())/(df.max()-df.min())
df_zscore=(df-df.mean())/df.std()
print(df)
print(df_minmax)
print(df_zscore)

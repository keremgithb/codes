import numpy as np
import pandas as pd
veriler={
    'Musteri': ['Ahmet', 'Ayşe', 'Mehmet', 'Fatma', 'Ali'],
    'Yas': [25, np.nan, 30, 22, np.nan],
    'Harcama': [1200, 850, np.nan, 3000, 1500]
}
df=pd.DataFrame(veriler)
print(df)
print(df.isna().sum())
df_temiz = df.copy()
df_temiz['Yas'] = df_temiz["Yas"].fillna(df_temiz['Yas'].mean(), inplace=True)
df_temiz['Harcama'] = df_temiz["Harcama"].fillna(df_temiz['Harcama'].median(), inplace=True)
print(df_temiz)

import pandas as pd
veri={
'Calisan': ['Ali', 'Veli', 'Ayşe', 'Fatma', 'Ahmet', 'Mehmet', 'Can'],
'Maas': [25000, 27000, 24000, 26000, 28000, 250000, 23000]
}
df=pd.DataFrame(veri)

print(f"Maaş ortalaması:{df["Maas"].mean()}")
print(f"Maaş medyanı:{df["Maas"].median()}")

Q1=df['Maas'].quantile(0.25)
Q3=df['Maas'].quantile(0.75)
IQR=Q3-Q1
alt_sinir=Q1-1.5*IQR
ust_sinir = Q3+1.5*IQR
aykiri_degerler=df[(df['Maas']<alt_sinir) | (df['Maas']>ust_sinir)]
df_temiz=df[(df["Maas"]>=alt_sinir) & (df['Maas'] <= ust_sinir)].reset_index(drop=True)
print(f"Aykırı değerler:\n{aykiri_degerler}")

print(f"Temizlenmiş maaş ortalaması:{df_temiz["Maas"].mean()} (Fark:{df["Maas"].mean()-df_temiz["Maas"].mean()})")
print(f"Temizlenmiş maaş medyanı:{df_temiz["Maas"].median()} (Fark:{df["Maas"].median()-df_temiz["Maas"].median()})")

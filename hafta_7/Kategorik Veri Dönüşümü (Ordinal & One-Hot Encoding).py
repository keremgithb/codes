import pandas as pd
from sklearn.preprocessing import OneHotEncoder
veri={
'Egitim_Seviyesi': ['İlkokul', 'Lise', 'Üniversite', 'Lise', 'İlkokul'],
'Sehir': ['İstanbul', 'Ankara', 'İzmir', 'Ankara', 'İstanbul']   
}
df=pd.DataFrame(veri)
egitim_sirasi = {'İlkokul':0, 'Lise':1,'Üniversite':2}
df['Egitim_Seviyesi']=df['Egitim_Seviyesi'].map(egitim_sirasi)
encoder=OneHotEncoder(sparse_output=False,dtype=int)
sehir_encoded=encoder.fit_transform(df[['Sehir']])
sehir_sutun=encoder.get_feature_names_out(["Sehir"])
encoded_df=pd.DataFrame(sehir_encoded,columns=sehir_sutun)
df_tablo=pd.concat([df[['Egitim_Seviyesi']], encoded_df],axis=1)
print(df_tablo)

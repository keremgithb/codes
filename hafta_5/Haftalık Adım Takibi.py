import numpy as np
import pandas as pd
adimlar=np.array([8000, 12000, 6500, 10000, 15000, 4000, 9000])
print(f"Haftalık toplam adım sayınız: {np.sum(adimlar)} \n")
x={
    "Günler" : ['Pazartesi', 'Salı', 'Çarşamba', 'Perşembe', 'Cuma', 'Cumartesi', 'Pazar'],
    "Adım Sayısı" : adimlar
}

df=pd.DataFrame(x)
print(df)

print(f"\n 10.000 adımdan fazla attığınız günler: \n {df[df["Adım Sayısı"]>10000]}")

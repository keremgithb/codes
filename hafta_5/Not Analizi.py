import numpy as np
notlar=np.array([])
mevcut=int(input("Sınıf mevcudunu giriniz:"))
for i in range(mevcut):
    i+=1
    notlar=np.append(notlar, int(input(f"{i}. öğrencinin notunu giriniz: ")))
print(f"Sınıf ortalaması: {np.mean(notlar)}")
print(f"En yüksek not: {np.max(notlar)}")
print(f"En düşük not: {np.min(notlar)}")

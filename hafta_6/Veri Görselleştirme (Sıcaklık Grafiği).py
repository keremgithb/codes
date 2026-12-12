import matplotlib.pyplot as plt
gunler=["Pazartesi","Salı","Çarşamba","Perşembe","Cuma","Cumartesi","Pazar"]
sicaklik=[13,18,21,15,11,13,9]
plt.figure(figsize=(8,4))
plt.plot(gunler,sicaklik,color="red",marker="o")
plt.title("Haftalık Sıcaklık Grafiği")
plt.xlabel("Günler")
plt.ylabel("Sıcaklık")
plt.show()

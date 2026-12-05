import pandas as pd
meyveler={
    "Meyve" : ["Armut","Elma","Çilek","Muz"],
    "Fiyat" : [35,55,30,50],
    "Stok" : ["Var","Var","Yok","Var"]
}
df = pd.DataFrame(meyveler)
print(df)
print(f"Fiyatı 40'tan fazla olanlar: \n {df[df["Fiyat"]>40]}")

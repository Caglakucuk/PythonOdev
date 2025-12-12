#1
import pandas as pd

from numpy import False_
df= pd.read_csv("/Users/cagla/Downloads/weather_data.csv")
#2
print("--- İlk 5 Satır---")
print(df.head())
print("--- Son 5 Satır---")
print(df.tail())
print("--- İstatistiksel Özet---")
print(df.describe())
#3
print("---Date, City, Temperature sütunları---")
df_yeni = df[["Date","City", "Temperature"]];
print(df);
print("Sadece City, Temperature");
print(df[["City","Temperature"]]);
#4
print("30 dereceden yüksek sıcaklıklar");
hotweather = df[df["Temperature"] > 30];
print(hotweather);
print("Şehri Bursa olan kayıtlar")
Bursa= df[df["City"] == "Bursa"];
print(Bursa);
#5
print("Şehri İstanbul ve nem oranı 60'dan büyük olan kayıtlar")
istanbul = df[(df["City"] == "İstanbul") & (df["Humidity"] > 60)]
print(istanbul)
print("Ankara veya sıcaklığı 5 dereceden düşük olanlar")
ankara = df[(df["City"] == "Ankara") | (df["Temperature"] < 5)]
print(ankara)
print("Sıcaklığı 10 derece altında veya nemi 70 üzerinde")
sicakliknem = df[(df["Temperature"] < 10) | (df["Humidity"] > 70)]
print(sicakliknem)
#6
print("Azalan sıcak ilk 10 değer");
print(df.sort_values("Temperature", ascending= False).head(10));
print("Azalan Nem");
print(df.sort_values("Humidity", ascending=False));
print("Şehir alanına göre artan şekilde sırala");
print(df.sort_values("City", ascending=True))
#7
print("Fahrenazheit sütunu ekleme");
df["Temperature-F"] = (df["Temperature"] *9.5) + 32;
print("Feels Like adında yeni bir sütun oluştur");
df["FeelsLike"] = df["Temperature"] - (df["Humidity"]/100);
#8
print("Her şehirde kaç veri")
print(df.groupby("City")["City"].count());
print("Şehirlere göre ortalama sıcaklık analizi.")
ortalama = df.groupby("City")["Temperature"].mean()
print(ortalama);
#9
print("En yüksek sıcaklığın olduğu satır")
print(df[df["Temperature"] == df["Temperature"].max()])
print("En düşük nem oranının olduğu satır")
print(df[df["Humidity"] == df["Humidity"].min()])
#10
ortalama.to_excel("sehir_sicakliklari.xlsx")



import requests

API_KEY = "d5164254f375fff174fd4ca6ad9dd0e3(88)"  # daftar gratis di https://openweathermap.org/api
kota = input("Masukkan nama kota: ")

url = f"http://api.openweathermap.org/data/2.5/weather?q={kota}&appid={API_KEY}&units=metric&lang=id"
response = requests.get(url)
data = response.json()

if data["cod"] == 200:
    print(f"Cuaca di {kota}: {data['weather'][0]['description']}")
    print(f"Suhu: {data['main']['temp']}°C")
    print(f"Kelembaban: {data['main']['humidity']}%")
else:
    print("Kota tidak ditemukan.")

sekund = int(input("Sekundlarni kiriting: "))
soat = sekund // 3600
qoldiq = sekund % 3600
daqiqa = qoldiq // 60
soniya = qoldiq % 60
print(f"{soat} soat {daqiqa} daqiqa {soniya} sekund")
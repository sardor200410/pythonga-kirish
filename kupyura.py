summa = int(input("Summani kiriting: "))

k50 = summa // 50000
qoldiq = summa % 50000
k10 = qoldiq // 10000
qoldiq = qoldiq % 10000
k1 = qoldiq // 1000
qoldiq = qoldiq % 1000

print(f"50 000 so'mlik: {k50} ta")
print(f"10 000 so'mlik: {k10} ta")
print(f"1 000 so'mlik: {k1} ta")
if qoldiq > 0:
 print(f"Ajratilmagan qoldiq: {qoldiq} so'm")
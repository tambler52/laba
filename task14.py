stroka1 = input("Введите первый набор чисел через пробел: ")
stroka2 = input("Введите второй набор чисел через пробел: ")

chisla1 = stroka1.split()
chisla2 = stroka2.split()

spisok1 = []
for s in chisla1:
    spisok1.append(int(s))

spisok2 = []
for s in chisla2:
    spisok2.append(int(s))

print("Первый набор:", spisok1)
print("Второй набор:", spisok2)

obshie = []
for num in spisok1:
    if num in spisok2 and num not in obshie:
        obshie.append(num)
print("Общие числа:", obshie)

tolko_v_pervom = []
for num in spisok1:
    if num not in spisok2 and num not in tolko_v_pervom:
        tolko_v_pervom.append(num)

tolko_vo_vtorom = []
for num in spisok2:
    if num not in spisok1 and num not in tolko_vo_vtorom:
        tolko_vo_vtorom.append(num)

print("Есть только в первом наборе:", tolko_v_pervom)
print("Есть только во втором наборе:", tolko_vo_vtorom)

vse_krome_obshih = []
for num in spisok1:
    if num not in obshie and num not in vse_krome_obshih:
        vse_krome_obshih.append(num)
for num in spisok2:
    if num not in obshie and num not in vse_krome_obshih:
        vse_krome_obshih.append(num)

print("Все числа, кроме общих:", vse_krome_obshih)

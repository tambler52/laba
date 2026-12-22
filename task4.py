slovo = input("Введите строку: ").lower().replace(" ", "")
if slovo == slovo[::-1]:
    print("Палиндром")
else:
    print("Не палиндром")

#базовый класс игровой предмет атрибуты названия вес прочность название от 0 до 100 если прочность 0 предемет ломается его нельзя использовать
#классы наследники оружие броня аптечка 
#оружие добавляется показатель урона при использовании нсижается прочность
#броня добавляет показатель защиты при ударе поглащает урон и теряет прочность
# аптечка всё восстанавлвает
# менюшка
# класс пресонаж уоторый всё объединяет


class Predmet:
    def __init__(self, weight, name, prochnost):
        self.weight = weight
        self.name = name
        if prochnost > 100:
            prochnost = 100
        if prochnost < 0:
            prochnost = 0
        self.prochnost = prochnost

    def add_prochnost(self, value):
        self.prochnost = self.prochnost + value
        if self.prochnost > 100:
            self.prochnost = 100
        if self.prochnost < 0:
            self.prochnost = 0
        return self.prochnost

    def info(self):
        print(f"предмет {self.name} весит {self.weight} имеет прочность {self.prochnost}")


class Weapon(Predmet):
    def __init__(self, weight, name, prochnost, damage):
        super().__init__(weight, name, prochnost)
        self.damage = damage

    def shoot(self, value=None):
        if self.prochnost == 0:
            print(f"{self.name} сломан, использовать нельзя")
            return 0
        self.prochnost = self.prochnost - 10
        if self.prochnost < 0:
            self.prochnost = 0
        if self.prochnost == 0:
            print(f"{self.name} сломался")
        if value is not None:
            return value
        return self.damage

    def info(self):
        super().info()
        print(f"урон {self.damage}")


class Bronya(Predmet):
    def __init__(self, weight, name, prochnost, defense):
        super().__init__(weight, name, prochnost)
        self.defense = defense

    def bronya(self, damage):
        if self.prochnost == 0:
            print(f"{self.name} сломана, защиты нет")
            return damage
        poglosheno = self.defense
        if poglosheno > damage:
            poglosheno = damage
        self.prochnost = self.prochnost - poglosheno
        if self.prochnost < 0:
            self.prochnost = 0
        ostatok = damage - poglosheno
        print(f"брони осталось {self.prochnost}, урон прошёл {ostatok}")
        return ostatok

    def info(self):
        super().info()
        print(f"защита {self.defense}")


class Apteka(Predmet):
    def __init__(self, weight, name, prochnost, heal):
        super().__init__(weight, name, prochnost)
        self.heal = heal

    def use(self, person):
        if self.prochnost == 0:
            print(f"{self.name} сломана, использовать нельзя")
            return
        for item in person.inv:
            if item is not self:
                item.add_prochnost(self.heal)
        self.prochnost = 0
        print(f"аптечка восстановила прочность всех предметов на {self.heal}")

    def info(self):
        super().info()
        print(f"восстанавливает прочность на {self.heal}")


class Person:
    def __init__(self, name):
        self.name = name
        self.inv = []
        self.weapon = None
        self.armor = None

    def add_predmet(self, item):
        if item in self.inv:
            print(f"{item.name} уже в инвентаре")
            return
        self.inv.append(item)
        print(f"{item.name} добавлен в инвентарь")

    def opisanie(self):
        print(f"персонаж {self.name}")
        if not self.inv:
            print("инвентарь пуст")
            return
        for d in self.inv:
            d.info()

    def attack(self, value=None):
        if self.weapon is None:
            print("нет оружия")
            return 0
        uron = self.weapon.shoot(value)
        print(f"{self.name} наносит {uron} урона")
        return uron

    def take_damage(self, damage):
        if self.armor is not None:
            damage = self.armor.bronya(damage)
        print(f"{self.name} получил урон {damage}")


chelovek = Person("рыцарь")
gun = Weapon(5, "меч", 100, 25)
schit = Bronya(10, "броня", 100, 15)
hil = Apteka(1, "аптечка", 100, 50)

chelovek.weapon = gun
chelovek.armor = schit


while True:
    print("\nменю")
    print("1 добавить оружие")
    print("2 добавить броню")
    print("3 добавить хил")
    print("4 посмотреть описание")
    print("5 атаковать")
    print("6 получить урон")
    print("7 использовать аптечку")
    print("0 выход")
    choice = input("введите номер пункта: ").strip()

    if choice == '1':
        chelovek.add_predmet(gun)
    elif choice == '2':
        chelovek.add_predmet(schit)
    elif choice == '3':
        chelovek.add_predmet(hil)
    elif choice == '4':
        chelovek.opisanie()
    elif choice == '5':
        try:
            value = int(input("на сколько ударить: "))
            chelovek.attack(value)
        except ValueError:
            print("введите число")
    elif choice == '6':
        try:
            value = int(input("какой урон получить: "))
            chelovek.take_damage(value)
        except ValueError:
            print("введите число")
    elif choice == '7':
        if hil in chelovek.inv:
            hil.use(chelovek)
        else:
            print("аптечки нет в инвентаре")
    elif choice == '0':
        print("выход")
        break
    else:
        print("нет такого пункта")
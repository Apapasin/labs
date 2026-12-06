

NOMINALS = [1000, 5000, 10000]
cash = {1000: 10, 5000: 10, 10000: 5}
users = {"Матвей": 50000, "Виталий": 30000}


def balance(cash, nominal):
    if nominal in cash:
        return cash[nominal]
    return 0


def replenish(cash, users, name, nominal, count):
    amount = nominal * count
    if users[name] < amount:
        print("Нет: у тебя не хватает денег")
        return False
    users[name] -= amount
    cash[nominal] += count
    return True


def dispense(cash, users, name, nominal, count):
    amount = nominal * count
    if balance(cash, nominal) < count:
        print("Нет: в кассе не хватает купюр")
        return False
    cash[nominal] -= count
    users[name] += amount
    return True


while True:
    name = input("\nКто (Матвей / Виталий, 0 - выход): ")
    if name == "0":
        break
    if name not in users:
        print("Нет такого пользователя")
        continue

    while True:
        print("\nВ кассе:")
        for nominal in NOMINALS:
            print(nominal, "-", balance(cash, nominal), "шт.")

        print("\n" + name + ", твои деньги:", users[name])
        print("1 - забрать из кассы")
        print("2 - закинуть в кассу")
        print("0 - сменить пользователя")
        command = input("Команда: ")

        if command == "0":
            break
        elif command == "1" or command == "2":
            nominal = int(input("Номинал " + str(NOMINALS) + ": "))
            if nominal not in NOMINALS:
                print("Нет такого номинала")
                continue
            count = int(input("Сколько купюр: "))
            if count <= 0:
                print("Нет: купюр должно быть больше 0")
                continue

            if command == "1":
                if dispense(cash, users, name, nominal, count):
                    print("Да. Забрал:", nominal * count)
            else:
                if replenish(cash, users, name, nominal, count):
                    print("Да. Закинул:", nominal * count)
        else:
            print("Нет такой команды")
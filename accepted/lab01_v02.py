# Функция получает сумму сдачи amount
# Возвращает словарь номинал и кол-во денег
# Словарь используется чтоб хранить номинал и кол-во
# 1. Записываю номиналы от большего к меньшему
# 2. Нахожу кол-во монет через //
# 3. Добавляю в словарь если кол-во больше 0
# 4. Уменьшаю остаток суммы через %
# 5. Возвращаю словарь
def make_change(amount):
    if amount<0:
        return ("Нужно положительное")
    nominals = [200, 100, 50, 20, 10]
    change={}

    for nominal in nominals:
        count=amount//nominal

        if count>0:
            change[nominal]=count

        amount=amount%nominal
    return change
print(make_change(380))
print(make_change(-100))
print(make_change(510))
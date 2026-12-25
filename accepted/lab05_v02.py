# ЛР №5. Вариант 02 — Остатки на полках
# Программа хранит записи о товарах на складе.
# Можно добавлять, изменять и удалять записи.
# Также можно смотреть остатки товаров.
# Если остаток меньше K, товар выводится в отчёт.

# Использую список, чтобы хранить все записи.
# Список seen нужен, чтобы не добавлять один номер два раза.

# Способ 1 считает остатки за один проход по записям.
# Способ 2 отдельно ищет каждую сумму.
# Выбрал первый способ, потому что он быстрее.


def solve(commands, K, way=1):
    journal = []
    seen = []
    answers = []

    for cmd in commands:
        name = cmd[0]

        if name == "ADD":
            if cmd[1] in seen:
                answers.append(False)
            else:
                seen.append(cmd[1])
                journal.append([cmd[1], cmd[2], cmd[3][0], cmd[3][1]])
                answers.append(True)

        elif name == "EDIT":
            i = find(journal, cmd[1])
            if i == -1:
                answers.append(False)
            else:
                journal[i] = [cmd[1], cmd[2], cmd[3][0], cmd[3][1]]
                answers.append(True)

        elif name == "DROP":
            i = find(journal, cmd[1])
            if i == -1:
                answers.append(False)
            else:
                del journal[i]
                answers.append(True)

        elif len(cmd) == 3 and cmd[1] >= cmd[2]:
            answers.append(None)

        else:
            records = []
            for item in journal:
                if len(cmd) == 1 or cmd[1] <= item[1] < cmd[2]:
                    records.append((item[2], item[3]))

            if way == 1:
                rep = report1(records, K)
            else:
                rep = report2(records, K)

            if name == "REPORT":
                answers.append(rep)
            elif rep == []:
                answers.append(None)
            else:
                answers.append(rep[0][1])

    return answers


# Ищет запись по её номеру

def find(journal, id_):
    for i in range(len(journal)):
        if journal[i][0] == id_:
            return i
    return -1


# Первый способ подсчёта остатков

def report1(records, K):
    codes = []
    sums = []

    for code, d in records:
        if code in codes:
            sums[codes.index(code)] += d
        else:
            codes.append(code)
            sums.append(d)

    return finish(codes, sums, K)


# Второй способ подсчёта остатков

def report2(records, K):
    codes = []
    sums = []

    for code, d in records:
        if code not in codes:
            total = 0
            for c, x in records:
                if c == code:
                    total += x
            codes.append(code)
            sums.append(total)

    return finish(codes, sums, K)


# Оставляет товары с остатком меньше K и сортирует их

def finish(codes, sums, K):
    pairs = []

    for i in range(len(codes)):
        if sums[i] < K:
            pairs.append((sums[i], codes[i]))

    pairs.sort()
    result = []

    for s, code in pairs:
        result.append((code, s))

    return result


# Проверка программы

def check(name, commands, K, expected):
    got = solve(commands, K)
    got2 = solve(commands, K, 2)

    print(name)
    print("Ожидал:", expected)
    print("Получил:", got)
    print("Совпало" if got == expected else "Не совпало",
          "| Способ 2:", "Тот же ответ" if got == got2 else "РАЗНО")


if __name__ == "__main__":
    check("А (K=2)", [
        ("ADD", 1, 1, ("A", 4)), ("ADD", 2, 2, ("B", 2)),
        ("ADD", 3, 3, ("A", -3)), ("ADD", 4, 1, ("C", 5)),
        ("REPORT",), ("REPORT", 1, 3), ("CHECK",), ("CHECK", 1, 3),
    ], 2, [True, True, True, True, [("A", 1)], [], 1, None])

    check("Б (K=3)", [
        ("ADD", 1, 1, ("X", 5)), ("ADD", 2, 2, ("Y", 1)),
        ("REPORT",), ("EDIT", 1, 4, ("X", 2)), ("REPORT",),
        ("REPORT", 0, 3), ("DROP", 2), ("REPORT",), ("CHECK",),
        ("EDIT", 2, 2, ("Y", 9)), ("DROP", 2),
    ], 3, [True, True, [("Y", 1)], True, [("Y", 1), ("X", 2)],
           [("Y", 1)], True, [("X", 2)], 2, False, False])

    check("В (K=2)", [
        ("ADD", 1, 1, ("A", 1)), ("REPORT",),
        ("ADD", 1, 5, ("B", 9)), ("DROP", 7), ("REPORT",),
        ("ADD", 2, 2, ("B", -4)), ("REPORT",),
    ], 2, [True, [("A", 1)], False, False, [("A", 1)], True,
           [("B", -4), ("A", 1)]])

    check("Г (K=2)", [
        ("ADD", 1, 1, ("A", 1)), ("ADD", 2, 2, ("A", 4)), ("ADD", 3, 3, ("B", 1)),
        ("REPORT",), ("REPORT", 1, 2), ("REPORT", 2, 3),
        ("CHECK",), ("CHECK", 2, 3), ("REPORT", 2, 2), ("CHECK", 3, 1),
    ], 2, [True, True, True, [("B", 1)], [("A", 1)], [], 1, None, None, None])
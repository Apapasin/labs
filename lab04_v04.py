# задача: дан список (номинал, запас) и цель target
# найти сколько способов набрать target если:
# каждого номинала берём не больше его запаса
# всего монет (штук) не больше max_coins (новое условие)
# для target=0 пустой набор считается одним способом
# Алгоритм:
#   1. sets хранит пары (сумма, сколько монет взято) старт: (0, 0)
#   2. идём по номиналам по очереди
#   3. новая сумма=сумма+номинал*count
#      новое число монет=used+count
#   4. оставляем вариант только если сумма <= target
#      и монет <= max_coins (новое условие)
#   5. в конце считаем пары у которых сумма равна target

def solve(coins,target,max_coins):
    sets=[(0,0)]
    for nominal,stock in coins:
        new_sets=[]
        for s,used in sets:
            for count in range(stock+1):
                total=s+nominal*count
                total_coins=used+count
                if total<=target and total_coins<=max_coins:
                    new_sets.append((total,total_coins))
        sets=new_sets
    ways=0
    for s,used in sets:
        if s==target:
            ways+=1
    return ways

#print(solve([(1,3),(2,2),(5,1)],5,16))
#print(solve([(1,3),(2,2),(5,1)],5,2))
#print(solve([(1,3),(2,2),(5,1)],5,0))
print(solve([(1,4),(2,3)],4,2))
print(solve([(2,1)],0,0))
print(solve([(1,3),(3,1)],3,1))
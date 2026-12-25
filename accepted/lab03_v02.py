def solve(coins,target):
    sums=[0]
    for nominal, stock in coins:
        new_sums=[]
        for s in sums:
            for count in range(stock+1):
                total=s+nominal*count
                if total<=target:
                     new_sums.append(total)
        sums=new_sums
    return sums.count(target)
print(solve([(1,3),(2,2),(5,1)],5))
print(solve([(2,1),(4,1)],3))
print(solve([(2,0),(4,1)],2))
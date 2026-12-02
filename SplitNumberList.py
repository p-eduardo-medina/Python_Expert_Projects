def SplitNumberList(division,lst):
    if sum(lst)%division!=0: return False
    ps = [[sum(lst)//division,[]] for _ in range(division)]
    for i in sorted(lst, reverse=True):    
        cntn = False
        for p in ps:
            if i-p[0]==0:
                p[0]-=i
                p[1].append(i)
                ps,cntn = sorted(ps, key=lambda x: x[0]), True
                break
        if cntn: continue
        ps[-1][0]-=i
        ps[-1][1].append(i)
        ps = sorted(ps, key=lambda x: x[0])
    if all(ps[i][0]==ps[0][0] for i in range(len(ps))):return [x for [_,x] in ps]
    return False

print(f'{SplitNumberList(5,[4,1, 4, 4,1, 4, 2])}')
print(f'{SplitNumberList(3,[1, 2, 3, 2, 2, 2, 3])}')
print(f'{SplitNumberList(3,[5, 3, 10, 1, 2])}')
print(f'{SplitNumberList(3,[2, 4, 3, 2, 4, 9, 7, 8, 6, 9])}')
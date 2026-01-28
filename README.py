# Problem-160A---Twins
n = int(input())
lst = [x for x in map(int, input().split())]
lst.sort(reverse=True)
_sum = sum(lst)
_max = max(lst)
cnt = 0
cnt1 = 0
tot = _sum // 2
t = False
if len(lst) == 2:
    if lst[0] > lst[1] or lst[0] < lst[1]:
        cnt1 = 1
    else:
        cnt1 = 2
else:
    for i in lst:
        if cnt <= tot:
            cnt += i
            cnt1 += 1
        else:
            break
print(cnt1)

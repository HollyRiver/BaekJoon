## 모든 부분집합 탐색
## 같은 종류의 의상은 하나만 가능

from sys import stdin
from collections import defaultdict

T = int(stdin.readline())
output_lst = [0 for _ in range(T)]

for t in range(T):
    n = int(stdin.readline())
    cloth_dct = defaultdict(int)

    for _ in range(n):
        v, k = stdin.readline().split()

        cloth_dct[k] = cloth_dct[k]+1

    s = 1

    for cloth_count in cloth_dct.values():
        s = s*(cloth_count+1)

    output_lst[t] = str(s-1)

print("\n".join(output_lst))
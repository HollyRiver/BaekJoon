## 심리적인 거리는 차이의 단순합으로 구성됨
## 가장 가까운 세 명의 심리적 거리를 출력
## set을 만들고, 소속 인원을 표시
## 3명 이상 원소가 있으면 0 출력
## 그렇지 않으면, 브루트 포싱으로 되나? 위 경우가 아니면 N이 커봐야 50 이내니까
## 50C3 = 50 49 48 / 3 2 대충 40만 정도...
## 콤비네이션도 구현해야 하는데?

from sys import stdin
from itertools import combinations

def calc_dist(a, b):
    dist = 0

    for i in range(4):
        if a[i] != b[i]: dist += 1

    return dist

T = int(stdin.readline().rstrip())
dist_lst = []

for _ in range(T):
    N = int(stdin.readline().rstrip())
    lst = stdin.readline().split()
    mbti_dct = {mbti:0 for mbti in set(lst)}

    for mbti in lst:
        mbti_dct[mbti] += 1

    if len([v for v in mbti_dct.values() if v >= 3]):
        dist_lst.append("0")

    else:
        comb_dist_lst = []

        for i, j, k in combinations(lst, 3):
            comb_dist_lst.append(calc_dist(i, j))
            comb_dist_lst[-1] += calc_dist(i, k)
            comb_dist_lst[-1] += calc_dist(j, k)

        dist_lst.append(str(min(comb_dist_lst)))

print("\n".join(dist_lst))
## 수 N개에 대해서 i ~ j까지 합을 구하자
## cumsum을 계산해둔 다음, i, j를 호출해서 차로 구하면 조금 더 나을듯

from sys import stdin

N, M = map(int, stdin.readline().split())

num_lst = list(map(int, stdin.readline().split()))
cumsum_lst = [num_lst[0]]

for n in num_lst[1:]:
    cumsum_lst.append(cumsum_lst[-1] + n)
    
output_lst = ["" for _ in range(M)]

for k in range(M):
    i, j = map(int, stdin.readline().split())

    if i == 1:
        output_lst[k] = str(cumsum_lst[j-1])
    else:
        output_lst[k] = str(cumsum_lst[j-1] - cumsum_lst[i-2])

print("\n".join(output_lst))
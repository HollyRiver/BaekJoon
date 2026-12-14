## 가능한 조합: |, =
## =를 사용하는 횟수 0~i~(n//2)
## =를 사용하는 횟수 n-2*i
## 각 경우의 조합을 산출

from sys import stdin

def fac(k):
    s = 1

    for i in range(2, k+1):
        s = s*i

    return s

n = int(stdin.readline())

output = 0

for n_h in range(n//2+1):
    n_v = n-2*n_h

    output += fac(n_h + n_v) // (fac(n_h) * fac(n_v))

print(output%10007)
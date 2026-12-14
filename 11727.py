## 가능한 조합: |, =, ㅁ
## =를 사용하는 횟수 0~i~(n//2)
## ㅁ를 사용하는 횟수 0~j~((n-2*i)//2)
## |를 사용하는 횟수 n-2*i-2*j
## 각 경우의 조합을 산출
## 시간초과남

from sys import stdin

def fac(k):
    s = 1

    for i in range(2, k+1):
        s = s*i

    return s

n = int(stdin.readline())

output = 0

for n_h in range(n//2+1):
    for n_s in range((n-2*n_h)//2+1):
        n_v = n-2*n_h-2*n_s

        output += fac(n_h + n_s + n_v) // (fac(n_h) * fac(n_s) * fac(n_v))

print(output%10007)
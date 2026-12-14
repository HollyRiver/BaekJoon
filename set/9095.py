## 1을 n~i~0개 사용
## 2를 (n-i)//2~j~0개 사용
## 나머지는 3으로 채움

from sys import stdin

def fac(k):
    n_fac = 1

    for i in range(1, k+1):
        n_fac = n_fac*i

    return n_fac

T = int(stdin.readline())
output_lst = []

for t in range(T):
    n = int(stdin.readline())
    s = 0

    ## 1을 0부터 n개까지 사용
    for i in range(n+1):
        i_fac = fac(i)

        ## 2를 0부터 (n-i)//2개까지 사용
        for j in range((n-i)//2 + 1):
            if (n-i-2*j)%3 == 0:
                k = (n-i-2*j)//3
                s += fac(i+j+k) // (i_fac * fac(j) * fac((n-i-2*j)//3))

    output_lst.append(str(s))

print("\n".join(output_lst))
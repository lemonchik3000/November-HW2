k = int(input())
maxn = 0

for _ in range(k):
    n = int(input())
    if n % 10 == 3 and n > maxn:
        maxn = n

print(maxn)

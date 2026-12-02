count = 0

while True:
    n = int(input())
    if n == 0:
        break
    if 10 <= abs(n) <= 99 and n % 8 == 0:
        count += 1

print(count)

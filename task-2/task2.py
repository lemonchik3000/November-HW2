n = int(input())
count = 0

for _ in range(n):
    x = int(input())
    if x % 6 == 0 and num % 10 == 4:
        count += 1

print(count)

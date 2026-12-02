count = 0

while True:
    n = int(input())
    if n == 0:
        break
    if n % 5 == 0 or num % 9 == 0:
        count += 1

print(count)

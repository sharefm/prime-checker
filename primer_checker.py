import math

def is_prime(n):
    if n < 2:
        return False          # fix the edge-case bug from the original
    sqrt = math.isqrt(n)      # integer square root, more precise than math.sqrt()
    for i in range(2, sqrt + 1):
        if n % i == 0:
            return False      # exit early once a factor is found (original didn't)
    return True
diffs = []
last_prime = 0
for i in range(1000000):
    if is_prime(i):
        diffs.append(i - last_prime)
        last_prime = i
diffs_set = set(diffs)
for k in diffs_set:
    print(k)




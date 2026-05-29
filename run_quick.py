import math
from collections import Counter
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Quick run parameters
N = 100_000

# is_prime from the notebook
def is_prime(n):
    if n < 2:
        return False
    sqrt_n = math.isqrt(n)
    for i in range(2, sqrt_n + 1):
        if n % i == 0:
            return False
    return True

# Compute prime gaps
diffs = []
diffs_dict = {}
last_prime = None
for i in range(N + 1):
    if is_prime(i):
        if last_prime is None:
            last_prime = i
            continue
        gap = i - last_prime
        diffs.append(gap)
        diffs_dict[gap] = diffs_dict.get(gap, 0) + 1
        last_prime = i

# Summarize
freq = Counter(diffs)
gaps = sorted(freq.keys())
counts = [freq[g] for g in gaps]

print(f"Ran up to {N}. Total prime gaps: {len(diffs)}")
print(f"Unique gaps: {len(gaps)}")
print(f"Top 10 gaps: {freq.most_common(10)}")

# Plot and save
plt.figure(figsize=(12,6))
plt.bar(gaps, counts, width=0.8, edgecolor='black')
plt.xlabel('Prime gap')
plt.ylabel('Frequency')
plt.title(f'Histogram of prime gap frequencies up to {N}')
plt.xlim(0, max(gaps) if gaps else 1)
plt.tight_layout()
output_path = 'prime_gaps_quick.png'
plt.savefig(output_path)
print(f"Saved plot to {output_path}")

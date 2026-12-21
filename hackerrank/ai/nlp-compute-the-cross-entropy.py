import math

# Perplexity = 2 ** cross_entropy, so cross_entropy = log2(perplexity).
perplexity = 170
print(f"{math.log2(perplexity):.2f}")

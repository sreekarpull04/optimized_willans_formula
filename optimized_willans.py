import math
from functools import lru_cache

# Prime detector 
@lru_cache(maxsize=None)
def is_prime(n):
    if n < 1:
        return 0
    arg = (math.factorial(n-1) + 1) / n # Wilson's theorem
    cos_val = math.cos(math.pi * arg) 
    y = math.floor(cos_val ** 2) #Willans' Formula 
    return y

# Prime counter
def prime_counter(limit, is_prime_func):
    count = 0
    for i in range(2, limit + 1): 
        if is_prime_func(i):
            count += 1
    return count

# Nth prime detector
def nth_prime(n, is_prime_func):
    total = 0
    if n > 1:
        limit = math.ceil(2 * n * math.log(n))  # Approximation using Prime Number Theorem
    else:
        limit = 10
    for i in range(1, limit):
        pi_i = prime_counter(i, is_prime_func)
        s_i = pi_i + 1
        if s_i == 0:  # error case 
            term = 0
        else:
            term = math.floor( (n / s_i) ** (1 / n) )
        total += term
    return total + 1


# First five prime numbers 
n = 5
arr = []
i = 1
while i <= n:
    arr.append(nth_prime(i, is_prime))
    i += 1

print("First", n, "primes:", arr)

# Function to compute max n before complexity limit (OverflowError)
def max_primes_before_complexity():
    n = 1
    while True:
        try:
            p = nth_prime(n, is_prime)
            n += 1
        except OverflowError:
            return n - 1

max_n = max_primes_before_complexity()
print("Maximum n before complexity limit:", max_n)

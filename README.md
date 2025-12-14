# Willans’ Formula for the nth Prime (Optimized Implementation)

This repository contains an optimized implementation of Willans’ formula for computing the nth prime number, as part of Programming Assignment 1 (PA-1) for the Cryptography course. The assignment explores transforming a prime detector into a "prime computer" using Wilson's theorem, highlighting the gap between theoretical elegance and computational feasibility.

## Overview

Willans’ formula is a closed-form expression that computes p_n (the nth prime) using only elementary operations. It demonstrates how a primality test can be "lifted" to count primes and find the nth one. The core formula remains:

- **Prime Detector**: F(n) = floor( cos²( π * ((n-1)! + 1) / n ) )
- **Prime Counter**: S(i) = 1 + π(i), where π(i) is the number of primes ≤ i
- **nth Prime**: p_n = 1 + ∑_{i=1}^{upper_limit} floor( (n / S(i))^{1/n} )

## Files

- `optimized_willans.py`: Optimized implementation with feasibility improvements.
- `nth_prime_detector.py`: Original basic implementation for comparison.

## Usage

Run the optimized script:

```bash
python optimized_willans.py
```

It computes the first 5 primes and the maximum n before complexity limits.

## Changes from Original Implementation

The original `nth_prime_detector.py` implemented Willans’ formula but was inefficient and error-prone. Key optimizations in `optimized_willans.py`:

### 1. **Summation Limit Approximation**
- **Original**: Fixed limit of 2^n (exponential, impractical).
- **Optimized**: Dynamic limit ≈ 2 * n * ln(n) (polynomial, based on Prime Number Theorem). Reduces loop from O(2^n) to O(n ln n), making it feasible for n up to ~26.

### 2. **Memoization for Efficiency**
- **Original**: No caching; recomputes factorials/cos repeatedly.
- **Optimized**: `@lru_cache` on `is_prime`, storing results to avoid redundant calculations. Speeds up repeated calls significantly.

### 3. **Formula Accuracy Fixes**
- **Original**: Incorrect exponent in nth_prime (used 1/i instead of 1/n); wrong cos handling.
- **Optimized**: Corrected to floor((n / S(i))^{1/n}); proper cos² flooring. Ensures accurate outputs for small n.

### 4. **Error Handling and Testing**
- **Original**: No handling for overflows; basic output.
- **Optimized**: Added `max_primes_before_complexity()` to find practical limits; catches OverflowError. Verified correct primes: [2, 3, 5, 7, 11].

### 5. **Modularity and Comments**
- **Original**: Minimal comments; less structured.
- **Optimized**: Detailed docstrings; clear function separation.

These changes transform the formula from theoretical to semi-practical, computing up to the 26th prime in seconds.

## Time Complexity Analysis

### Willans’ Formula (Optimized)
- **Loop**: O(n ln n) iterations with limit ≈ 2n ln n.
- **Detector**: O(1) per cached call; factorial growth limits n.
- **Overall**: O(n² ln n) due to prime counting. Exponential in original; polynomial now.

### Comparison with Efficient Method (Sieve for Bonus)
- Sieve-based nth prime finder: O(n ln n * ln ln n) ≈ O(n ln² n).
- Willans (optimized): O(n² ln n) – still worse but vastly improved from O(4^n).
- Sieve wins for scalability; Willans shows "detector to computer" concept.

## Implementation Details

- **Language**: Python 3.
- **Libraries**: `math` for computations; `functools.lru_cache` for memoization.
- **Limitations**: Overflow at n=27 due to factorial size; use sieve for larger n.
- **Functions**:
  - `is_prime(n)`: Cached primality test.
  - `prime_counter(limit)`: Counts primes up to limit.
  - `nth_prime(n)`: Computes p_n.
  - `max_primes_before_complexity()`: Finds max feasible n.

## References

- Willans, C. P. (1964). "On formulae for the nth prime number." The Mathematical Gazette.
- PA-1 Assignment Notes on Willans’ Formula.

## GitHub Repository

[Link to repository] (Hosted for submission; includes both implementations for comparison).

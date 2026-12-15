"""Sum of all positive divisors sigma(X) for up to 128 integers X < 2^62.

Method: trial division by the primes below 1000, a deterministic
Miller-Rabin test for 64-bit integers, and Pollard's rho in Brent's
form (retrying with the next constant when a cycle closes without a
factor) for whatever is left. Perfect squares and cubes are split
directly. All arithmetic is exact integer arithmetic, so sigma values
past 2^64 stay correct.

Grading mode reads /input/<id>.in and writes /output/<id>.out; with no
input file present it reads stdin and writes stdout for local testing.
"""
import os
import sys
from math import gcd, isqrt

PRIMES = [p for p in range(2, 1000)
          if all(p % q for q in range(2, isqrt(p) + 1))]
# Deterministic Miller-Rabin bases for every integer below 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in BASES:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """One nontrivial factor of composite n (Brent's cycle search)."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y, r, g = 2, 1, 1
        while g == 1:
            x, q, k = y, 1, 0
            for _ in range(r):
                y = (y * y + c) % n
            while k < r and g == 1:
                ys = y
                for _ in range(128 if r - k > 128 else r - k):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:  # backtrack through the last block one step at a time
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g < n:
            return g
        c += 1  # this constant closed without a factor; try the next


def factor(n, out):
    stack = [n]
    while stack:
        n = stack.pop()
        if n == 1:
            continue
        if is_prime(n):
            out[n] = out.get(n, 0) + 1
            continue
        r = isqrt(n)
        if r * r == n:
            stack += (r, r)
            continue
        r = round(n ** (1 / 3))
        while (r + 1) ** 3 <= n:
            r += 1
        while r ** 3 > n:
            r -= 1
        if r ** 3 == n:
            stack += (r, r, r)
            continue
        d = rho(n)
        stack += (d, n // d)


def sigma(x, cache={}):
    if x in cache:
        return cache[x]
    n, result = x, 1
    for p in PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            term, power = 1, 1
            while n % p == 0:
                n //= p
                power *= p
                term += power
            result *= term
    if n > 1:
        factors = {}
        factor(n, factors)
        for p, e in factors.items():
            result *= (p ** (e + 1) - 1) // (p - 1)
    cache[x] = result
    return result


def solve(data):
    numbers = list(map(int, data.split()))
    return "\n".join(str(sigma(x)) for x in numbers[1:numbers[0] + 1]) + "\n"


def main():
    try:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    except OSError:
        names = []
    if not names:
        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return
    os.makedirs("/output", exist_ok=True)
    for name in names:
        with open("/input/" + name, "rb") as f:
            answer = solve(f.read())
        with open("/output/" + name[:-3] + ".out", "w") as f:
            f.write(answer)


if __name__ == "__main__":
    main()

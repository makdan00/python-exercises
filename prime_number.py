N = int(input("Enter a number: "))

is_prime = True

if N < 2:
    is_prime = False
else:
    i = 2
    while i * i <= N:
        if N % i == 0:
            is_prime = False
            break
        i += 1

if is_prime:
    print(f"{N} is prime.")
else:
    print(f"{N} is not prime.")

primes = []
total = 0
num = 2

while num <= N:
    prime = True
    i = 2

    while i * i <= num:
        if num % i == 0:
            prime = False
            break
        i += 1

    if prime:
        primes.append(num)
        total += num

    num += 1

print(f"Primes up to {N}: {primes}")
print(f"Sum of primes: {total}")
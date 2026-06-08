import random
from math import gcd, isqrt

# ---------- PRIME CHECK ----------
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return True


# ---------- TAKE PRIME INPUT ----------
def input_prime(name):
    while True:
        num = int(input(f"Enter prime {name}: "))
        if is_prime(num):
            return num
        else:
            print("❌ Not a prime number! Try again.")


# ---------- CALCULATE e ----------
def calculate_e(phi):
    e = 65537
    if gcd(e, phi) == 1:
        return e

    e = 3
    while gcd(e, phi) != 1:
        e += 2
    return e


# ---------- MAIN RSA ----------
# Take user input
p = input_prime("p")
q = input_prime("q")

# Ensure p ≠ q
while p == q:
    print("❌ p and q cannot be same!")
    q = input_prime("q")

# Compute values
n = p * q
phi = (p - 1) * (q - 1)

e = calculate_e(phi)
d = pow(e, -1, phi)

print("\n--- RSA KEY INFO ---")
print("p =", p)
print("q =", q)
print("n =", n)
print("phi =", phi)
print("Public key:", (e, n))
print("Private key:", (d, n))


# ---------- ENCRYPT ----------
def encrypt(msg, key):
    e, n = key
    return [pow(ord(c), e, n) for c in msg]


# ---------- DECRYPT ----------
def decrypt(cipher, key):
    d, n = key
    return ''.join(chr(pow(c, d, n)) for c in cipher)


# ---------- TEST ----------
message = input("\nEnter message: ")

encrypted = encrypt(message, (e, n))
decrypted = decrypt(encrypted, (d, n))

print("\n--- RESULT ---")
print("Original:", message)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)
print("Success:", message == decrypted)     
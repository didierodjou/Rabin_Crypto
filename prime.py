import random


""" Проверка простоты числа n с помощью теста Миллера-Рабина """
def isPrime(n, k=5):
    # Проверяем, что число больше 1 и не равно 4, так как 2 и 3 - простые числа
    if n <= 1 or n == 4:
        return False
    # Проверяем, что число меньше или равно 3, так как 2 и 3 - простые числа
    if n <= 3:
        return True

    # Находим s и t, удовлетворяющие уравнению: n - 1 = (2^s) * t
    s = 0
    t = n - 1
    while t % 2 == 0:
        s += 1
        t //= 2
    # Выполняем k проверок на простоту
    for _ in range(k):
        # Выбираем случайное число a в диапазоне от 2 до n - 1
        a = random.randint(2, n - 1)

        # Вычисляем x^t по модулю n
        x = pow(a, t, n)

        # Если x равно 1 или n - 1, то число может быть простым, продолжаем проверку
        if x == 1 or x == n - 1:
            continue
        # Выполняем s - 1 проверок на простоту
        for _ in range(s - 1):
            # Вычисляем x^2 по модулю n
            x = pow(x, 2, n)
            # Если x равно n - 1, то число может быть простым, продолжаем проверку
            if x == n - 1:
                break
        else:
            # Если не обнаружено, что число простое, возвращаем False
            return False

    # Если все проверки пройдены успешно, возвращаем True
    return True


# generate a 128-bit prime number
def generate_a_prime_number(num_of_bits):
    # keep creating a random 16-byte (128-bit) number until there is a prime number
    while 1:

        num = random.getrandbits(num_of_bits)
        if isPrime(num):
            return num
        else:
            continue


# Find SQROOT in Zp where p = 3 mod 4
def sqrt_p_3_mod_4(a, p):
    r = pow(a, (p + 1) // 4, p)
    return r


# Find SQROOT in Zp where p = 5 mod 8
def sqrt_p_5_mod_8(a, p):
    d = pow(a, (p - 1) // 4, p)
    r = 0
    if d == 1:
        r = pow(a, (p + 3) // 8, p)
    elif d == p - 1:
        r = 2 * a * pow(4 * a, (p - 5) // 8, p) % p

    return r


# Legendre symbol
def Legendre(a, p):
    return pow(a, (p - 1) / 2, p)


#
def egcd(a, b):
    if a == 0:
        return b, 0, 1
    else:
        gcd, y, x = egcd(b % a, a)
        return gcd, x - (b // a) * y, y


# Additional functions
def none_in_x_is_n(x, n):
    for i in x:
        if i == n:
            return False
    return True

def int_to_base32(number):
    digits = "0123456789abcdefghijklmnopqrstuv"
    if number == 0:
        return '0'
    base32 = ''
    while number:
        number, i = divmod(number, 32)
        base32 = digits[i] + base32
    return base32


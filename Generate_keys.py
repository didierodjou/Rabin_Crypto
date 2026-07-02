import random
import prime


class KeysRabin:
    def __init__(self, n_bits):
        self.n_bits = n_bits

    def generate_prime(self, bits):
        """ Генерация случайного простого числа из bits бит, удовлетворяющего p ≡ 3 mod 4 """
        while True:
            p = random.getrandbits(bits)
            # Убедимся, что p имеет необходимый остаток при делении на 4
            if p % 4 != 3:
                continue
            # Проверим, что p - простое число
            if prime.isPrime(p):
                return p

    def generate_keypair(self, bits):
        """ Генерация пары ключей (открытый ключ n, закрытые ключи p, q) для RSA """
        p = self.generate_prime(bits)

        q = self.generate_prime(bits)
        while p == q:
            q = self.generate_prime(bits)

        n = p * q

        #b = random.randint(1, n-1)

        return n, p, q

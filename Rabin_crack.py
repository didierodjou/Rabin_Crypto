import random
import string
import sys

from sympy import gcd

from RABINA import Rabin_CST, Write_data, f_txt, Read_data, split_text, str_to_int

from itertools import permutations


class Rabin_chosen_plaintext_attack:

    def __init__(self):
        self.N = self.get_public_key()
        self.RBN_ = Rabin_CST()
        self.symbols = self.Get_a_possible_symbol()
        self.symbols_ = self.find_permutations(self.symbols)

    def Get_a_possible_symbol(self):
        punctuation = ''.join(string.punctuation)
        numbers = '0123456789'
        alphabet = 'abcdefghijklmnopqrstuvwxyz' + 'abcdefghijklmnopqrstuvwxyz'.upper() + 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя' \
                   + 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'.upper() + numbers + punctuation + ' ' + '\n'
        return alphabet

    def find_permutations(self, input_string):
        perms = [''.join(p) for p in permutations(input_string)]
        return perms

    def get_public_key(self):
        key_ = Read_data('keys.txt').split('\n')
        public_key_ = int(key_[0])
        return public_key_

    def Get_encrypted_text(self, file_path):
        ciphertext_ = str_to_int(Read_data(f"{file_path}").split(' '))
        return ciphertext_

    def chosen_plaintext_attack(self, file_path):
        ciphertext = self.Get_encrypted_text(file_path)
        right_symbol = []
        # Проверка, соответствует ли зашифрованный текст данному открытому тексту
        for i in range(len(ciphertext)):
            for j in range(len(self.symbols)):
                if self.RBN_.encryption(int.from_bytes(self.symbols[j].encode('utf-8'), byteorder='big'), self.N) == \
                        ciphertext[i]:
                    right_symbol.append(self.symbols[j])
                else:
                    print('Не совпал')
        #print(self.RBN_.encryption(int.from_bytes(self.symbols[0].encode('utf-8'), byteorder='big'), self.N))
        return ''.join(right_symbol)


# RBNC = Rabin_chosen_plaintext_attack()
# print(RBNC.chosen_plaintext_attack('ciphertext.txt'))
def decryption(a, p, q):
    n = p * q
    r, s = 0, 0
    # find sqrt
    # for p
    if p % 4 == 3:
        r = sqrt_p_3_mod_4(a, p)
    elif p % 8 == 5:
        r = sqrt_p_5_mod_8(a, p)
        # for q
    if q % 4 == 3:
        s = sqrt_p_3_mod_4(a, q)
    elif q % 8 == 5:
        s = sqrt_p_5_mod_8(a, q)

    gcd, c, d = egcd(p, q)
    x = (r * d * q + s * c * p) % n
    y = (r * d * q - s * c * p) % n
    lst = [x, n - x, y, n - y]

        # plaintext = self.choose(lst)
        #
        # string = bin(plaintext)
        # string = string[:-16]
        # plaintext = int(string, 2)

    return lst

    # decide which answer to choose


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

def egcd(a, b):
    if a == 0:
        return b, 0, 1
    else:
        sys.setrecursionlimit(10000)
        gcd, y, x = egcd(b % a, a)
        return gcd, x - (b // a) * y, y
def chosen_ciphertext_attack():
    global factor1, factor2
    key_ = Read_data('keys.txt').split('\n')
    private_p_ = int(key_[1])
    private_q_ = int(key_[2])
    public_key_ = int(key_[0])
    print('Открытый ключ:', public_key_)
    print('='*100)


    # Step 1: Pick a random value r
    r = random.randint(1, public_key_ - 1)
    print('открытый текст злоумышленника: ', r)
    print('=' * 100)

    # Step 2: Compute s = r^2 mod n
    s = (r**2) % public_key_
    print('Шифртекст злоумышленника, который он отправил: ', s)
    print('=' * 100)

    # Step 3: Submit s to the Rabin decryptor
    t = decryption(s, private_p_, private_q_)[random.randint(0,3)]

    print('Дешифрактор вернул: ', t)
    print('=' * 100)

        # Step 4: Compute gcd(r + t, n) and gcd(r - t, n)
    if t == r or t == public_key_ - r:
        print("нетривиальный фактор не найден: t = r or t = n - r")
    else:
        factor1 = gcd(r + t, public_key_)
        factor2 = gcd(r - t, public_key_)

        print(f"нетривиальный фактор найден: {factor1} и {factor2}")

chosen_ciphertext_attack()

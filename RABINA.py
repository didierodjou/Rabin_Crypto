import sys


def Read_data(filePaths):
    with open(filePaths, 'r', encoding='UTF-8') as file:
        data = file.read()
        return data


def Write_data(filePath, data):
    with open(filePath, 'w', encoding='UTF-8') as file:
        file.write(data)


def f_txt(txt, sig):
    text = ''
    for i in range(len(txt)):
        text += sig + str(txt[i])
    return text[1:]


def str_to_int(array):
    for i in range(len(array)):
        array[i] = int(array[i])
    return array


def split_text(text, n):
    return [text[i:i + n] for i in range(0, len(text), n)]

class Rabin_CST:
    def encryption(self, plaintext, n):
        # c = m^2 mod n
        plaintext = self.padding(plaintext)
        return plaintext ** 2 % n

    def padding(self, plaintext):
        binary_str = bin(plaintext)  # convert to a bit string
        # pad the last 16 bits to the end
        output = binary_str + binary_str[-16:]
        return int(output.replace('0b', ''), 2)  # convert back to integer

    def decryption(self, a, p, q):
        n = p * q
        r, s = 0, 0
        # find sqrt
        # for p
        if p % 4 == 3:
            r = self.sqrt_p_3_mod_4(a, p)
        elif p % 8 == 5:
            r = self.sqrt_p_5_mod_8(a, p)
        # for q
        if q % 4 == 3:
            s = self.sqrt_p_3_mod_4(a, q)
        elif q % 8 == 5:
            s = self.sqrt_p_5_mod_8(a, q)

        gcd, c, d = self.egcd(p, q)
        x = (r * d * q + s * c * p) % n
        y = (r * d * q - s * c * p) % n
        lst = [x, n - x, y, n - y]

        plaintext = self.choose(lst)

        string = bin(plaintext)
        string = string[:-16]
        plaintext = int(string, 2)

        return plaintext

    # decide which answer to choose
    def choose(self, lst):
        for i in lst:
            binary = bin(i)

            append = binary[-16:]  # take the last 16 bits
            binary = binary[:-16]  # remove the last 16 bits

            if append == binary[-16:]:
                return i
        return

    # Find SQROOT in Zp where p = 3 mod 4

    def sqrt_p_3_mod_4(self, a, p):
        r = pow(a, (p + 1) // 4, p)
        return r

    # Find SQROOT in Zp where p = 5 mod 8
    def sqrt_p_5_mod_8(self, a, p):
        d = pow(a, (p - 1) // 4, p)
        r = 0
        if d == 1:
            r = pow(a, (p + 3) // 8, p)
        elif d == p - 1:
            r = 2 * a * pow(4 * a, (p - 5) // 8, p) % p

        return r

    def egcd(self, a, b):
        if a == 0:
            return b, 0, 1
        else:
            sys.setrecursionlimit(10000)
            gcd, y, x = self.egcd(b % a, a)
            return gcd, x - (b // a) * y, y

    def getPlaintext(self, hex_string):
        byte_data = []

        for hex_string_ in hex_string:
            try:
                byte_data.append(bytes.fromhex(hex_string_).decode())
            except ValueError:
                pass

        return byte_data

#https://github.com/aman-17/rabin-cryptosystem/blob/main/dec.py
#https://www.youtube.com/watch?v=7VLvq4ip5t0&ab_channel=ZProger%5BIT%5D
#https://github.com/soumilshah1995/python-youtube-tutorials/blob/master/FileDialog%20PyQT5.py



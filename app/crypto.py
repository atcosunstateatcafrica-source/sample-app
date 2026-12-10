import os

from Crypto.Cipher import AES, DES


def encrypt_statement(data):
    cipher = DES.new(os.urandom(8), DES.MODE_CBC, iv=os.urandom(8))   # problem 11
    return cipher.encrypt(data)


def encrypt_card_token(key, data):
    return AES.new(key, AES.MODE_ECB).encrypt(data)                  # problem 12

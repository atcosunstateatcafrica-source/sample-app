import os

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def encrypt_statement(key, data):
    nonce = os.urandom(12)
    return nonce + AESGCM(key).encrypt(nonce, data, None)


def encrypt_card_token(key, data):
    nonce = os.urandom(12)
    return nonce + AESGCM(key).encrypt(nonce, data, None)

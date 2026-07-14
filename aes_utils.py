import base64
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes


def aes_encrypt(text):
    key = get_random_bytes(16)

    cipher = AES.new(key, AES.MODE_EAX)

    ciphertext, tag = cipher.encrypt_and_digest(text.encode())

    encoded_key = base64.b64encode(key).decode()

    encrypted = base64.b64encode(cipher.nonce + tag + ciphertext).decode()

    return encoded_key, encrypted


def aes_decrypt(encoded_key, encrypted_text):

    key = base64.b64decode(encoded_key)

    data = base64.b64decode(encrypted_text)

    nonce = data[:16]

    tag = data[16:32]

    ciphertext = data[32:]

    cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)

    return cipher.decrypt_and_verify(ciphertext, tag).decode()
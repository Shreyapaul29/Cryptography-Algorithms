import base64
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP


def generate_keys():
    key = RSA.generate(2048)

    private_key = key.export_key()
    public_key = key.publickey().export_key()

    with open("private.pem", "wb") as private_file:
        private_file.write(private_key)

    with open("public.pem", "wb") as public_file:
        public_file.write(public_key)

    print("\n✅ RSA Keys Generated Successfully!")
    print("Public Key saved as public.pem")
    print("Private Key saved as private.pem")


def rsa_encrypt(text):
    with open("public.pem", "rb") as public_file:
        public_key = RSA.import_key(public_file.read())

    cipher = PKCS1_OAEP.new(public_key)

    encrypted = cipher.encrypt(text.encode())

    encrypted_text = base64.b64encode(encrypted).decode()

    return encrypted_text


def rsa_decrypt(encrypted_text):
    with open("private.pem", "rb") as private_file:
        private_key = RSA.import_key(private_file.read())

    cipher = PKCS1_OAEP.new(private_key)

    decrypted = cipher.decrypt(base64.b64decode(encrypted_text))

    return decrypted.decode()
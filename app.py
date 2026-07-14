from hash_utils import generate_hash
from aes_utils import aes_encrypt, aes_decrypt
from rsa_utils import generate_keys, rsa_encrypt, rsa_decrypt


def menu():
    while True:
        print("\n" + "=" * 50)
        print("🔐 CRYPTOGRAPHY TOOLKIT")
        print("=" * 50)
        print("1. SHA-256 Hash")
        print("2. AES Encrypt")
        print("3. AES Decrypt")
        print("4. Generate RSA Keys")
        print("5. RSA Encrypt")
        print("6. RSA Decrypt")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            text = input("Enter text: ")
            print("\nSHA-256 Hash:")
            print(generate_hash(text))

        elif choice == "2":
            text = input("Enter text: ")
            key, encrypted = aes_encrypt(text)

            print("\nAES Key:")
            print(key)

            print("\nEncrypted Text:")
            print(encrypted)

        elif choice == "3":
            key = input("Enter AES Key: ")
            encrypted = input("Enter Encrypted Text: ")

            try:
                print("\nDecrypted Text:")
                print(aes_decrypt(key, encrypted))
            except Exception:
                print("\n❌ Invalid Key or Encrypted Text")

        elif choice == "4":
            generate_keys()

        elif choice == "5":
            text = input("Enter text: ")

            try:
                encrypted = rsa_encrypt(text)

                print("\nEncrypted Text:")
                print(encrypted)

            except FileNotFoundError:
                print("\n❌ Please generate RSA keys first.")

        elif choice == "6":
            encrypted = input("Enter encrypted text: ")

            try:
                print("\nDecrypted Text:")
                print(rsa_decrypt(encrypted))

            except FileNotFoundError:
                print("\n❌ Please generate RSA keys first.")

            except Exception:
                print("\n❌ Invalid encrypted text.")

        elif choice == "7":
            print("\nThank you for using Cryptography Toolkit!")
            break

        else:
            print("\nInvalid Choice!")


menu()
# STRING ENCRYPTION / DECRYPTION PROJECT

# Caesar Cipher Encryption
def caesar_encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')

            new_char = chr(
                (ord(char) - base + shift) % 26 + base
            )

            result += new_char
        else:
            result += char

    return result


# Caesar Cipher Decryption
def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


# Vigenere Cipher Encryption
def vigenere_encrypt(text, key):
    result = ""
    key = key.upper()
    key_index = 0

    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')

            base = ord('A') if char.isupper() else ord('a')

            new_char = chr(
                (ord(char) - base + shift) % 26 + base
            )

            result += new_char
            key_index += 1
        else:
            result += char

    return result


# Vigenere Cipher Decryption
def vigenere_decrypt(text, key):
    result = ""
    key = key.upper()
    key_index = 0

    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')

            base = ord('A') if char.isupper() else ord('a')

            new_char = chr(
                (ord(char) - base - shift) % 26 + base
            )

            result += new_char
            key_index += 1
        else:
            result += char

    return result


# Main Program
while True:
    print("\n===== STRING ENCRYPTION / DECRYPTION =====")
    print("1. Caesar Encryption")
    print("2. Caesar Decryption")
    print("3. Vigenere Encryption")
    print("4. Vigenere Decryption")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "5":
        print("Program closed.")
        break

    if choice in ["1", "2", "3", "4"]:
        message = input("Enter your message: ")

        if choice in ["1", "2"]:
            try:
                shift = int(input("Enter shift key: "))

                if choice == "1":
                    print("Encrypted:", caesar_encrypt(message, shift))
                else:
                    print("Decrypted:", caesar_decrypt(message, shift))

            except ValueError:
                print("Please enter a valid number.")

        else:
            key = input("Enter keyword: ")

            if not key or not key.isascii() or not key.isalpha():
                print("Key must contain English letters only.")
                continue

            if choice == "3":
                print("Encrypted:", vigenere_encrypt(message, key))
            else:
                print("Decrypted:", vigenere_decrypt(message, key))

    else:
        print("Invalid option. Try again.")

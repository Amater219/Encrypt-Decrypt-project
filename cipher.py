"""Educational Caesar and Vigenere cipher implementations."""

def normalize_shift(shift):
    """Normalize a shift to the range 0..25."""
    return shift % 26

def is_english_letter(char):
    """Check whether char is one ASCII English letter."""
    return len(char) == 1 and ("A" <= char <= "Z" or "a" <= char <= "z")

def get_alphabet_base(char):
    """Return the ASCII base for preserving letter case."""
    return ord("A") if char.isupper() else ord("a")

def shift_character(char, shift):
    """Shift one English letter and preserve other characters."""
    if not is_english_letter(char):
        return char
    base = get_alphabet_base(char)
    return chr((ord(char) - base + normalize_shift(shift)) % 26 + base)

def caesar_encrypt(text, shift):
    """Encrypt text with a numeric Caesar shift."""
    return "".join(shift_character(char, shift) for char in text)

def caesar_decrypt(text, shift):
    """Decrypt text with a numeric Caesar shift."""
    return caesar_encrypt(text, -shift)

def validate_vigenere_key(key):
    """Require a non-empty key containing English letters only."""
    if not key or not key.isascii() or not key.isalpha():
        raise ValueError("Vigenere key must contain English letters only.")
    return key.upper()

def get_vigenere_shift(key_char):
    """Convert a keyword letter to a shift from 0 to 25."""
    return ord(key_char.upper()) - ord("A")

def vigenere_transform(text, key, decrypt=False):
    """Apply Vigenere encryption or decryption."""
    normalized_key = validate_vigenere_key(key)
    result = []
    key_index = 0
    for char in text:
        if is_english_letter(char):
            shift = get_vigenere_shift(normalized_key[key_index % len(normalized_key)])
            if decrypt:
                shift = -shift
            result.append(shift_character(char, shift))
            key_index += 1
        else:
            result.append(char)
    return "".join(result)

def vigenere_encrypt(text, key):
    """Encrypt text with Vigenere."""
    return vigenere_transform(text, key, decrypt=False)

def vigenere_decrypt(text, key):
    """Decrypt text with Vigenere."""
    return vigenere_transform(text, key, decrypt=True)

def process_message(algorithm, operation, message, key):
    """Validate a request and run the selected cipher."""
    algorithm, operation = algorithm.lower(), operation.lower()
    if algorithm == "caesar":
        try:
            numeric_key = int(key)
        except (TypeError, ValueError):
            raise ValueError("Caesar key must be an integer.")
        if operation == "encrypt":
            return caesar_encrypt(message, numeric_key)
        if operation == "decrypt":
            return caesar_decrypt(message, numeric_key)
    elif algorithm == "vigenere":
        if operation == "encrypt":
            return vigenere_encrypt(message, str(key))
        if operation == "decrypt":
            return vigenere_decrypt(message, str(key))
    else:
        raise ValueError("Unknown algorithm. Choose caesar or vigenere.")
    raise ValueError("Unknown operation. Choose encrypt or decrypt.")

from src.io.file_manager import FileManager
from src.io.key_manager import KeyManager

class ValidationError(Exception):
    pass

def run_vigenere(operation_type, message_file, key_file, table_file, output_file):
    """
    Run Vigenère cipher encryption or decryption.
    """

    # Read input files using your IO system
    message = FileManager.read_file(message_file).strip()
    key = KeyManager.load_key(key_file).strip()
    alphabet_table = load_table(table_file)

    # Validate visible ASCII
    if not all_visible_ascii([message, key] + alphabet_table):
        raise ValidationError("Files contain non-visible ASCII characters.")

    # Validate alphabetic key
    if not key.isalpha():
        raise ValidationError("Vigenère key must contain only letters A-Z.")

    # Normalize key
    normalized_key = repeat_key(key, len(message))

    # Apply cipher
    if operation_type == "encrypt":
        result = vigenere_encrypt(message, normalized_key, alphabet_table)
    elif operation_type == "decrypt":
        result = vigenere_decrypt(message, normalized_key, alphabet_table)
    else:
        raise ValueError("Invalid operation_type: must be 'encrypt' or 'decrypt'")

    # Save result using your IO system
    FileManager.write_file(output_file, result)

    return result



#Load Vigenère table
def load_table(path):
    """Reads Vigenère table using FileManager."""
    content = FileManager.read_file(path)
    lines = content.splitlines()
    table = [line.strip() for line in lines if line.strip()]
    return table


#ASCII validation
def all_visible_ascii(contents_list):
    for item in contents_list:
        if isinstance(item, str):
            if any(ord(c) < 32 or ord(c) > 126 for c in item):
                return False
        elif isinstance(item, list):
            if any(ord(c) < 32 or ord(c) > 126 for c in item):
                return False
        else:
            return False
    return True



#Key repetition
def repeat_key(key, length):
    return (key * (length // len(key) + 1))[:length]



#Cipher functions
def alphabet_index(char):
    char = char.upper()
    return ord(char) - ord("A") if "A" <= char <= "Z" else None


def vigenere_encrypt(message, key, table):
    cipher_text = ""
    for m, k in zip(message, key):
        row = alphabet_index(k)
        col = alphabet_index(m)

        if row is None or col is None:
            cipher_text += m
        else:
            cipher_text += table[row][col]

    return cipher_text


def vigenere_decrypt(cipher_text, key, table):
    plain_text = ""

    for c, k in zip(cipher_text, key):
        row = alphabet_index(k)

        if row is None or alphabet_index(c) is None:
            plain_text += c
        else:
            col = table[row].index(c)
            plain_text += table[0][col]

    return plain_text


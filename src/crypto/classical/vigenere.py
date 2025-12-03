"""
Vigenère Cipher Module
----------------------

This module provides functions to perform Vigenère cipher encryption and decryption
using an external table file and a key. It includes validation for ASCII characters,
key normalization, and safe file I/O through the FileManager and KeyManager.

Classes
-------
ValidationError
    Custom exception for input validation errors.

Functions
---------
run_vigenere(operation_type, message_file, key_file, table_file, output_file)
    Main function to execute Vigenère encryption or decryption.

load_table(path)
    Loads the Vigenère table from a file.

all_visible_ascii(contents_list)
    Checks that all strings or lists contain only visible ASCII characters.

repeat_key(key, length)
    Normalizes a key to match the length of the message.

vigenere_encrypt(message, key, table)
    Encrypt a message using Vigenère cipher.

vigenere_decrypt(cipher_text, key, table)
    Decrypt a cipher text using Vigenère cipher.
"""

from src.io.file_manager import FileManager
from src.io.key_manager import KeyManager


class ValidationError(Exception):
    """Exception raised when input files or keys fail validation."""
    pass


def run_vigenere(operation_type, message_file, key_file, table_file, output_file):
    """
    Perform Vigenère cipher encryption or decryption.

    Parameters
    ----------
    operation_type : str
        Either "encrypt" or "decrypt".
    message_file : str
        Path to the message input file (plaintext or ciphertext).
    key_file : str
        Path to the key file (must contain only alphabetic characters).
    table_file : str
        Path to the Vigenère table file (matrix of characters).
    output_file : str
        Path where the output will be saved.

    Returns
    -------
    str
        The resulting cipher text or plaintext.

    Raises
    ------
    ValidationError
        If input files contain invalid characters or the key is non-alphabetic.
    ValueError
        If operation_type is not "encrypt" or "decrypt".
    """
    # Read input files
    message = FileManager.read_file(message_file).strip()
    key = KeyManager.load_key(key_file).strip()
    alphabet_table = load_table(table_file)

    # Validate visible ASCII for all inputs
    if not all_visible_ascii([message, key] + alphabet_table):
        raise ValidationError("Files contain non-visible ASCII characters.")

    # Key must be alphabetic
    if not key.isalpha():
        raise ValidationError("Vigenère key must contain only letters A-Z.")

    # Normalize key to match message length
    normalized_key = repeat_key(key, len(message))

    # Execute cipher
    if operation_type == "encrypt":
        result = vigenere_encrypt(message, normalized_key, alphabet_table)
    elif operation_type == "decrypt":
        result = vigenere_decrypt(message, normalized_key, alphabet_table)
    else:
        raise ValueError("Invalid operation_type: must be 'encrypt' or 'decrypt'")

    # Save output
    FileManager.write_file(output_file, result)
    return result


def load_table(path):
    """
    Load the Vigenère table from a file.

    Parameters
    ----------
    path : str
        Path to the table file.

    Returns
    -------
    list[str]
        List of rows representing the Vigenère table.

    Raises
    ------
    IOError
        If the file cannot be read.
    """
    content = FileManager.read_file(path)
    lines = content.splitlines()
    table = [line.strip() for line in lines if line.strip()]
    return table


def all_visible_ascii(contents_list):
    """
    Check that all strings or lists contain only visible ASCII characters.

    Parameters
    ----------
    contents_list : list[str] or list[list[str]]
        List of strings or lists to validate.

    Returns
    -------
    bool
        True if all items contain only visible ASCII characters (32-126), False otherwise.
    """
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


def repeat_key(key, length):
    """
    Normalize a key to match the length of the message by repeating it.

    Parameters
    ----------
    key : str
        Original key (alphabetic).
    length : int
        Desired key length (message length).

    Returns
    -------
    str
        Repeated key of specified length.
    """
    return (key * (length // len(key) + 1))[:length]


def alphabet_index(char):
    """
    Get 0-based index of an uppercase letter A-Z.

    Parameters
    ----------
    char : str
        Single character.

    Returns
    -------
    int or None
        Index (0-25) if character is A-Z, otherwise None.
    """
    char = char.upper()
    return ord(char) - ord("A") if "A" <= char <= "Z" else None


def vigenere_encrypt(message, key, table):
    """
    Encrypt a message using the Vigenère cipher.

    Parameters
    ----------
    message : str
        Plaintext message.
    key : str
        Normalized key (same length as message).
    table : list[str]
        Vigenère table rows.

    Returns
    -------
    str
        Cipher text.
    """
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
    """
    Decrypt a message using the Vigenère cipher.

    Parameters
    ----------
    cipher_text : str
        Cipher text message.
    key : str
        Normalized key (same length as message).
    table : list[str]
        Vigenère table rows.

    Returns
    -------
    str
        Decrypted plaintext.
    """
    plain_text = ""
    for c, k in zip(cipher_text, key):
        row = alphabet_index(k)

        if row is None or alphabet_index(c) is None:
            plain_text += c
        else:
            col = table[row].index(c)
            plain_text += table[0][col]

    return plain_text


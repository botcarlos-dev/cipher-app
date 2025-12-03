"""
AES Cipher Module
----------------

This module provides functions to perform AES (Advanced Encryption Standard)
encryption and decryption in CBC mode with PKCS7 padding. Input and output
files are handled via FileManager, and keys are loaded from binary files
via KeyManager. Supports 128, 192, and 256-bit key sizes.

Functions
---------
run_aes(operation_type, message_file, key_file, output_file, key_bits=None)
    Encrypts or decrypts binary data using AES-CBC.
"""

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

from src.io.file_manager import FileManager
from src.io.key_manager import KeyManager


def run_aes(operation_type, message_file, key_file, output_file, key_bits=None):
    """
    Perform AES encryption or decryption on a binary file using CBC mode.

    Parameters
    ----------
    operation_type : str
        Either "encrypt" or "decrypt".
    message_file : str
        Path to input file (plaintext for encryption, ciphertext for decryption).
    key_file : str
        Path to binary key file.
    output_file : str
        Path to save the output file.
    key_bits : int, optional
        Expected key size in bits (128, 192, 256). If provided, validates key length.

    Returns
    -------
    str
        Confirmation message indicating the operation completed and output path.

    Raises
    ------
    ValueError
        If the key length does not match the expected AES key size or if
        operation_type is invalid.
    IOError
        If reading or writing files fails.
    """
    # Load AES key in raw bytes
    key_bytes = KeyManager.load_binary_key(key_file)

    # Validate key length if provided by GUI
    if key_bits:
        expected_len = key_bits // 8
        if len(key_bytes) != expected_len:
            raise ValueError(
                f"AES key must be {expected_len} bytes ({key_bits} bits). "
                f"Provided: {len(key_bytes)} bytes."
            )

    # Read message as binary
    data = FileManager.read_binary_file(message_file)

    # Encrypt
    if operation_type == "encrypt":
        iv = get_random_bytes(16)  # Initialization vector for CBC
        cipher = AES.new(key_bytes, AES.MODE_CBC, iv)
        ciphertext = cipher.encrypt(pad(data, AES.block_size))
        # Save IV + ciphertext
        FileManager.write_binary_file(output_file, iv + ciphertext)

    # Decrypt
    elif operation_type == "decrypt":
        iv = data[:16]
        ciphertext = data[16:]
        cipher = AES.new(key_bytes, AES.MODE_CBC, iv)
        plaintext = unpad(cipher.decrypt(ciphertext), AES.block_size)
        FileManager.write_binary_file(output_file, plaintext)

    else:
        raise ValueError("Invalid operation type for AES.")

    return f"AES {operation_type.upper()} complete. Output saved to {output_file}."


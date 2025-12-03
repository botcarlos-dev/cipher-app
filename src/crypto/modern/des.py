"""
DES Cipher Module
-----------------

This module provides functions to perform DES (Data Encryption Standard) encryption
and decryption in ECB mode with PKCS7 padding. Input and output files are handled
via FileManager, and input validation ensures proper key length and visible ASCII.

Functions
---------
run_des(operation_type, input_file, key_file, output_file)
    Encrypts or decrypts binary data using DES.

pad_pkcs7(data, block_size=8)
    Apply PKCS7 padding to data to align with DES block size.

unpad_pkcs7(data, block_size=8)
    Remove PKCS7 padding from decrypted data.
"""

from Crypto.Cipher import DES
from src.io.file_manager import FileManager
from src.io.validators import ValidationError


def run_des(operation_type, input_file, key_file, output_file):
    """
    Perform DES encryption or decryption on a binary file using ECB mode.

    Parameters
    ----------
    operation_type : str
        Either "encrypt" or "decrypt".
    input_file : str
        Path to input file (plaintext for encryption, ciphertext for decryption).
    key_file : str
        Path to key file containing exactly 8 visible ASCII characters (64 bits).
    output_file : str
        Path to save the output file.

    Returns
    -------
    str
        Confirmation message indicating the operation completed and output path.

    Raises
    ------
    ValidationError
        If key length is not 8 characters, contains invalid characters, or if
        operation_type is invalid, or if padding is invalid during decryption.
    IOError
        If reading or writing files fails.
    """
    # Read key
    key_text = FileManager.read_file(key_file).strip()

    # Validate key length
    if len(key_text) != 8:
        raise ValidationError("DES key must have exactly 8 characters (64 bits).")

    # Validate visible ASCII
    if not all(32 <= ord(c) <= 126 for c in key_text):
        raise ValidationError("DES key must contain only visible ASCII characters.")

    key = key_text.encode("ascii")

    # Read input data
    data = FileManager.read_binary_file(input_file)

    # Initialize DES cipher in ECB mode
    cipher = DES.new(key, DES.MODE_ECB)

    # Perform operation
    if operation_type == "encrypt":
        padded_data = pad_pkcs7(data, block_size=8)
        output = cipher.encrypt(padded_data)

    elif operation_type == "decrypt":
        decrypted = cipher.decrypt(data)
        output = unpad_pkcs7(decrypted, block_size=8)

    else:
        raise ValidationError("Invalid operation type for DES.")

    # Save output
    FileManager.write_binary_file(output_file, output)

    return f"DES {operation_type.upper()} completed -> {output_file}"


def pad_pkcs7(data, block_size=8):
    """
    Apply PKCS7 padding to binary data.

    Parameters
    ----------
    data : bytes
        Data to pad.
    block_size : int, optional
        Block size to align to (default is 8 bytes for DES).

    Returns
    -------
    bytes
        Padded data.
    """
    pad_len = block_size - (len(data) % block_size)
    return data + bytes([pad_len] * pad_len)


def unpad_pkcs7(data, block_size=8):
    """
    Remove PKCS7 padding from binary data.

    Parameters
    ----------
    data : bytes
        Padded data to unpad.
    block_size : int, optional
        Block size used for padding (default 8 bytes for DES).

    Returns
    -------
    bytes
        Unpadded original data.

    Raises
    ------
    ValidationError
        If data is empty or contains invalid padding.
    """
    if len(data) == 0:
        raise ValidationError("Invalid DES data (empty after decryption).")

    pad_len = data[-1]

    if pad_len < 1 or pad_len > block_size:
        raise ValidationError("Invalid padding in DES decryption.")

    return data[:-pad_len]


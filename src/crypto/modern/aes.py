from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import os

from src.io.file_manager import FileManager
from src.io.key_manager import KeyManager

def run_aes(operation_type, message_file, key_file, output_file, key_bits=None):
    # Load key as binary - it's already bytes, no encoding needed!
    key_bytes = KeyManager.load_binary_key(key_file)

    # Validate key length based on GUI selection
    if key_bits:
        expected_len = key_bits // 8
        if len(key_bytes) != expected_len:
            raise ValueError(f"Key length {len(key_bytes)} bytes doesn't match selected {key_bits} bits ({expected_len} bytes)")
    else:
        # Fallback validation
        if len(key_bytes) not in (16, 24, 32):
            raise ValueError("Invalid key length. Must be 16, 24 or 32 bytes.")

    data = FileManager.read_binary_file(message_file)

    if operation_type == "encrypt":
        iv = get_random_bytes(16)
        cipher = AES.new(key_bytes, AES.MODE_CBC, iv)
        ciphertext = cipher.encrypt(pad(data, AES.block_size))
        FileManager.write_binary_file(output_file, iv + ciphertext)

    elif operation_type == "decrypt":
        iv = data[:16]
        ciphertext = data[16:]
        cipher = AES.new(key_bytes, AES.MODE_CBC, iv)
        plaintext = unpad(cipher.decrypt(ciphertext), AES.block_size)
        FileManager.write_binary_file(output_file, plaintext)

    else:
        raise ValueError("Invalid operation_type: must be 'encrypt' or 'decrypt'.")

    return f"AES {operation_type}ion complete. Output saved to {output_file}."

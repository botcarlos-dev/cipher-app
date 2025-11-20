class KeyManager:
    @staticmethod
    def load_key(path: str) -> str:
        """Loads a key from a file."""
        from .file_manager import FileManager
        return FileManager.read_file(path).strip()

    @staticmethod
    def validate_key(key: str) -> bool:
        """Checks if  akey is valid for basic classical ciphers."""
        return key.isalpha() and len(key) > 0

    @staticmethod
    def load_binary_key(path: str) -> bytes:
        """Loads a key in binary format."""
        with open(path, "rb") as f:
            return f.read()

    @staticmethod
    def validate_aes_key(key_bytes: bytes, expected_bits: int) -> bool:
        """
        Ensures AES key has the correct size:
        - 128 bits  -> 16 bytes
        - 192 bits  -> 24 bytes
        - 256 bits  -> 32 bytes
        """
        return len(key_bytes) == expected_bits // 8

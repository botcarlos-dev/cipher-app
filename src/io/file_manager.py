from pathlib import Path

class FileManager:
    @staticmethod
    def read_file(path: str) -> str:
        """Read a file and return the contents."""
        try:
            with open(path, "r", encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            raise IOError(f"Failed to read file '{path}': {e}")

    @staticmethod
    def write_file(path: str, data: str) -> None:
        """Write data to a file."""
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(data)
        except Exception as e:
            raise IOError(f"Failed to write file '{path}': {e}")

    @staticmethod
    def read_binary_file(path: str) -> bytes:
        try:
            with open(path, "rb") as f:
                return f.read()
        except Exception as e:
            raise IOError(f"Failed to read file '{path}': {e}")

    @staticmethod
    def write_binary_file(path: str, data: bytes) -> None:
        """Write data to a binary file."""
        try:
            with open(path, "wb") as f:
                f.write(data)
        except Exception as e:
            raise IOError(f"Failed to write file '{path}': {e}")


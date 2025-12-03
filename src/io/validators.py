from pathlib import Path

class ValidationError(Exception):
    """Raised when validation of cipher inputs fails."""
    pass

class Validators:
    @staticmethod
    def file_exists(path: str) -> bool:
        return Path(path).is_file()

    @staticmethod
    def all_required_files_present(message, key) -> bool:
        return all(Path(p).is_file() for p in (message, key))


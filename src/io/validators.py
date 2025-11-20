from pathlib import Path

class Validators:
    @staticmethod
    def file_exists(path: str) -> bool:
        return Path(path).is_file()

    @staticmethod
    def all_required_files_present(message, key) -> bool:
        return all(Path(p).is_file() for p in (message, key))


import os
from PyQt6.QtWidgets import QMessageBox
from src.crypto.classical.vigenere import run_vigenere
from src.crypto.classical.playfair import run_playfair
from src.crypto.modern.des import run_des
from src.crypto.modern.aes import run_aes
from src.io.file_manager import FileManager
from src.io.key_manager import KeyManager


class OperationController:
    """
    Controls encryption and decryption operations for all supported ciphers.

    This class acts as the orchestration layer between:
    - GUI components (file selectors, cipher selector, status bar)
    - File handling utilities (`FileManager`, `KeyManager`)
    - Cryptographic execution functions (`run_vigenere`, `run_aes`, etc.)

    Each call to `run_operation()` validates inputs, loads required files,
    executes the selected cipher, and updates the GUI with results or errors.
    """

    def __init__(self, main_window):
        """
        Initialize the controller.

        Parameters
        ----------
        main_window : QMainWindow
            Reference to the main application window, providing access to:
            - cipher selector widget
            - file path text boxes
            - output label
            - status bar
        """
        self.main_window = main_window

    # ------------------------------------------------------------------
    def run_operation(self, mode="encrypt"):
        """
        Run an encryption or decryption operation based on GUI selections.

        Workflow
        --------
        1. Reads selected cipher from UI.
        2. Validates required file paths (message, key, table).
        3. Loads input files (text or binary depending on cipher).
        4. Calls the appropriate cryptographic function.
        5. Displays success or error messages to the user.

        Parameters
        ----------
        mode : str, optional
            "encrypt" or "decrypt". Default is "encrypt".

        Returns
        -------
        None
            Results are written to output files and displayed in the UI.
        """
        cipher_name = self.main_window.cipher_selector.get_selected_cipher()
        msg_path = self.main_window.message_path.text().strip()
        key_path = self.main_window.key_path.text().strip()
        table_path = self.main_window.table_path.text().strip()

        # ---------------------------------------------------------
        # REQUIRED INPUT RULES PER CIPHER
        # ---------------------------------------------------------
        cipher_requirements = {
            "Vigenère": {"key": True,  "table": True},
            "Playfair": {"key": False, "table": True},
            "DES":      {"key": True,  "table": False},
            "AES":      {"key": True,  "table": False},
        }
        req = cipher_requirements[cipher_name]

        # ---------------------------------------------------------
        # VALIDATE INPUT PATHS
        # ---------------------------------------------------------
        if not os.path.exists(msg_path):
            self._show_error("Message file not found.")
            return

        if req["key"] and not os.path.exists(key_path):
            self._show_error("Key file not found.")
            return

        if req["table"] and not os.path.exists(table_path):
            self._show_error("Table file not found.")
            return

        # ---------------------------------------------------------
        # CLASSICAL CIPHER INPUT LOADING (TEXT)
        # ---------------------------------------------------------
        if cipher_name == "Vigenère":
            try:
                message = FileManager.read_file(msg_path)
                key = KeyManager.load_key(key_path)
                table = FileManager.read_file(table_path)
            except Exception as e:
                self._show_error(f"Failed to read input files: {e}")
                return

        elif cipher_name == "Playfair":
            try:
                message = FileManager.read_file(msg_path)
                key = None  # Playfair uses only a table
                table = FileManager.read_file(table_path)
            except Exception as e:
                self._show_error(f"Failed to read input files: {e}")
                return

        # ---------------------------------------------------------
        # MODERN CIPHER INPUT LOADING (BINARY)
        # ---------------------------------------------------------
        else:  # AES or DES
            try:
                message_bytes = FileManager.read_binary_file(msg_path)
            except Exception as e:
                self._show_error(f"Failed to read message file (binary): {e}")
                return

        # ---------------------------------------------------------
        # CIPHER EXECUTION
        # ---------------------------------------------------------
        try:
            # -------------------- VIGENÈRE ------------------------
            if cipher_name == "Vigenère":
                output_path = "samples/VIGENERE/output_vigenere.txt"
                result = run_vigenere(mode, msg_path, key_path, table_path, output_path)

            # -------------------- PLAYFAIR -------------------------
            elif cipher_name == "Playfair":
                output_path = "samples/PLAYFAIR/output_playfair.txt"
                result = run_playfair(mode, msg_path, table_path, output_path)

            # -------------------- DES ------------------------------
            elif cipher_name == "DES":
                output_path = "samples/DES/output_des.bin"
                result = run_des(mode, msg_path, key_path, output_path)

            # -------------------- AES ------------------------------
            elif cipher_name == "AES":
                # 1. Determine expected key length from UI
                aes_bits = self.main_window.cipher_selector.get_aes_key_size()
                expected_len = aes_bits // 8

                # 2. Load AES key in binary form
                key_bytes = KeyManager.load_binary_key(key_path)

                # 3. Validate key length
                if len(key_bytes) != expected_len:
                    self._show_error(
                        f"Invalid AES key length!\n"
                        f"Selected: {aes_bits} bits ({expected_len} bytes)\n"
                        f"File: {len(key_bytes)} bytes"
                    )
                    return

                # 4. Execute AES
                output_path = "samples/AES/output_aes.bin"
                result = run_aes(mode, msg_path, key_path, output_path, aes_bits)

            # -------------------- FALLBACK -------------------------
            else:
                raise ValueError("Unknown cipher selected.")

        except Exception as e:
            self._show_error(f"Error during {mode}: {e}")
            return

        # ---------------------------------------------------------
        # SUCCESS FEEDBACK
        # ---------------------------------------------------------
        self.main_window.output_label.setText(result)
        self.main_window.statusBar().showMessage(
            f"{mode.capitalize()}ion completed successfully!"
        )

    # ------------------------------------------------------------------
    def _show_error(self, message):
        """
        Display an error dialog and update the status bar.

        Parameters
        ----------
        message : str
            Error message to display to the user.
        """
        QMessageBox.critical(self.main_window, "Error", message)
        self.main_window.statusBar().showMessage("Error")


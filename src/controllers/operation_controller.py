import os
from PyQt6.QtWidgets import QMessageBox
from src.crypto.classical.vigenere import run_vigenere
from src.crypto.modern.aes import run_aes
from src.io.file_manager import FileManager
from src.io.key_manager import KeyManager


class OperationController:
    def __init__(self, main_window):
        self.main_window = main_window

    def run_operation(self, mode="encrypt"):
        """Runs encryption or decryption based on user input."""
        cipher_name = self.main_window.cipher_selector.get_selected_cipher()
        msg_path = self.main_window.message_path.text().strip()
        key_path = self.main_window.key_path.text().strip()
        table_path = self.main_window.table_path.text().strip()

        # ---------------------------------------------------------
        # VALIDATE INPUT FILES
        # ---------------------------------------------------------
        if not os.path.exists(msg_path):
            self._show_error("Message file not found.")
            return
        if not os.path.exists(key_path):
            self._show_error("Key file not found.")
            return
        if cipher_name in ("Vigenère", "Playfair") and not os.path.exists(table_path):
            self._show_error("Table file required for this cipher.")
            return

        # ---------------------------------------------------------
        # CLASSICAL CIPHERS (TEXT MODE)
        # ---------------------------------------------------------
        if cipher_name in ("Vigenère", "Playfair"):
            try:
                message = FileManager.read_file(msg_path)
                key = KeyManager.load_key(key_path)

                table = ""
                if cipher_name == "Vigenère":
                    table = FileManager.read_file(table_path)

            except Exception as e:
                self._show_error(f"Failed to read input files: {e}")
                return

        # ---------------------------------------------------------
        # MODERN CIPHERS (BINARY MODE)
        # ---------------------------------------------------------
        else:  # AES or DES
            try:
                message_bytes = FileManager.read_binary_file(msg_path)
            except Exception as e:
                self._show_error(f"Failed to read message file (binary): {e}")
                return

        # ---------------------------------------------------------
        # EXECUTE CIPHER
        # ---------------------------------------------------------
        try:
            # -------------------- VIGENERE ------------------------
            if cipher_name == "Vigenère":
                output_path = "output_vigenere.txt"
                result = run_vigenere(
                    mode, msg_path, key_path, table_path, output_path
                )

            # -------------------- PLAYFAIR ------------------------
            elif cipher_name == "Playfair":
                result = f"[{mode.upper()}ED] (Playfair) OK"

            # -------------------- DES (placeholder) --------------
            elif cipher_name == "DES":
                result = f"[{mode.upper()}ED] (DES) OK"

            # -------------------- AES ----------------------------
            elif cipher_name == "AES":

                # 1. Get selected AES key size from GUI
                aes_bits = self.main_window.cipher_selector.get_aes_key_size()
                expected_len = aes_bits // 8

                # 2. Read AES key via key_manager (binary)
                key_bytes = KeyManager.load_binary_key(key_path)
           
                   # 3. Validate key length
                if len(key_bytes) != expected_len:
                    self._show_error(
                        f"Invalid AES key length!\n"
                        f"GUI selection: {aes_bits} bits ({expected_len} bytes)\n"
                        f"Key file: {len(key_bytes)} bytes"
                    )
                    return

                # 4. Run AES
                output_path = "output_aes.bin"
                result = run_aes(
                    mode,
                    msg_path,
                    key_path,
                    output_path,
                    aes_bits
                )

            else:
                raise ValueError("Unknown cipher selected.")

        except Exception as e:
            self._show_error(f"Error during {mode}: {e}")
            return

        # ---------------------------------------------------------
        # SHOW SUCCESS
        # ---------------------------------------------------------
        self.main_window.output_label.setText(result)
        self.main_window.statusBar().showMessage(f"{mode.capitalize()}ion completed successfully!")

    # -------------------------------------------------------------
    def _show_error(self, message):
        QMessageBox.critical(self.main_window, "Error", message)
        self.main_window.statusBar().showMessage("Error")


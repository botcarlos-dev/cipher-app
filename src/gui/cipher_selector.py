"""
Cipher Selector Widget
----------------------
This module defines the `CipherSelector` class, a custom PyQt6 widget that
allows users to select a cipher type to be used by the application.

It supports classical ciphers (Vigenère, Playfair) and modern ones (DES, AES).
When AES is selected, the user can additionally choose the desired key size.
Whenever the selection changes, a `cipherChanged` signal is emitted.
"""

from PyQt6.QtWidgets import (
        QWidget,
        QGroupBox,
        QVBoxLayout,
        QHBoxLayout,
        QRadioButton,
        QLabel,
        QComboBox,
        )
from PyQt6.QtCore import pyqtSignal


class CipherSelector(QGroupBox):
    """
    A user interface component for selecting a cryptographic algorithm.

    This widget groups multiple radio buttons representing different ciphers.
    A combo box for AES key lengths becomes active only when AES is selected.

    Signals
    -------
    cipherChanged : pyqtSignal(str)
        Emitted whenever the user selects a different cipher or changes AES key size.
    """

    cipherChanged = pyqtSignal(str)

    def __init__(self):
        """
        Initialize the cipher selection widget.

        Sets up UI elements for:
        - Classical ciphers (Vigenère, Playfair)
        - Modern ciphers (DES, AES)
        - AES key size selection (128, 192, 256 bits)
        """
        super().__init__("Select Cipher")
        self.setLayout(QVBoxLayout())

        # Classical ciphers
        self.vigenere_radio = QRadioButton("Vigenère Cipher")
        self.playfair_radio = QRadioButton("Playfair Cipher")

        # Modern ciphers
        self.des_radio = QRadioButton("DES")
        self.aes_radio = QRadioButton("AES")

        # AES key length selector
        self.aes_key_label = QLabel("AES Key Size:")
        self.aes_key_combo = QComboBox()
        self.aes_key_combo.addItems(["128 bits", "192 bits", "256 bits"])
        self.aes_key_label.setEnabled(False)
        self.aes_key_combo.setEnabled(False)

        # Horizontal layout for modern cipher section
        modern_layout = QHBoxLayout()
        modern_layout.addWidget(self.des_radio)
        modern_layout.addWidget(self.aes_radio)
        modern_layout.addWidget(self.aes_key_label)
        modern_layout.addWidget(self.aes_key_combo)
        modern_layout.addStretch()

        # Add widgets to group layout
        self.layout().addWidget(QLabel("Classical Ciphers:"))
        self.layout().addWidget(self.vigenere_radio)
        self.layout().addWidget(self.playfair_radio)
        self.layout().addSpacing(10)
        self.layout().addWidget(QLabel("Modern Ciphers:"))
        self.layout().addLayout(modern_layout)

        # Default selection
        self.vigenere_radio.setChecked(True)

        # Connect all relevant signals
        self._connect_signals()

    # ------------------------------------------------------------------
    # Internal connections
    # ------------------------------------------------------------------

    def _connect_signals(self):
        """
        Connect all radio buttons and combo box events to handlers.

        Ensures that the widget updates itself properly and emits signals
        when the user changes cipher selection or AES key size.
        """
        self.vigenere_radio.toggled.connect(self._on_cipher_changed)
        self.playfair_radio.toggled.connect(self._on_cipher_changed)
        self.des_radio.toggled.connect(self._on_cipher_changed)
        self.aes_radio.toggled.connect(self._on_cipher_changed)

        # When AES is selected and the key size changes, re-emit the selection
        self.aes_key_combo.currentIndexChanged.connect(self._on_aes_key_changed)

    # ------------------------------------------------------------------
    # Event handlers
    # ------------------------------------------------------------------

    def _on_cipher_changed(self):
        """
        Handle cipher selection changes.

        Enables or disables the AES key size controls depending on whether
        AES is selected, then emits the updated cipher name via `cipherChanged`.
        """
        cipher = self.get_selected_cipher()

        # Enable key size selector only for AES
        aes_selected = cipher == "AES"
        self.aes_key_label.setEnabled(aes_selected)
        self.aes_key_combo.setEnabled(aes_selected)

        # Emit selection change
        self.cipherChanged.emit(cipher)

    def _on_aes_key_changed(self):
        """
        Re-emit the current cipher selection when the AES key size changes.

        This is useful so parent components are aware that the AES configuration
        as a whole has changed.
        """
        cipher = self.get_selected_cipher()
        if cipher == "AES":
            self.cipherChanged.emit(cipher)

    # ------------------------------------------------------------------
    # Utility methods
    # ------------------------------------------------------------------

    def get_selected_cipher(self):
        """
        Return the currently selected cipher.

        Returns
        -------
        str
            One of: "Vigenère", "Playfair", "DES", "AES".
        """
        if self.vigenere_radio.isChecked():
            return "Vigenère"
        elif self.playfair_radio.isChecked():
            return "Playfair"
        elif self.des_radio.isChecked():
            return "DES"
        elif self.aes_radio.isChecked():
            return "AES"
        return ""

    def get_aes_key_size(self):
        """
        Return the AES key size in bits.

        Returns
        -------
        int
            The AES key length (128, 192, or 256).
        """
        text = self.aes_key_combo.currentText()
        return int(text.split()[0])  # e.g. "128 bits" -> 128


# ----------------------------------------------------------------------
# Quick testing
# ----------------------------------------------------------------------
if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import QApplication

    app = QApplication(sys.argv)
    selector = CipherSelector()
    selector.show()
    sys.exit(app.exec())


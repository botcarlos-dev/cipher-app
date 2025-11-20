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
    A widget that allows users to choose which cipher to use.
    Emits a signal when the selected cipher changes.
    """

    cipherChanged = pyqtSignal(str)

    def __init__(self):
        super().__init__("Select Cipher")
        self.setLayout(QVBoxLayout())

        #Classical ciphers
        self.vigenere_radio = QRadioButton("Vigenère Cipher")
        self.playfair_radio = QRadioButton("Playfair Cipher")

        #Modern ciphers
        self.des_radio = QRadioButton("DES")
        self.aes_radio = QRadioButton("AES")

        #AES key length selector
        self.aes_key_label = QLabel("AES Key Size:")
        self.aes_key_combo = QComboBox()
        self.aes_key_combo.addItems(["128 bits", "192 bits", "256 bits"])
        self.aes_key_label.setEnabled(False)
        self.aes_key_combo.setEnabled(False)

        #Arrange modern cipher section horizontally
        modern_layout = QHBoxLayout()
        modern_layout.addWidget(self.des_radio)
        modern_layout.addWidget(self.aes_radio)
        modern_layout.addWidget(self.aes_key_label)
        modern_layout.addWidget(self.aes_key_combo)
        modern_layout.addStretch()

        #Add all widgets
        self.layout().addWidget(QLabel("Classical Ciphers:"))
        self.layout().addWidget(self.vigenere_radio)
        self.layout().addWidget(self.playfair_radio)
        self.layout().addSpacing(10)
        self.layout().addWidget(QLabel("Modern Ciphers:"))
        self.layout().addLayout(modern_layout)

        # Set default
        self.vigenere_radio.setChecked(True)

        # Connect signals
        self._connect_signals()

    # Internal connections
    def _connect_signals(self):
        """Connects each radio button to signal emission."""
        self.vigenere_radio.toggled.connect(self._on_cipher_changed)
        self.playfair_radio.toggled.connect(self._on_cipher_changed)
        self.des_radio.toggled.connect(self._on_cipher_changed)
        self.aes_radio.toggled.connect(self._on_cipher_changed)

        self.aes_key_combo.currentIndexChanged.connect(self._on_aes_key_changed)

    # Event handlers
    def _on_cipher_changed(self):
        """Called whenever the user switches cipher."""
        cipher = self.get_selected_cipher()

        # Enable or disable AES key size selector
        aes_selected = cipher == "AES"
        self.aes_key_label.setEnabled(aes_selected)
        self.aes_key_combo.setEnabled(aes_selected)

        # Emit signal
        self.cipherChanged.emit(cipher)

    def _on_aes_key_changed(self):
        """Re-emit signal when AES key size changes."""
        cipher = self.get_selected_cipher()
        if cipher == "AES":
            self.cipherChanged.emit(cipher)

    # Utility methods
    def get_selected_cipher(self):
        """Returns the name of the currently selected cipher."""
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
        """Returns AES key size in bits (as integer)."""
        text = self.aes_key_combo.currentText()
        return int(text.split()[0])  # e.g. "128 bits" -> 128


# quick testing
if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import QApplication

    app = QApplication(sys.argv)
    selector = CipherSelector()
    selector.show()
    sys.exit(app.exec())

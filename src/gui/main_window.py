"""
Main Window Module
------------------
This module defines the `MainWindow` class, which represents the primary
graphical interface for the Cipher Application. It handles:

- Cipher selection (Vigenère, Playfair, DES, AES)
- File input selection (message, key, table)
- Encryption and decryption actions
- Menu bar (File, Help)
- Status bar messages
- Interaction with `OperationController` to run operations

The class uses PyQt6 for GUI construction.
"""

from PyQt6.QtWidgets import (
        QApplication,
        QMainWindow,
        QWidget,
        QLabel,
        QLineEdit,
        QPushButton,
        QVBoxLayout,
        QHBoxLayout,
        QGridLayout,
        QGroupBox,
        QStatusBar,
        QFileDialog,
        QMessageBox,
        QMenuBar,
        QMenu,
        )
from PyQt6.QtCore import Qt
from .cipher_selector import CipherSelector     # Custom widget for selecting cipher type
from .dialogs import Dialogs                    # Centralized helper for dialogs and file pickers
from src.controllers.operation_controller import OperationController    # Handles execution of crypto operations


class MainWindow(QMainWindow):
    """
    The main window of the Cipher Application.

    This class builds the GUI layout, manages user inputs, provides menus,
    handles button actions, updates the status bar, and communicates with the
    `OperationController` to execute encryption and decryption tasks.

    Attributes
    ----------
    cipher_selector : CipherSelector
        Widget for selecting the desired cipher.
    controller : OperationController
        Handles and executes cryptographic operations.
    """

    def __init__(self):
        """
        Initialize the main window, construct the interface components,
        create the menu bar, connect signals, and prepare the controller.
        """
        super().__init__()
        self.setWindowTitle("Cipher Appllication")
        self.setMinimumSize(700, 500)

        # Build and arrange all GUI components
        self._init_ui()

        # Create menu bar entries (File, Help)
        self._create_menu_bar()

        # Connect widget signals (buttons, selector changes, etc.)
        self._connect_signals()

        # Create controller responsible for executing operations
        self.controller = OperationController(self)

        self.statusBar().showMessage("Ready.")

    # ----------------------------------------------------------------------
    # UI Setup
    # ----------------------------------------------------------------------

    def _init_ui(self):
        """
        Build the main layout and all contained widgets.

        Includes:
        - Cipher selector
        - File inputs for message, key, and table
        - Encrypt / Decrypt buttons
        - Output label
        - Status bar
        """
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout()
        central_widget.setLayout(layout)

        # Cipher Selector
        self.cipher_selector = CipherSelector()
        layout.addWidget(self.cipher_selector)

        # File input group box
        self.file_group = QGroupBox("Input Files")
        file_layout = QGridLayout()

        # Message file
        self.message_label = QLabel("Message File:")
        self.message_path = QLineEdit()
        self.message_browse = QPushButton("Browse")

        # Key file
        self.key_label = QLabel("Key File:")
        self.key_path = QLineEdit()
        self.key_browse = QPushButton("Browse")

        # Table file (Vigenère / Playfair)
        self.table_label = QLabel("Table File:")
        self.table_path = QLineEdit()
        self.table_browse = QPushButton("Browse")

        # Add rows to layout
        file_layout.addWidget(self.message_label, 0, 0)
        file_layout.addWidget(self.message_path, 0, 1)
        file_layout.addWidget(self.message_browse, 0, 2)

        file_layout.addWidget(self.key_label, 1, 0)
        file_layout.addWidget(self.key_path, 1, 1)
        file_layout.addWidget(self.key_browse, 1, 2)

        file_layout.addWidget(self.table_label, 2, 0)
        file_layout.addWidget(self.table_path, 2, 1)
        file_layout.addWidget(self.table_browse, 2, 2)

        self.file_group.setLayout(file_layout)
        layout.addWidget(self.file_group)

        # Operation buttons
        button_layout = QHBoxLayout()
        self.encrypt_btn = QPushButton("Encrypt")
        self.decrypt_btn = QPushButton("Decrypt")
        button_layout.addStretch()
        button_layout.addWidget(self.encrypt_btn)
        button_layout.addWidget(self.decrypt_btn)
        button_layout.addStretch()

        layout.addLayout(button_layout)

        # Output label (for simple feedback)
        self.output_label = QLabel("")
        self.output_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.output_label)

        # Status bar
        self.setStatusBar(QStatusBar())

    # ----------------------------------------------------------------------
    # Menu bar
    # ----------------------------------------------------------------------

    def _create_menu_bar(self):
        """
        Create the application's menu bar.

        Contains:
        - File menu with 'Exit'
        - Help menu with 'About'
        """
        menu_bar = QMenuBar()
        self.setMenuBar(menu_bar)

        # File menu
        file_menu = QMenu("File", self)
        exit_action = file_menu.addAction("Exit")

        # Help menu
        help_menu = QMenu("Help", self)
        about_action = help_menu.addAction("About")

        # Add menus to menu bar
        menu_bar.addMenu(file_menu)
        menu_bar.addMenu(help_menu)

        # Connect actions
        exit_action.triggered.connect(self.close)
        about_action.triggered.connect(self._show_about)

    # ----------------------------------------------------------------------
    # Signal Connections
    # ----------------------------------------------------------------------

    def _connect_signals(self):
        """
        Connect all signal handlers to their corresponding widgets.
        """
        self.cipher_selector.cipherChanged.connect(self._on_cipher_changed)

        self.message_browse.clicked.connect(lambda: self._browse_file(self.message_path))
        self.key_browse.clicked.connect(lambda: self._browse_file(self.key_path))
        self.table_browse.clicked.connect(lambda: self._browse_file(self.table_path))

        self.encrypt_btn.clicked.connect(self._on_encrypt_clicked)
        self.decrypt_btn.clicked.connect(self._on_decrypt_clicked)

    # ----------------------------------------------------------------------
    # Event Handlers
    # ----------------------------------------------------------------------

    def _on_cipher_changed(self, cipher_name):
        """
        Adjust input-field availability depending on the selected cipher.

        Parameters
        ----------
        cipher_name : str
            The name of the cipher selected in the UI.
        """
        # Reset defaults: key enabled, table disabled
        self.key_label.setEnabled(True)
        self.key_path.setEnabled(True)
        self.key_browse.setEnabled(True)

        self.table_label.setEnabled(False)
        self.table_path.setEnabled(False)
        self.table_browse.setEnabled(False)

        if cipher_name == "Vigenère":
            # Vigenère uses both key and table files
            self.table_label.setEnabled(True)
            self.table_path.setEnabled(True)
            self.table_browse.setEnabled(True)

        elif cipher_name == "Playfair":
            # Playfair does not use a standalone key file
            self.key_label.setEnabled(False)
            self.key_path.setEnabled(False)
            self.key_browse.setEnabled(False)

            # Playfair uses a table file
            self.table_label.setEnabled(True)
            self.table_path.setEnabled(True)
            self.table_browse.setEnabled(True)

        # DES / AES use only key files → default state already applies

        self.statusBar().showMessage(f"Selected cipher: {cipher_name}")

    def _browse_file(self, target_field):
        """
        Open a file dialog and store the selected path into the given QLineEdit.

        Parameters
        ----------
        target_field : QLineEdit
            Field where the selected path will be written.
        """
        file_path = Dialogs.open_file(self, "Select file")
        if file_path:
            target_field.setText(file_path)

    def _on_encrypt_clicked(self):
        """
        Handle the Encrypt button click. Shows a dialog and triggers
        the encryption operation via the controller.
        """
        Dialogs.show_info(self, "Encrypt", "Encryption process will start here.")
        self.statusBar().showMessage("Encrypting...")
        self.controller.run_operation("encrypt")

    def _on_decrypt_clicked(self):
        """
        Handle the Decrypt button click. Shows a dialog and triggers
        the decryption operation via the controller.
        """
        Dialogs.show_info(self, "Decrypt", "Decryption process will start here.")
        self.statusBar().showMessage("Decrypting...")
        self.controller.run_operation("decrypt")

    def _show_about(self):
        """
        Display the About dialog.
        """
        Dialogs.show_info(
            self,
            "About",
            "Cipher Application\n\nSupports Vigenère, Playfair, DES, and AES.\nDeveloped for academic purposes.",
        )


# For direct UI testing
if __name__ == "__main__":
    import sys

    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


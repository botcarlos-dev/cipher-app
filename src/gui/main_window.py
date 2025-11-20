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
from .cipher_selector import CipherSelector
from .dialogs import Dialogs
from src.controllers.operation_controller import OperationController


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Cipher Appllication")
        self.setMinimumSize(700, 500)

        
        #Initialize main layout
        self._init_ui()
        self._create_menu_bar()
        self._connect_signals()
        self.controller = OperationController(self)

        self.statusBar().showMessage("Ready.")


    #UI Setup
    def _init_ui(self):
        """Builds and arranges all main widgets."""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout()
        central_widget.setLayout(layout)

        #Cipher Selector
        self.cipher_selector = CipherSelector()
        layout.addWidget(self.cipher_selector)

        #File input section
        self.file_group = QGroupBox("Input Files")
        file_layout = QGridLayout()

        #Message file
        self.message_label = QLabel("Message File:")
        self.message_path = QLineEdit()
        self.message_browse = QPushButton("Browse")

        #Key file
        self.key_label = QLabel("Key File:")
        self.key_path = QLineEdit()
        self.key_browse = QPushButton("Browse")

        #Table file
        self.table_label = QLabel("Table File:")
        self.table_path = QLineEdit()
        self.table_browse = QPushButton("Browse")

        #Add rows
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

        #Operation buttons
        button_layout = QHBoxLayout()
        self.encrypt_btn = QPushButton("Encrypt")
        self.decrypt_btn = QPushButton("Decrypt")
        button_layout.addStretch()
        button_layout.addWidget(self.encrypt_btn)
        button_layout.addWidget(self.decrypt_btn)
        button_layout.addStretch()

        layout.addLayout(button_layout)

        #Status label
        self.output_label = QLabel("")
        self.output_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.output_label)

        #Status bar
        self.setStatusBar(QStatusBar())


    #Menu bar
    def _create_menu_bar(self):
        """Creates the File and Help menus."""
        menu_bar = QMenuBar()
        self.setMenuBar(menu_bar)

        #File menu
        file_menu = QMenu("File", self)
        open_action = file_menu.addAction("Open")
        save_action = file_menu.addAction("Save As")
        file_menu.addSeparator()
        exit_action = file_menu.addAction("Exit")

        #Help menu
        help_menu = QMenu("Help", self)
        about_action =help_menu.addAction("About")

        #Add to menubar
        menu_bar.addMenu(file_menu)
        menu_bar.addMenu(help_menu)

        #Connect menu actions
        exit_action.triggered.connect(self.close)
        about_action.triggered.connect(self._show_about)

    
    #Signal Connections
    def _connect_signals(self):
        """Connects all widget signals."""
        self.cipher_selector.cipherChanged.connect(self._on_cipher_changed)

        self.message_browse.clicked.connect(lambda: self._browse_file(self.message_path))
        self.key_browse.clicked.connect(lambda: self._browse_file(self.key_path))
        self.table_browse.clicked.connect(lambda: self._browse_file(self.table_path))

        self.encrypt_btn.clicked.connect(self._on_encrypt_clicked)
        self.decrypt_btn.clicked.connect(self._on_decrypt_clicked)

    #Event Handlers
    def _on_cipher_changed(self, cipher_name):
        """Enable/Disable file inputs depending on the cipher."""
        if cipher_name in ("Vigenère", "Playfair"):
            self.table_label.setEnabled(True)
            self.table_path.setEnabled(True)
            self.table_browse.setEnabled(True)
        else:
            self.table_label.setEnabled(False)
            self.table_path.setEnabled(False)
            self.table_browse.setEnabled(False)

        self.statusBar().showMessage(f"Selected cipher: {cipher_name}")
    
    def _browse_file(self, target_field):
        """Open a file dialog and set the selected path."""
        file_path = Dialogs.open_file(self, "Select file")
        if file_path:
            target_field.setText(file_path)

    def _on_encrypt_clicked(self):
        Dialogs.show_info(self, "Encrypt", "Encryption process will start here.")
        self.statusBar().showMessage("Encrypting...")
        self.controller.run_operation("encrypt")

    def _on_decrypt_clicked(self):
        Dialogs.show_info(self, "Decrypt", "Decryption process will start here.")
        self.statusBar().showMessage("Decrypting...")
        self.controller.run_operation("decrypt")

    def _show_about(self):
        Dialogs.show_info(
            self,
            "About",
            "Cipher Application\n\nSupports Vigenère, Playfair, DES, and AES.\nDeveloped for academic purposes.",
        )
 

#For direct UI testing
if __name__ == "__main__":
    import sys

    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())





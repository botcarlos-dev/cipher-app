from PyQt6.QtWidgets import QFileDialog, QMessageBox

class Dialogs:
    """Centralized file and message dialog utilities."""

    @staticmethod
    def open_file(parent, title="Open File", filter="All Files (*)"):
        """Opens a file selection dialog."""
        file_path, _ = QFileDialog.getOpenFileName(parent, title, "", filter)
        return file_path

    def save_file(parent, title="Save File As", filter="All Files (*)"):
        """Opens a save file dialog."""
        file_path, _ = QFileDialog.getOpenFileName(parent, title, "", filter)
        return file_path

    @staticmethod
    def show_info(parent, title, message):
        """Shows an information dialog."""
        QMessageBox.information(parent, title, message)

    @staticmethod
    def show_warning(parent, title, message):
        """Shows a warning dialog."""
        QMessageBox.warning(parent, title, message)

    @staticmethod
    def show_error(parent, title, message):
        """Shows an error dialog."""
        QMessageBox.critical(parent, title, message)

    @staticmethod
    def confirm_action(parent, title, message):
        """Asks user for confirmation before proceeding."""
        reply = QMessageBox.question(
            parent,
            title,
            message,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        return reply == QMessageBox.StandardButton.Yes


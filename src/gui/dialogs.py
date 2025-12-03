"""
Dialogs Module
--------------
This module provides a `Dialogs` utility class that centralizes all file dialog
and message dialog operations used by the application.

It acts as a helper wrapper around QFileDialog and QMessageBox to keep the UI
controller code clean and consistent.
"""

from PyQt6.QtWidgets import QFileDialog, QMessageBox


class Dialogs:
    """
    Centralized collection of static dialog utilities.

    This class provides:
    - File selection dialogs
    - Save-as dialogs
    - Information, warning, and error pop-up messages
    - Confirmation dialogs

    All methods are static so they can be used without creating instances.
    """

    @staticmethod
    def open_file(parent, title="Open File", filter="All Files (*)"):
        """
        Open a file selection dialog and return the chosen file path.

        Parameters
        ----------
        parent : QWidget
            The parent window associated with the dialog.
        title : str
            The dialog window title.
        filter : str
            File type filter string.

        Returns
        -------
        str
            The full path to the selected file, or an empty string if cancelled.
        """
        file_path, _ = QFileDialog.getOpenFileName(parent, title, "", filter)
        return file_path


    @staticmethod
    def show_info(parent, title, message):
        """
        Display an informational message dialog.

        Parameters
        ----------
        parent : QWidget
            Parent window.
        title : str
            Dialog title.
        message : str
            Message body.
        """
        QMessageBox.information(parent, title, message)

    @staticmethod
    def show_warning(parent, title, message):
        """
        Display a warning dialog.

        Parameters
        ----------
        parent : QWidget
            Parent window.
        title : str
            Dialog title.
        message : str
            Warning text.
        """
        QMessageBox.warning(parent, title, message)

    @staticmethod
    def show_error(parent, title, message):
        """
        Display an error dialog.

        Parameters
        ----------
        parent : QWidget
            Parent window.
        title : str
            Dialog title.
        message : str
            Error message text.
        """
        QMessageBox.critical(parent, title, message)

    @staticmethod
    def confirm_action(parent, title, message):
        """
        Display a confirmation dialog (Yes / No).

        Parameters
        ----------
        parent : QWidget
            Parent window.
        title : str
            Dialog title.
        message : str
            Question text.

        Returns
        -------
        bool
            True if user selects Yes, otherwise False.
        """
        reply = QMessageBox.question(
            parent,
            title,
            message,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        return reply == QMessageBox.StandardButton.Yes


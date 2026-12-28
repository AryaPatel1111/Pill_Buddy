from pathlib import Path

from PyQt5 import QtWidgets, uic

UI_FILE = Path(__file__).resolve().parent.parent / "frontend" / "login.ui"


class LoginWindow(QtWidgets.QDialog):
    def __init__(self):
        super(LoginWindow, self).__init__()
        uic.loadUi(str(UI_FILE), self)
        self.setWindowTitle("Pill Buddy")
        self.errorMessageLabel.clear()
        self.errorMessageLabel.setWordWrap(True)
        self.lineEditPassword.setEchoMode(QtWidgets.QLineEdit.Password)
        self.pushButtonLogin.clicked.connect(self.login)

    def login(self):
        employee_id = self.lineEditEmployeeID.text()
        password = self.lineEditPassword.text()

        if self.authenticate(employee_id, password):
            self.accept()  # Closes the login dialog
        else:
            self.errorMessageLabel.setText("Incorrect employee ID or password. Please try again.")
            self.lineEditPassword.clear()
            self.lineEditPassword.setFocus()

    def authenticate(self, employee_id, password):
        # Demo login only. A real version would check a password hash in a database.
        return employee_id == "demo" and password == "demo"

from pathlib import Path

from PyQt5 import QtWidgets, uic

from ui.backend.change_medication import ChangeMedicationWindow

UI_FILE = Path(__file__).resolve().parent.parent / "frontend" / "mainwindow.ui"


class MainWindow(QtWidgets.QWidget):
    def __init__(self):
        super(MainWindow, self).__init__()
        uic.loadUi(str(UI_FILE), self)
        self.setWindowTitle("Pill Buddy")
        self.medication_window = None

        self.buttonChangeMedication.clicked.connect(self.change_medication)

        # The log screen hasn't been built yet
        self.buttonCheckLogs.setEnabled(False)
        self.buttonCheckLogs.setToolTip("Not available yet")

    def change_medication(self):
        if self.medication_window is None:
            self.medication_window = ChangeMedicationWindow()
        self.medication_window.show()
        self.medication_window.raise_()

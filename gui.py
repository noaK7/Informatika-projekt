
import os

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QComboBox,
    QMessageBox,
    QFrame,
    QTextEdit,
    QApplication)

from PySide6.QtCore import Qt
from PySide6.QtGui import QPalette, QColor, QFont

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        #window postaVKE
        self.setWindowTitle("Kalkulator bodova za orijentacijsko trcanje")
        self.setMinimumSize(700, 600)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        self.main_layout = QVBoxLayout(central_widget)
        self.main_layout.setContentsMargins(40, 30, 40, 30)
        self.main_layout.setSpacing(15)

        self.create_widgets()
        self.apply_styles()

    def create_widgets(self):

        #naaslov
        self.title = QLabel("Kalkulator bodova za orijentacijsko trcanje")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.main_layout.addWidget(self.title)

        self.description = QLabel(
            "Zalijepi tablicu rezultata i odaberi kategoriju."
        )

        self.description.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.main_layout.addWidget(self.description)

        #IMport tablice
        text_frame = QFrame()
        text_frame.setObjectName("textFrame")

        text_layout = QVBoxLayout(text_frame)
        text_layout.setContentsMargins(15, 15, 15, 15)

        text_title = QLabel("Rezultati natjecanja")
        text_title.setObjectName("sectionTitle")

        text_layout.addWidget(text_title)

        self.text_input = QTextEdit()
        self.text_input.setPlaceholderText(
            "Zalijepi cijeli tekst tablice ovdje..."
        )

        text_layout.addWidget(self.text_input)

        self.main_layout.addWidget(text_frame)

        #katewgorija
        category_title = QLabel("Odaberi kategoriju")
        category_title.setObjectName("sectionTitle")

        self.main_layout.addWidget(category_title)

        self.category_box = QComboBox()

        self.category_box.addItems([
            "M12", "Ž12",
            "M14", "Ž14",
            "M16", "Ž16",
            "M18", "Ž18",
            "M20", "Ž20",
            "M21A", "Ž21A",
            "M21B", "Ž21B",
            "M35", "Ž35",
            "M45", "Ž45",
            "M55", "Ž55",
            "M65", "Ž65",
            "M70", "Ž70"
        ])

        self.category_box.setCurrentIndex(-1)
        self.category_box.setPlaceholderText("Odaberi kategoriju...")

        self.main_layout.addWidget(self.category_box)

        self.main_layout.addStretch()

        #gumb
        self.score_button = QPushButton("Pokreni bodovanje")
        self.score_button.setObjectName("scoreButton")

        self.score_button.clicked.connect(self.start_scoring)

        self.main_layout.addWidget(self.score_button)

    def start_scoring(self):

        tekst = self.text_input.toPlainText()

        if not tekst.strip():

            QMessageBox.warning(
                self,
                "Greska",
                "Prvo zalijepi tablicu rezultata!"
            )

            return

        kategorija = self.category_box.currentText()

        if not kategorija:

            QMessageBox.warning(
                self,
                "Greska",
                "Prvo odaberi kategoriju!"
            )

            return

        #spremanje podataka
        try:

            with open("Ulaz.txt", "w", encoding="utf-8") as file:
                file.write(f"{kategorija}\n" )
                file.write(tekst)

            QMessageBox.information(
                self,
                "Uspjesno",
                f"Tablica je spremljena u Ulaz.txt!\n"
                f"Odabrana kategorija: {kategorija}"
            )

        except Exception as error:

            QMessageBox.critical(
                self,
                "Greska",
                str(error)
            )

    def apply_styles(self):

        self.setStyleSheet("""
            QMainWindow {
                background-color: #20242b;
            }

            QLabel {
                color: #eeeeee;
                font-size: 14px;
            }

            QLabel#title {
                font-size: 24px;
                font-weight: bold;
            }

            QLabel#sectionTitle {
                font-size: 16px;
                font-weight: bold;
            }

            QFrame#textFrame {
                background-color: #292f38;
                border: 1px solid #414955;
                border-radius: 10px;
            }

            QTextEdit {
                background-color: #20242b;
                color: white;
                border: 1px solid #414955;
                border-radius: 7px;
                padding: 10px;
                font-size: 13px;
            }

            QPushButton {
                background-color: #384453;
                color: white;
                border: none;
                border-radius: 7px;
                padding: 12px;
                font-size: 14px;
            }

            QPushButton:hover {
                background-color: #4a5b70;
            }

            QPushButton#scoreButton {
                background-color: #287c58;
                font-size: 16px;
                font-weight: bold;
                padding: 15px;
            }

            QPushButton#scoreButton:hover {
                background-color: #32966b;
            }

            QComboBox {
                background-color: #292f38;
                color: white;
                border: 1px solid #414955;
                border-radius: 7px;
                padding: 12px;
                font-size: 14px;
            }

            QComboBox QAbstractItemView {
                background-color: #292f38;
                color: white;
                selection-background-color: #384453;
            }
        """)

        self.title.setObjectName("title")

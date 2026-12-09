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

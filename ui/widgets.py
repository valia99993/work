from PySide6.QtWidgets import (
    QPushButton,
    QFrame,
    QLabel,
    QVBoxLayout
)

from PySide6.QtGui import QFont

from PySide6.QtCore import Qt



class ColorButton(QPushButton):

    def __init__(self, text, color):

        super().__init__(text)

        self.setMinimumHeight(42)

        self.setMinimumWidth(150)


        self.setStyleSheet(f"""
        
        QPushButton {{
            background-color: {color};
            color:white;
            border:none;
            border-radius:8px;
            font-size:14px;
            font-weight:bold;
        }}

        QPushButton:hover {{
            opacity:0.8;
        }}

        QPushButton:pressed {{
            background-color:#111111;
        }}

        """)



class PriceCard(QFrame):

    def __init__(self, title, color):

        super().__init__()


        self.color = color


        self.setFixedHeight(120)


        self.setStyleSheet(f"""

        QFrame {{

            background:#252526;

            border-radius:12px;

            border:2px solid {color};

        }}

        """)


        layout = QVBoxLayout(self)


        self.title = QLabel(
            title
        )


        self.title.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )


        self.title.setFont(
            QFont(
                "Segoe UI",
                12,
                QFont.Weight.Bold
            )
        )


        self.title.setStyleSheet(
            f"""
            color:{color};
            """
        )


        self.value = QLabel(
            "0 ₽"
        )


        self.value.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )


        self.value.setFont(
            QFont(
                "Segoe UI",
                22,
                QFont.Weight.Bold
            )
        )


        self.value.setStyleSheet(
            """
            color:white;
            """
        )


        layout.addWidget(
            self.title
        )


        layout.addWidget(
            self.value
        )



    def set_value(self, value):

        self.value.setText(
            f"{value:,.2f} ₽"
            .replace(",", " ")
            .rstrip("0")
            .rstrip(".")
        )
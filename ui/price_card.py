from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel
)


class PriceCard(QWidget):

    def __init__(
        self,
        title,
        color
    ):

        super().__init__()


        self.setFixedHeight(
            120
        )

        self.setStyleSheet(
            f"""
            QWidget {{
                background-color: #1e1e1e;
                border-radius:15px;
                border:2px solid {color};
            }}
            """
        )


        layout = QVBoxLayout(
            self
        )


        self.title = QLabel(
            title
        )


        self.title.setStyleSheet(
            f"""
            color:{color};
            font-size:16px;
            font-weight:bold;
            """
        )


        self.value = QLabel(
            "0 ₽"
        )


        self.value.setStyleSheet(
            """
            color:white;
            font-size:28px;
            font-weight:bold;
            """
        )


        layout.addWidget(
            self.title
        )


        layout.addWidget(
            self.value
        )


        layout.addStretch()



        def set_value(self, value):

            text = f"{value:,.2f}".replace(",", " ")
            text = text.replace(".", ",")

            self.value.setText(
                f"{text} ₽"
            )
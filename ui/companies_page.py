from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QListWidget,
    QLabel,
    QFileDialog,
    QInputDialog,
    QMessageBox,
    QHBoxLayout
)

import os
import shutil



class CompaniesPage(QWidget):

    def __init__(self):

        super().__init__()

        self.base_path = os.path.join(
            "Data",
            "Companies"
        )


        os.makedirs(
            self.base_path,
            exist_ok=True
        )


        self.build_ui()


        self.load_companies()



    def build_ui(self):

        layout = QVBoxLayout(self)


        title = QLabel(
            "🏢 Организации для коммерческих предложений"
        )


        title.setStyleSheet(
            """
            font-size:18px;
            font-weight:bold;
            """
        )


        layout.addWidget(
            title
        )



        self.list = QListWidget()


        layout.addWidget(
            self.list
        )



        buttons = QHBoxLayout()


        self.add_button = QPushButton(
            "➕ Добавить организацию"
        )


        self.add_button.clicked.connect(
            self.add_company
        )



        self.header_button = QPushButton(
            "🖼 Загрузить шапку"
        )


        self.header_button.clicked.connect(
            self.add_header
        )



        self.signature_button = QPushButton(
            "✍ Загрузить подпись"
        )


        self.signature_button.clicked.connect(
            self.add_signature
        )


        buttons.addWidget(
            self.add_button
        )


        buttons.addWidget(
            self.header_button
        )


        buttons.addWidget(
            self.signature_button
        )


        layout.addLayout(
            buttons
        )



    def load_companies(self):

        self.list.clear()


        if not os.path.exists(
            self.base_path
        ):

            return


        for name in os.listdir(
            self.base_path
        ):

            full = os.path.join(
                self.base_path,
                name
            )


            if os.path.isdir(full):

                self.list.addItem(
                    name
                )



    def add_company(self):

        name, ok = QInputDialog.getText(
            self,
            "Новая организация",
            "Название:"
        )


        if not ok or not name:

            return



        path = os.path.join(
            self.base_path,
            name
        )


        os.makedirs(
            path,
            exist_ok=True
        )


        self.load_companies()



    def selected_company(self):

        item = self.list.currentItem()


        if not item:

            QMessageBox.warning(
                self,
                "Ошибка",
                "Выберите организацию"
            )

            return None


        return os.path.join(
            self.base_path,
            item.text()
        )



    def add_header(self):

        company = self.selected_company()


        if not company:

            return



        file, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите шапку",
            "",
            "Images (*.png *.jpg *.jpeg)"
        )


        if file:

            shutil.copy(
                file,
                os.path.join(
                    company,
                    "header.png"
                )
            )



    def add_signature(self):

        company = self.selected_company()


        if not company:

            return



        file, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите подпись",
            "",
            "Images (*.png *.jpg *.jpeg)"
        )


        if file:

            shutil.copy(
                file,
                os.path.join(
                    company,
                    "signature.png"
                )
            )
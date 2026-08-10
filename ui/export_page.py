from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QComboBox,
    QPushButton,
    QGroupBox,
    QFormLayout,
    QMessageBox
)

import os
from services.word_exporter import WordExporter
from ui.template_manager import TemplateManager



class ExportPage(QWidget):

    def __init__(self, companies_page, products_page):

        super().__init__()

        self.companies_page = companies_page
        self.products_page = products_page
        self.exporter = WordExporter()


        self.template_manager = TemplateManager()


        self.build_ui()

        self.load_companies()


    def build_ui(self):

        layout = QVBoxLayout(self)


        title = QLabel(
            "📄 Создание коммерческих предложений"
        )


        title.setStyleSheet(
            """
            font-size:20px;
            font-weight:bold;
            """
        )


        layout.addWidget(
            title
        )



        group = QGroupBox(
            "Выбор организаций"
        )


        form = QFormLayout(group)



        self.min_company = QComboBox()

        self.avg_company = QComboBox()

        self.max_company = QComboBox()



        form.addRow(
            "🟢 Минимальная цена:",
            self.min_company
        )


        form.addRow(
            "🔵 Средняя цена:",
            self.avg_company
        )


        form.addRow(
            "🟠 Максимальная цена:",
            self.max_company
        )



        layout.addWidget(
            group
        )



        self.create_button = QPushButton(
            "📄 Создать КП"
        )


        self.create_button.setMinimumHeight(
            50
        )


        self.create_button.clicked.connect(
            self.create_offer
        )


        layout.addWidget(
            self.create_button
        )


        layout.addStretch()



    def load_companies(self):

        self.min_company.clear()

        self.avg_company.clear()

        self.max_company.clear()


        companies = self.template_manager.get_organizations()


        for company in companies:

            self.min_company.addItem(
                company
            )

            self.avg_company.addItem(
                company
            )

            self.max_company.addItem(
                company
            )



    def create_offer(self):


        if not self.products_page.products:

            QMessageBox.warning(
                self,
                "Ошибка",
                "Нет товаров"
            )

            return



        companies = [

            (
                "Минимальная",
                self.min_company.currentText()
            ),

            (
                "Средняя",
                self.avg_company.currentText()
            ),

            (
                "Максимальная",
                self.max_company.currentText()
            )

        ]



        for price_type, company in companies:


            company_path = self.template_manager.get_template_path(
                company
            )


            self.exporter.create_offer(

                company,

                self.products_page.products,

                company_path,

                price_type

            )



            QMessageBox.information(
                self,
                "Готово",
                "Созданы 3 коммерческих предложения"
            )

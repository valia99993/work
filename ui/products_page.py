import json
import os
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QGridLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QGroupBox,
    QSpinBox,
    QDoubleSpinBox,
    QCheckBox,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QHBoxLayout,
    QRadioButton,
    QToolButton,
)

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QSizePolicy
from PySide6.QtWidgets import QFileDialog
#Окно выбора файла для сохранения и загрузки проектов

class ProductsPage(QWidget):

    products_changed = Signal(list, str, float)


    def __init__(self):

        super().__init__()

        self.products = []

        self.price_type = "average"

        self.build_ui()

    def build_ui(self):

        root = QVBoxLayout(self)

        root.setContentsMargins(
            10,
            10,
            10,
            10
        )

        root.setSpacing(8)


        # ============================
        # Цена в таблице
        # ============================


        price_group = QGroupBox(
            "Цена в таблице является"
        )


        price_layout = QHBoxLayout(
            price_group
        )


        self.price_min = QRadioButton(
            "🟢 Минимальная"
        )


        self.price_avg = QRadioButton(
            "🔵 Средняя"
        )


        self.price_max = QRadioButton(
            "🟠 Максимальная"
        )


        self.price_avg.setChecked(
            True
        )


        price_layout.addWidget(
            self.price_min
        )

        price_layout.addWidget(
            self.price_avg
        )

        price_layout.addWidget(
            self.price_max
        )


        price_layout.addWidget(
            QLabel("Разница:")
        )


        self.difference_percent = QDoubleSpinBox()

        self.difference_percent.setRange(
            1,
            200
        )


        self.difference_percent.setValue(
            25
        )


        self.difference_percent.setSuffix(
            " %"
        )


        price_layout.addWidget(
            self.difference_percent
        )


        price_layout.addStretch()


        root.addWidget(
            price_group
        )


        # ============================
        # Добавление товара
        # ============================


        form = QGroupBox(
            "Добавление товара"
        )


        grid = QGridLayout(
            form
        )
        grid.addWidget(
            QLabel("Наименование"),
            0,
            0
        )


        self.name_edit = QLineEdit()

        self.name_edit.setPlaceholderText(
            "Например: SSD диск 1TB"
        )


        grid.addWidget(
            self.name_edit,
            0,
            1,
            1,
            3
        )



        grid.addWidget(
            QLabel("Количество"),
            1,
            0
        )


        self.quantity = QSpinBox()

        self.quantity.setRange(
            1,
            100000
        )

        self.quantity.setMinimumWidth(
            90
        )

        self.quantity.setValue(
            1
        )


        grid.addWidget(
            self.quantity,
            1,
            1,
            1,
            1
        )

        grid.setColumnMinimumWidth(
            1,
            120
        )



        grid.addWidget(
            QLabel("Цена"),
            1,
            2
        )


        self.price = QDoubleSpinBox()

        self.price.setMaximum(
            999999999
        )

        self.price.setDecimals(
            2
        )

        self.price.setSuffix(
            " ₽"
        )


        grid.addWidget(
            self.price,
            1,
            3
        )

        self.price.setMinimumWidth(
            120
        )


        # ============================
        # Наценка
        # ============================


        self.markup_checkbox = QCheckBox(
            "Добавить наценку"
        )


        self.markup_checkbox.setChecked(
            False
        )


        grid.addWidget(
            self.markup_checkbox,
            2,
            0
        )



        grid.addWidget(
            QLabel("Процент"),
            2,
            1
        )


        self.markup_percent = QDoubleSpinBox()

        self.markup_percent.setMinimumWidth(
            100
        )

        self.markup_percent.setRange(
            0,
            200
        )


        self.markup_percent.setValue(
            25
        )


        self.markup_percent.setSuffix(
            " %"
        )


        grid.addWidget(
            self.markup_percent,
            2,
            2
        )



        self.preview = QLabel(
            "Цена КП: 0 ₽"
        )


        grid.addWidget(
            self.preview,
            2,
            3
        )



        self.add_button = QPushButton(
            "➕ Добавить товар"
        )


        self.add_button.setMinimumHeight(
            32
        )


        self.add_button.clicked.connect(
            self.add_product
        )


        grid.addWidget(
            self.add_button,
            3,
            0,
            1,
            4
        )



        root.addWidget(
            form
        )



        # ============================
        # Таблица
        # ============================


        self.table = QTableWidget()


        #Количество колонок таблицы
        self.table.setColumnCount(
            7
        )

        self.table.setHorizontalHeaderLabels(
            #Заголовки таблицы
            [
                "№",
                "Наименование",
                "Кол-во",
                "Цена",
                "Наценка %",
                "Цена КП",
                "Удалить"
            ]
        )


        #Настройка ширины колонок таблицы

        header = self.table.horizontalHeader()


        #Номер строки
        header.setSectionResizeMode(
            0,
            QHeaderView.ResizeMode.ResizeToContents
        )


        #Наименование - занимает всё свободное место
        header.setSectionResizeMode(
            1,
            QHeaderView.ResizeMode.Stretch
        )


        #Количество
        header.setSectionResizeMode(
            2,
            QHeaderView.ResizeMode.ResizeToContents
        )


        #Цена
        header.setSectionResizeMode(
            3,
            QHeaderView.ResizeMode.ResizeToContents
        )


        #Наценка
        header.setSectionResizeMode(
            4,
            QHeaderView.ResizeMode.ResizeToContents
        )


        #Цена КП
        header.setSectionResizeMode(
            5,
            QHeaderView.ResizeMode.ResizeToContents
        )


        #Кнопка удаления
        header.setSectionResizeMode(
            6,
            QHeaderView.ResizeMode.Fixed
        )


        #Ширина колонки удаления
        self.table.setColumnWidth(
            6,
            70
        )


        self.table.verticalHeader().hide()
        #Высота строк таблицы для удобного редактирования
        self.table.verticalHeader().setDefaultSectionSize(
            55
        )


        self.table.setAlternatingRowColors(
            True
        )

        #Перенос длинного текста в ячейках
        self.table.setWordWrap(
            True
        )

        #Автоматическая высота строк по тексту
        self.table.resizeRowsToContents()


        self.table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )


        self.table.cellChanged.connect(
            self.cell_changed
        )


        root.addWidget(
            self.table
        )



        # ============================
        # Сигналы
        # ============================


        self.price.valueChanged.connect(
            self.update_preview
        )


        self.markup_percent.valueChanged.connect(
            self.update_preview
        )


        self.markup_checkbox.stateChanged.connect(
            self.update_preview
        )



        self.price_min.toggled.connect(
            self.change_price_type
        )

        self.price_avg.toggled.connect(
            self.change_price_type
        )

        self.price_max.toggled.connect(
            self.change_price_type
        )


        self.difference_percent.valueChanged.connect(
            self.update_cards
        )


        self.update_cards()
            # ============================
        # Добавление товара
        # ============================

    def add_product(self):

        name = self.name_edit.text().strip()


        if not name:
            return


        product = {

            "name": name,

            "quantity": self.quantity.value(),

            "price": self.price.value(),

            "markup":
                self.markup_percent.value()
                if self.markup_checkbox.isChecked()
                else 0
        }


        self.products.append(
            product
        )


        self.update_table()

        #Обновить высоту строки после изменения названия
        self.table.resizeRowsToContents()

        self.update_cards()


        self.products_changed.emit(
            self.products,
            self.price_type,
            self.difference_percent.value()
        )

        self.clear_form()

       

    # ============================
    # Расчёт цены КП
    # ============================

    def calculate_price(
        self,
        product
    ):

        price = product["price"]


        if product["markup"] > 0:

            price *= (
                1 +
                product["markup"] / 100
            )


        return price



    # ============================
    # Изменение типа цены
    # ============================

    def change_price_type(self):

        if self.price_min.isChecked():

            self.price_type = "minimum"


        elif self.price_max.isChecked():

            self.price_type = "maximum"


        else:

            self.price_type = "average"


        # пересчитать цены
        self.update_cards()


        # обновить таблицу
        self.update_table()


        # отправить новые данные
        self.products_changed.emit(
            self.products,
            self.price_type,
            self.difference_percent.value()
        )


    def update_cards(self):

        self.products_changed.emit(
            self.products,
            self.price_type,
            self.difference_percent.value()
        )


    # ============================
    # Обновление таблицы
    # ============================

    #Полностью очищаем таблицу перед обновлением
    def update_table(self):


        self.table.blockSignals(
            True
        )


        #Удаляем все старые строки и кнопки удаления
        self.table.clearContents()


        self.table.setRowCount(
            0
        )


        #Создаем строки заново по списку товаров
        self.table.setRowCount(
            len(self.products)
        )


        for row, product in enumerate(
            self.products
        ):


            #Данные строки таблицы
            values = [

                row + 1,

                product["name"],

                product["quantity"],

                f'{product["price"]:.2f}',

                f'{product["markup"]:.0f}',

                f'{self.calculate_price(product):.2f}',

                ""

            ]

            #Заполнение ячеек таблицы

            for column, value in enumerate(values):


                item = QTableWidgetItem(
                    str(value)
                )


                if column in (0, 5):

                    item.setFlags(
                        item.flags()
                        &
                        ~Qt.ItemFlag.ItemIsEditable
                    )


                #Перенос длинного названия товара
                if column == 1:

                    item.setTextAlignment(
                        Qt.AlignmentFlag.AlignLeft |
                        Qt.AlignmentFlag.AlignVCenter
                    )

                    item.setToolTip(
                        product["name"]
                    )


                self.table.setItem(
                    row,
                    column,
                    item
                )

                #Перенос текста в названии товара
                if column == 1:
                    item.setTextAlignment(
                        Qt.AlignmentFlag.AlignLeft |
                        Qt.AlignmentFlag.AlignVCenter
                    )

                #Красный крест удаления в строке

                #Кнопка удаления товара в последней колонке
                if column == 6:

                    button = QToolButton()

                    button.setText("✖")

                    button.setFixedSize(
                        24,
                        24
                    )

                    button.setStyleSheet("""
                    QToolButton {
                        background:#dc2626;
                        color:white;
                        border-radius:12px;
                        font-weight:bold;
                        font-size:14px;
                    }

                    QToolButton:hover {
                        background:#ef4444;
                    }
                    """)

                    button.clicked.connect(
                        lambda checked=False, r=row:
                        self.delete_product(r)
                    )


                    container = QWidget()

                    layout = QHBoxLayout(
                        container
                    )

                    layout.setContentsMargins(
                        0,
                        0,
                        0,
                        0
                    )

                    layout.setAlignment(
                        Qt.AlignmentFlag.AlignCenter
                    )


                    layout.addWidget(
                        button
                    )


                    self.table.setCellWidget(
                        row,
                        column,
                        container
                    )

                    continue


        self.table.blockSignals(
            False
        )



    # ============================
    # Редактирование таблицы
    # ============================

    def cell_changed(
        self,
        row,
        column
    ):


        try:

            product = self.products[row]


            value = self.table.item(
                row,
                column
            ).text().strip()



            if column == 1:

                product["name"] = value



            elif column == 2:

                product["quantity"] = int(
                    value
                )



            elif column == 3:

                value = (
                    value
                    .replace("₽", "")
                    .replace(" ", "")
                    .replace(",", ".")
                )

                product["price"] = float(
                    value
                )



            elif column == 4:

                value = (
                    value
                    .replace("%", "")
                    .replace(",", ".")
                )

                product["markup"] = float(
                    value
                )


            self.update_table()

            self.update_cards()


            self.products_changed.emit(
                self.products,
                self.price_type,
                self.difference_percent.value()
            )


        except Exception:

            pass



    # ============================
    # Превью цены
    # ============================

    def update_preview(self):


        price = self.price.value()


        if self.markup_checkbox.isChecked():

            price *= (
                1 +
                self.markup_percent.value()
                /
                100
            )


        self.preview.setText(
            f"Цена КП: {price:,.0f} ₽"
            .replace(",", " ")
        )



    # ============================
    # Очистка формы
    # ============================

    def clear_form(self):


        self.name_edit.clear()


        self.quantity.setValue(
            1
        )


        self.price.setValue(
            0
        )


        self.markup_checkbox.setChecked(
            False
        )


        self.markup_percent.setValue(
            25
        )

    #Удаление товара по номеру строки
    def delete_product(
        self,
        row
    ):

        #Защита от удаления несуществующей строки
        if row < 0 or row >= len(self.products):
            return


        del self.products[row]


        self.update_table()


        self.update_cards()


        self.products_changed.emit(
            self.products,
            self.price_type,
            self.difference_percent.value()
        )


   # ============================
    # Сохранение проекта в выбранный файл
    # ============================

    def save_products(self):

        filename, _ = QFileDialog.getSaveFileName(
            self,
            "Сохранить проект КП",
            "",
            "Проект КП (*.kp)"
        )

        #Если пользователь нажал отмена
        if not filename:
            return

        #Добавляем расширение .kp если его нет
        if not filename.endswith(".kp"):
            filename += ".kp"


        #Записываем список товаров в файл
        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                {
                    "products": self.products,
                    "price_type": self.price_type,
                    "difference": self.difference_percent.value()
                },
                file,
                ensure_ascii=False,
                indent=4
            )

    # ============================
    # Загрузка проекта из выбранного файла
    # ============================

    def load_products(self):

        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Открыть проект КП",
            "",
            "Проект КП (*.kp)"
        )


        if not filename:
            return


        with open(
            filename,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)


        if not isinstance(data, dict) and not isinstance(data, list):
            return


        if isinstance(data, dict):

            self.products = data.get(
                "products",
                []
            )

            print("ЗАГРУЖЕННЫЕ ТОВАРЫ:")
            print(self.products)


            self.price_type = data.get(
                "price_type",
                "average"
            )


            self.difference_percent.setValue(
                data.get(
                    "difference",
                    25
                )
            )


        else:

            if isinstance(data, list):
                self.products = data
            else:
                self.products = []


        self.update_table()

        self.table.resizeRowsToContents()

        self.update_cards()


        self.products_changed.emit(
            self.products,
            self.price_type,
            self.difference_percent.value()
        )

    # ============================
    # Получение товаров
    # ============================

    def get_products(self):

        return self.products
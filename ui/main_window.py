from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QTabWidget,
    QStatusBar
)

from PySide6.QtGui import QFont


from ui.widgets import (
    ColorButton,
    PriceCard
)

from ui.products_page import ProductsPage
from ui.export_page import ExportPage


class MainWindow(QMainWindow):


    def __init__(self):

        super().__init__()


        self.setWindowTitle(
            "Редактор коммерческих предложений"
        )


        self.resize(
            1400,
            850
        )


        self.create_ui()



    def create_ui(self):


        central = QWidget()

        self.setCentralWidget(
            central
        )


        layout = QVBoxLayout(
            central
        )


        layout.setContentsMargins(
            20,
            20,
            20,
            20
        )


        title = QLabel(
            "📄 Редактор коммерческих предложений"
        )


        title.setFont(
            QFont(
                "Segoe UI",
                22,
                QFont.Weight.Bold
            )
        )


        layout.addWidget(
            title
        )



        # ======================
        # Кнопки
        # ======================


        toolbar = QHBoxLayout()


        #Кнопки верхней панели 
        buttons = [

            ("📂 Загрузить список","#9333ea"),

            ("💾 Сохранить список","#2563eb"),

            ("🗑 Очистить","#dc2626")

        ]


        # Создание кнопок верхней панели

        for text,color in buttons:


            button = ColorButton(
                text,
                color
            )


            if text == "💾 Сохранить список":

                self.save_button = button


            if text == "📂 Загрузить список":

                self.load_button = button


            toolbar.addWidget(
                button
            )


        toolbar.addStretch()


        layout.addLayout(
            toolbar
        )



        # ======================
        # Карточки цен
        # ======================


        cards = QHBoxLayout()


        self.min_card = PriceCard(
            "Минимальная цена",
            "#22c55e"
        )


        self.avg_card = PriceCard(
            "Средняя цена",
            "#3b82f6"
        )


        self.max_card = PriceCard(
            "Максимальная цена",
            "#f97316"
        )


        cards.addWidget(
            self.min_card
        )


        cards.addWidget(
            self.avg_card
        )


        cards.addWidget(
            self.max_card
        )


        layout.addLayout(
            cards
        )



        # ======================
        # Страница товаров
        # ======================


        self.products_page = ProductsPage()

        self.export_page = ExportPage(
            None,
            self.products_page
        )

        self.products_page.products_changed.connect(
            self.update_prices
        )

        # Подключение кнопок сохранения и загрузки

        self.save_button.clicked.connect(
            self.products_page.save_products
        )

        self.load_button.clicked.connect(
            self.products_page.load_products
        )

        tabs = QTabWidget()


        tabs.addTab(
            self.products_page,
            "📦 Товары"
        )

        tabs.addTab(
            self.export_page,
            "📄 Создать КП"
        )

        layout.addWidget(
            tabs
        )



        status = QStatusBar()

        status.showMessage(
            "Готово"
        )


        self.setStatusBar(
            status
        )



    def update_prices(
        self,
        products,
        price_type,
        difference
    ):

        print("НОВАЯ ФУНКЦИЯ UPDATE_PRICES")
        print("ТИП:", price_type)
        print("РАЗНИЦА:", difference)

        total = 0

        for product in products:
            total += (
                product["quantity"]
                *
                (
                    product["price"]
                    *
                    (1 + product["markup"] / 100)
                )
            )


        percent = difference / 100


        if price_type == "average":

            average = total

            minimum = average * (1 - percent)

            maximum = average * (1 + percent)


        elif price_type == "minimum":

            minimum = total

            average = minimum * (1 + percent)

            maximum = minimum * (1 + percent * 2)


        else:  # maximum

            maximum = total

            average = maximum * (1 - percent)

            minimum = maximum * (1 - percent * 2)



        self.min_card.set_value(minimum)
        self.avg_card.set_value(average)
        self.max_card.set_value(maximum)
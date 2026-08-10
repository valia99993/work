from PySide6.QtWidgets import QApplication


def apply_style(app: QApplication):

    app.setStyleSheet("""

    /* Основной фон */

    QWidget {

        background-color: #1e1e1e;

        color: #d4d4d4;

        font-family: "Segoe UI";

        font-size: 14px;

    }



    /* Главное окно */

    QMainWindow {

        background-color: #1e1e1e;

    }



    /* Заголовки */

    QLabel {

        color: #e6e6e6;

    }



    /* Группы */

    QGroupBox {

        background-color: #252526;

        border: 1px solid #3c3c3c;

        border-radius: 10px;

        margin-top: 15px;

        padding: 15px;

        font-weight: bold;

        color: #ffffff;

    }



    QGroupBox::title {

        subcontrol-origin: margin;

        left: 12px;

        padding: 0 5px;

    }




    /* Поля ввода */


    QQLineEdit,
        QSpinBox,
        QDoubleSpinBox {

            background-color: #3c3c3c;

            color: #ffffff;

            border: 1px solid #555;

            border-radius: 6px;

        }


        QLineEdit {
            padding: 6px;
        }


        QSpinBox,
        QDoubleSpinBox {
            padding-left: 6px;
            padding-right: 22px;
        }



    QLineEdit:focus,
    QSpinBox:focus,
    QDoubleSpinBox:focus {

        border: 1px solid #007acc;

    }



    /* Кнопки */


    QPushButton {

        background-color: #333333;

        color: #ffffff;

        border: 1px solid #555;

        border-radius: 8px;

        padding: 8px 16px;

    }



    QPushButton:hover {

        background-color: #3e3e42;

        border:1px solid #007acc;

    }



    QPushButton:pressed {

        background-color:#007acc;

    }



    /* Таблица */


    QTableWidget {


        background-color:#252526;

        alternate-background-color:#2d2d30;

        color:#d4d4d4;

        gridline-color:#3c3c3c;

        border:1px solid #3c3c3c;

        border-radius:8px;

    }



    QTableWidget::item {


        padding:6px;

    }



    QTableWidget::item:selected {


        background-color:#094771;

        color:white;

    }




    /* Заголовок таблицы */


    QHeaderView::section {


        background-color:#333333;

        color:#ffffff;

        padding:8px;

        border:none;

        border-right:1px solid #555;

        font-weight:bold;

    }



    /* Вкладки */


    QTabWidget::pane {


        border:1px solid #3c3c3c;

        background:#1e1e1e;

    }



    QTabBar::tab {


        background:#333333;

        color:#cccccc;

        padding:10px 25px;

        border-radius:6px;

    }



    QTabBar::tab:selected {


        background:#007acc;

        color:white;

    }



    /* Статусная строка */


    QStatusBar {


        background:#007acc;

        color:white;

    }



    /* Радиокнопки */


    QRadioButton {


        color:#d4d4d4;

    }



    QRadioButton::indicator {


        width:14px;

        height:14px;

    }


    """)
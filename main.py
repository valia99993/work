import sys

from PySide6.QtWidgets import QApplication

from ui.main_window import MainWindow
from ui.styles import apply_style


def main():

    app = QApplication(sys.argv)

    app.setApplicationName(
        "Редактор коммерческих предложений"
    )

    app.setOrganizationName(
        "Kiselev Software"
    )

    apply_style(app)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
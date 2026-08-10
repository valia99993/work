from docx import Document
from docx.shared import Inches, Pt, Cm
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH

import os
from datetime import datetime

class WordExporter:

    def __init__(self):

        self.exports_path = "Exports"

        os.makedirs(
            self.exports_path,
            exist_ok=True
        )


    def find_image(
        self,
        folder,
        number
    ):

        """
        Поиск картинки:
        1.jpg - шапка
        2.jpg - подпись
        """

        if not os.path.exists(folder):
            return None


        for file in os.listdir(folder):

            name = file.lower()


            if (
                name.startswith(number)
                and
                name.endswith(
                    (
                        ".jpg",
                        ".jpeg",
                        ".png"
                    )
                )
            ):

                return os.path.join(
                    folder,
                    file
                )


        return None



    def create_offer(
        self,
        company_name,
        products,
        company_path,
        price_type
    ):


        document = Document()


        # ======================
        # Поля страницы
        # ======================

        section = document.sections[0]

        section.top_margin = Cm(1.5)
        section.bottom_margin = Cm(1.5)
        section.left_margin = Cm(2)
        section.right_margin = Cm(2)



        # ======================
        # Шапка организации
        # ======================

        header = self.find_image(
            company_path,
            "1"
        )


        if header:

            paragraph = document.add_paragraph()

            run = paragraph.add_run()

            run.add_picture(
                header,
                width=Inches(6.5)
            )

            paragraph.alignment = (
                WD_ALIGN_PARAGRAPH.CENTER
            )



        document.add_paragraph()



        # ======================
        # Заголовок
        # ======================


        title = document.add_paragraph()


        run = title.add_run(
            "КОММЕРЧЕСКОЕ ПРЕДЛОЖЕНИЕ"
        )


        run.bold = True

        run.font.size = Pt(16)


        title.alignment = (
            WD_ALIGN_PARAGRAPH.CENTER
        )



        document.add_paragraph()



        # ======================
        # Таблица
        # ======================


        table = document.add_table(
            rows=1,
            cols=5
        )

        table.style = "Table Grid"

        # запрещаем Word менять размеры
        table.autofit = False
        table.allow_autofit = False

        table.alignment = (
            WD_TABLE_ALIGNMENT.CENTER
        )


        # фиксируем ширину колонок

        widths = [

            Cm(0.7),    # №
            Cm(9.0),    # Наименование
            Cm(1.5),    # Кол-во
            Cm(2.2),    # Цена
            Cm(2.5)     # Сумма

        ]


        # применяем ширину к первой строке

        for index, width in enumerate(widths):

            table.rows[0].cells[index].width = width


        headers = [

            "№",
            "Наименование",
            "Кол-во",
            "Цена",
            "Сумма"

        ]


        for i, text in enumerate(headers):

            table.rows[0].cells[i].text = text



        total = 0



        for index, product in enumerate(
            products,
            start=1
        ):


            price = (

                product["price"]

                *
                (
                    1
                    +
                    product["markup"]
                    /
                    100
                )

            )


            summa = (

                price
                *
                product["quantity"]

            )


            total += summa



            row = table.add_row().cells
            for idx, width in enumerate(widths):
                row[idx].width = width



            row[0].text = str(index)

            row[1].text = product["name"]

            row[2].text = str(
                product["quantity"]
            )


            row[3].text = (
                f"{price:,.2f}".replace(",", " ")
            )


            row[4].text = (
                f"{summa:,.2f}".replace(",", " ")
            )



        # ======================
        # Итоговая строка таблицы
        # ======================

        row = table.add_row().cells

        for idx, width in enumerate(widths):
            row[idx].width = width


        # объединяем первые 4 ячейки
        row[0].merge(row[3])


        # текст ИТОГО в объединённой ячейке
        row[0].text = "ИТОГО:"


        # сумма в последней ячейке
        row[4].text = (
            f"{total:,.2f}"
        )


        # выравнивание

        row[0].paragraphs[0].alignment = (
            WD_ALIGN_PARAGRAPH.RIGHT
        )

        row[4].paragraphs[0].alignment = (
            WD_ALIGN_PARAGRAPH.RIGHT
        )


        # жирный шрифт

        for cell in row:

            for paragraph in cell.paragraphs:

                for run in paragraph.runs:

                    run.bold = True



        # ======================
        # Подпись руководителя
        # ======================


        document.add_paragraph()

        document.add_paragraph()

        signature = self.find_image(
            company_path,
            "2"
        )


        if signature:


            paragraph = document.add_paragraph()

            run = paragraph.add_run()


            run.add_picture(
                signature,
                width=Inches(3)
            )


            paragraph.alignment = (
                WD_ALIGN_PARAGRAPH.CENTER
            )



        # ======================
        # Сохранение
        # ======================


        date = datetime.now().strftime(
            "%d.%m.%Y"
        )


        base_name = (
            f"КП_{company_name}_{price_type}_{date}"
        )


        counter = 1


        filename = (
            f"{base_name}_{counter}.docx"
        )


        while os.path.exists(
            os.path.join(
                self.exports_path,
                filename
            )
        ):

            counter += 1

            filename = (
                f"{base_name}_{counter}.docx"
            )


        filepath = os.path.join(

            self.exports_path,

            filename

        )


        document.save(
            filepath
        )


        return filepath
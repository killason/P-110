from datetime import datetime


class LoggerService:

    def __init__(self):

        self.table = None

    def set_table(self, table):

        """
        Передаем таблицу журнала из GUI.
        """

        self.table = table

    def _add(self, level: str, message: str):

        timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]

        # Пока выводим и в консоль
        print(f"{timestamp} {level:<8} {message}")

        if self.table is None:
            return

        row = self.table.rowCount()

        self.table.insertRow(row)

        self.table.setItem(row, 0, self._item(timestamp))
        self.table.setItem(row, 1, self._item(level))
        self.table.setItem(row, 2, self._item(message))

        self.table.scrollToBottom()

    @staticmethod
    def _item(text):

        from PyQt5.QtWidgets import QTableWidgetItem

        return QTableWidgetItem(str(text))

    def info(self, message):

        self._add("INFO", message)

    def warning(self, message):

        self._add("WARNING", message)

    def error(self, message):

        self._add("ERROR", message)

    def tx(self, message):

        self._add("TX", message)

    def rx(self, message):

        self._add("RX", message)

    def command(self, message):

        self._add("COMMAND", message)
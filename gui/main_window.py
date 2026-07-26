#Главное окно - Содержит: Шапка, Вкладка Управление, Вкладка Мониторинг, Журнал

from PyQt5.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QGridLayout,
    QTabWidget,
    QTableWidget,
    QSplitter,
    QLabel
)

from PyQt5.QtCore import Qt

from gui.widgets.status_header import StatusHeader
from gui.widgets.module_widget import ModuleWidget
from gui.widgets.device_card import DeviceCard
from gui.widgets.common_stop_card import CommonStopCard
from communication.serial_manager import SerialManager
from services.config_manager import ConfigManager
from services.logger_service import LoggerService


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.config = ConfigManager()
        self.serial_manager = SerialManager()
        self.logger = LoggerService()

        self.setWindowTitle("П-110")
        self.resize(1800, 1000)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)

        # -------------------------------
        # Шапка
        # -------------------------------

        self.header = StatusHeader()
        main_layout.addWidget(self.header)

        

        # -------------------------------
        # Вкладки
        # -------------------------------

        self.tabs = QTabWidget()

        self.control_tab = self.create_control_tab()
        self.monitor_tab = QWidget()

        self.tabs.addTab(
            self.control_tab,
            "Управление"
        )

        self.tabs.addTab(
            self.monitor_tab,
            "Мониторинг"
        )

        main_layout.addWidget(self.tabs)

        self.logger.info("Программа запущена")
        self.logger.info("Загружен modules.json")
        self.logger.info("Загружен ui.json")

        self.load_ports()

        self.header.connection_button.clicked.connect(
            self.toggle_connection
        )

        

    def create_control_tab(self):

        tab = QWidget()

        root_layout = QVBoxLayout(tab)

        # ===================================
        # Модули
        # ===================================

        modules_layout = QGridLayout()

        self.module_7050 = ModuleWidget(
            "I-7050"
        )

        self.module_7041 = ModuleWidget(
            "I-7041"
        )

        self.module_7017_1 = ModuleWidget(
            "I-7017F #1"
        )

        self.module_7017_2 = ModuleWidget(
            "I-7017F #2"
        )

        modules_layout.addWidget(
            self.module_7050,
            0, 0
        )

        modules_layout.addWidget(
            self.module_7041,
            0, 1
        )

        modules_layout.addWidget(
            self.module_7017_1,
            0, 2
        )

        modules_layout.addWidget(
            self.module_7017_2,
            0, 3
        )

        root_layout.addLayout(
            modules_layout
        )

        # ===================================
        # Карточки
        # ===================================

        cards_widget = QWidget()

        cards_layout = QGridLayout(
            cards_widget
        )

        cards_layout.setSpacing(10)

        # -----------------------------------
        # Верхний ряд
        # -----------------------------------

        self.io1_card = DeviceCard(
            "И.О.1",
            current_labels=["Ток"],
            thermal_labels=["Т"]
        )

        self.irrigation_card = DeviceCard(
    "Орошение",
    current_labels=[
        "Двигатель 1",
        "Двигатель 2"
    ],
    thermal_labels=[
        "Т1",
        "Т2"
    ]
)

        self.dust_card = DeviceCard(
    "Пылеотсос",
    current_labels=[
        "Фаза A",
        "Фаза C"
    ],
    thermal_labels=["Т"]
)

        self.conveyor_card = DeviceCard(
    "Конвейер",
    current_labels=[
        "Двигатель 1",
        "Двигатель 2"
    ],
    thermal_labels=["Т"]
)

        self.common_stop_card = CommonStopCard()

        cards_layout.addWidget(
            self.io1_card,
            0, 0
        )

        cards_layout.addWidget(
            self.irrigation_card,
            0, 1
        )

        cards_layout.addWidget(
            self.dust_card,
            0, 2
        )

        cards_layout.addWidget(
            self.conveyor_card,
            0, 3
        )

        cards_layout.addWidget(
            self.common_stop_card,
            0, 4
        )

        # -----------------------------------
        # Нижний ряд
        # -----------------------------------

        self.io2_card = DeviceCard(
            "И.О.2",
            current_labels=["Ток"],
            thermal_labels=["Т"]
        )

        self.transfer_card = DeviceCard(
    "Перегружатель",
    current_labels=["Ток"],
    thermal_labels=["Т"]
)

        self.oil_card = DeviceCard(
            "Маслостанция",
            current_labels=["Ток"],
            thermal_labels=["Т"]
        )

        cards_layout.addWidget(
            self.io2_card,
            1, 0
        )

        cards_layout.addWidget(
            self.transfer_card,
            1, 1
        )

        cards_layout.addWidget(
            self.oil_card,
            1, 2
        )

        # -----------------------------------
        # Резерв справа
        # -----------------------------------

        reserve = QLabel(
            "РЕЗЕРВ\n\nБудущие функции"
        )

        reserve.setAlignment(
            Qt.AlignCenter
        )

        reserve.setStyleSheet(
            """
            QLabel
            {
                border: 2px dashed gray;
                font-size: 14px;
            }
            """
        )

        cards_layout.addWidget(
            reserve,
            1,
            3,
            1,
            2
        )

        # ===================================
        # Журнал
        # ===================================

        self.log_table = QTableWidget()

        self.log_table.setColumnCount(3)

        self.log_table.setHorizontalHeaderLabels(
            [
                "Время",
                "Тип",
                "Сообщение"
            ]
        )

        self.log_table.horizontalHeader().setStretchLastSection(
            True
        )

        self.log_table.setRowCount(0)

        self.logger.set_table(self.log_table)

        # ===================================
        # Сплиттер
        # ===================================

        splitter = QSplitter(
            Qt.Vertical
        )

        splitter.addWidget(
            cards_widget
        )

        splitter.addWidget(
            self.log_table
        )

        splitter.setSizes(
            [
                650,
                250
            ]
        )

        root_layout.addWidget(
            splitter
        )

        return tab
    
    def load_ports(self):

        self.logger.info("Поиск COM-портов...")

        ports = self.serial_manager.get_ports()

        self.logger.info(f"Найдено COM-портов: {len(ports)}")

        self.header.com_port.clear()

        if ports:

            self.logger.info(
                "Доступные порты: " +
                ", ".join(ports)
            )

            self.header.com_port.addItems(ports)
        else:
             
            self.logger.warning(
                "COM-порты не найдены")
            
            self.header.com_port.addItem("Нет COM-портов")

    def toggle_connection(self):

        self.logger.command("Нажата кнопка OFFLINE/ONLINE")

        # Если порт уже открыт — закрываем его
        if self.serial_manager.is_open():

            self.logger.info("Закрытие COM-порта")

            self.serial_manager.close()

            self.header.connection_button.setText("OFFLINE")

            self.header.connection_button.setStyleSheet("""
                QPushButton {
                    background-color: lightgray;
                    font-weight: bold;
                }
            """)

            return

        # Получаем выбранный порт
        port = self.header.com_port.currentText()

        if port == "Нет COM-портов":
            return
        # Получаем выбранную скорость
        baudrate = int(self.header.baudrate.currentText())

        # Открываем порт
        success = self.serial_manager.open(
            port,
            baudrate
        )

        self.logger.info(
            f"Попытка открыть {port} ({baudrate})"
        )

        if success:

            self.header.connection_button.setText("ONLINE")

            self.header.connection_button.setStyleSheet("""
                QPushButton {
                    background-color: lightgreen;
                    font-weight: bold;
                }
        """)
            
            self.logger.info("COM-порт успешно открыт")

        else:

            self.logger.error("Не удалось открыть COM-порт")
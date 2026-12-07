import sys
import random
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QTimer
from ui_main import Ui_MainWindow


class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.is_fan_on = False

        # Включаем автоматический режим при запуске
        self.ui.radio_auto.setChecked(True)

        # Подключаем кнопки
        self.ui.btn_on.clicked.connect(self.manual_turn_on)
        self.ui.btn_off.clicked.connect(self.manual_turn_off)

        # Задаем значения порогов по умолчанию
        self.ui.temp_threshold.setText("80")
        self.ui.hum_threshold.setText("50")  # Порог влажности 50%

        # Настройка таймера для датчиков
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_sensors)
        self.timer.start(2000)  # Обновление каждые 2 секунды

        self.log("Система запущена. АВТОМАТИЧЕСКИЙ режим.")

    def log(self, text):
        self.ui.log_list.addItem(text)

    def update_sensors(self):
        """Обновление данных с датчиков (имитация)"""
        # Генерируем случайные значения
        temp = random.randint(20, 95)
        hum = random.randint(20, 90)

        self.ui.temp_input.display(temp)
        self.ui.hum_input.display(hum)

        # Логика проверки
        try:
            max_temp = float(self.ui.temp_threshold.text())
            max_hum = float(self.ui.hum_threshold.text())
        except ValueError:
            return  # Ошибка ввода порогов

        is_alarm = temp > max_temp or hum > max_hum

        # --- АВТОМАТИЧЕСКИЙ РЕЖИМ ---
        if self.ui.radio_auto.isChecked():
            if is_alarm and not self.is_fan_on:
                # Если авария, а вентилятор выключен — включаем!
                self.is_fan_on = True
                self.log(f"АВАРИЯ! (T:{temp}, Вл:{hum}). Автовключение вентилятора!")
            elif not is_alarm and self.is_fan_on:
                # Если всё нормально, а вентилятор работает — выключаем
                self.is_fan_on = False
                self.log("Показатели в норме. Автовыключение вентилятора.")

    def manual_turn_on(self):
        """Ручное включение (только если выбран ручной режим)"""
        if self.ui.radio_auto.isChecked():
            self.log("Сейчас АВТО режим. Переключите на Ручной для ручного управления.")
            return

        if not self.is_fan_on:
            self.is_fan_on = True
            self.log("Вентилятор ВКЛ (Ручной режим).")

    def manual_turn_off(self):
        """Ручное выключение"""
        if self.ui.radio_auto.isChecked():
            self.log("Сейчас АВТО режим. Переключите на Ручной для ручного управления.")
            return

        if self.is_fan_on:
            self.is_fan_on = False
            self.log("Вентилятор ВЫКЛ (Ручной режим).")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec())
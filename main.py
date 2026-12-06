import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from ui_main import Ui_MainWindow


class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Подключаем кнопки
        self.ui.btn_on.clicked.connect(self.turn_on)
        self.ui.btn_off.clicked.connect(self.turn_off)

        # Стартовые значения
        self.ui.temp_input.display(25)
        self.ui.hum_input.display(50)

        # Принудительно ставим режим "Ручной" при запуске
        self.ui.radio_manual.setChecked(True)

        self.log("Система запущена.")

    def log(self, text):
        self.ui.log_list.addItem(text)

    def turn_on(self):
        if not self.ui.radio_manual.isChecked():
            self.log("Ошибка: включите ручной режим!")
            return

        # Имитация работы: при включении температура растет
        current_temp = self.ui.temp_input.intValue()
        new_temp = current_temp + 5
        self.ui.temp_input.display(new_temp)

        self.log(f"Вентилятор ВКЛ. (Нагрев до {new_temp}°C)")

        # Проверка на аварию
        if new_temp > 80:
            self.log("АВАРИЯ! Перегрев. Вентилятор отключен.")
            self.turn_off()

    def turn_off(self):
        self.log("Вентилятор ВЫКЛ. Остывание.")
        # При выключении температура падает
        current_temp = self.ui.temp_input.intValue()
        if current_temp >= 5:
            self.ui.temp_input.display(current_temp - 5)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec())
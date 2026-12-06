import sys
import sqlite3
from PySide6.QtWidgets import QApplication, QMainWindow
from ui_main import Ui_MainWindow


class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.btn_on.clicked.connect(self.turn_on)
        self.ui.btn_off.clicked.connect(self.turn_off)

        self.log("Система запущена. Данные берутся из БД.")
        self.load_data_from_db()

    def log(self, text):
        self.ui.log_list.addItem(text)

    def load_data_from_db(self):
        conn = sqlite3.connect('dryer.db')
        cursor = conn.cursor()
        cursor.execute('SELECT temperature, humidity FROM sensors ORDER BY id DESC LIMIT 1')
        row = cursor.fetchone()
        conn.close()

        if row:
            temp, hum = row
            self.ui.temp_input.display(int(temp))
            self.ui.hum_input.display(int(hum))
            self.log(f"Загружены данные: T={temp}°C, Влажность={hum}%")

    def turn_on(self):
        temp = self.ui.temp_input.intValue()
        hum = self.ui.hum_input.intValue()

        # Имитация сушки: температура растет, влажность падает
        new_temp = temp + 2
        new_hum = hum - 2 if hum > 0 else 0

        self.ui.temp_input.display(new_temp)
        self.ui.hum_input.display(new_hum)

        self.log(f"Сушка идет... (T: {new_temp}°C, Влажность: {new_hum}%)")

        if new_temp > 80:
            self.log("АВАРИЯ! Перегрев. Вентилятор отключен.")
            self.turn_off()

    def turn_off(self):
        self.log("Вентилятор ВЫКЛ. Сушка приостановлена.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec())
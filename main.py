import sys
import serial
import time
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QTimer
from ui_main import Ui_MainWindow

# --- НАСТРОЙКА ПОРТА ---
# Убедитесь, что здесь ваш порт (например, 'COM3' или 'COM4')
PORT = 'COM3'
BAUD_RATE = 9600

class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.is_fan_on = False
        self.is_alarm_active = False
        self.ser = None

        # Включаем автоматический режим при запуске
        self.ui.radio_auto.setChecked(True)

        # Подключаем кнопки
        self.ui.btn_on.clicked.connect(self.manual_turn_on)
        self.ui.btn_off.clicked.connect(self.manual_turn_off)

        # Задаем порог влажности
        self.ui.hum_threshold.setText("50")

        # Попытка подключиться к Arduino
        self.connect_to_arduino()

        # Настройка таймера
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_sensors)
        self.timer.start(2000)

        self.log("Система запущена.")
        self.update_ui_state() # Обновляем внешний вид кнопок при старте

    def log(self, text):
        self.ui.log_list.addItem(text)

    def connect_to_arduino(self):
        try:
            self.ser = serial.Serial(PORT, BAUD_RATE, timeout=1)
            time.sleep(2)
            self.ser.reset_input_buffer()
            self.log(f"Успешное подключение к Arduino ({PORT}).")
        except Exception as e:
            self.log(f"ОШИБКА: Не удалось подключиться к {PORT}.")
            print(f"Детали ошибки: {e}")
            self.ser = None

    def send_command(self, cmd):
        """Отправка команды на Arduino"""
        if self.ser and self.ser.is_open:
            self.ser.write((cmd + '\n').encode('utf-8'))

    def update_ui_state(self):
        """Функция для подсветки кнопок и их блокировки"""
        if self.is_fan_on:
            # Вентилятор ВКЛЮЧЕН:
            # "Включить" - яркая, активная. "Выключить" - тусклая, заблокирована.
            self.ui.btn_on.setStyleSheet("background-color: #3b82f6; color: white; font-weight: bold; border-radius: 5px; padding: 8px;")
            self.ui.btn_off.setStyleSheet("background-color: #334155; color: #94a3b8; border-radius: 5px; padding: 8px;")
            self.ui.btn_on.setEnabled(False)
            self.ui.btn_off.setEnabled(True)
        else:
            # Вентилятор ВЫКЛЮЧЕН:
            # "Включить" - тусклая, заблокирована. "Выключить" - яркая, активная.
            self.ui.btn_on.setStyleSheet("background-color: #334155; color: #94a3b8; border-radius: 5px; padding: 8px;")
            self.ui.btn_off.setStyleSheet("background-color: #3b82f6; color: white; font-weight: bold; border-radius: 5px; padding: 8px;")
            self.ui.btn_on.setEnabled(True)
            self.ui.btn_off.setEnabled(False)

    def update_sensors(self):
        if self.ser is None or not self.ser.is_open:
            return

        try:
            line = self.ser.readline().decode('utf-8').strip()
            if line:
                hum = float(line)
                self.ui.hum_input.display(int(hum))

                try:
                    max_hum = float(self.ui.hum_threshold.text())
                except ValueError:
                    return

                is_over = hum > max_hum

                # Логика Аварии (в любом режиме)
                if is_over and not self.is_alarm_active:
                    self.is_alarm_active = True
                    self.log(f"АВАРИЯ! Влажность ({hum:.1f}%) выше порога!")
                    self.send_command("ALARM") # Включаем желтый светодиод
                elif not is_over and self.is_alarm_active:
                    self.is_alarm_active = False
                    self.log(f"Влажность в норме ({hum:.1f}%).")
                    self.send_command("NO_ALARM") # Выключаем желтый светодиод

                # Автоматический режим
                if self.ui.radio_auto.isChecked():
                    if is_over and not self.is_fan_on:
                        self.is_fan_on = True
                        self.log("Авто: Вентилятор ВКЛ.")
                        self.send_command("ON") # Включаем зеленый
                        self.update_ui_state()
                    elif not is_over and self.is_fan_on:
                        self.is_fan_on = False
                        self.log("Авто: Вентилятор ВЫКЛ.")
                        self.send_command("OFF") # Выключаем зеленый
                        self.update_ui_state()

        except ValueError:
            pass
        except Exception as e:
            print(f"Ошибка чтения: {e}")

    def manual_turn_on(self):
        if self.ui.radio_auto.isChecked():
            self.log("Сейчас АВТО режим. Переключите на Ручной.")
            return
        if not self.is_fan_on:
            self.is_fan_on = True
            self.send_command("ON") # Даем команду Arduino включить зеленый
            self.log("Вентилятор ВКЛ (Ручной режим).")
            self.update_ui_state() # Перекрашиваем кнопки

    def manual_turn_off(self):
        if self.ui.radio_auto.isChecked():
            self.log("Сейчас АВТО режим. Переключите на Ручной.")
            return
        if self.is_fan_on:
            self.is_fan_on = False
            self.send_command("OFF") # Даем команду Arduino выключить зеленый
            self.log("Вентилятор ВЫКЛ (Ручной режим).")
            self.update_ui_state() # Перекрашиваем кнопки

    def closeEvent(self, event):
        if self.ser and self.ser.is_open:
            self.ser.close()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec())